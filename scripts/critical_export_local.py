"""Receive private DB frames directly into an ignored local backup directory."""
import argparse
import base64
from datetime import datetime, timezone
import gzip
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import time
import uuid

if os.name == 'nt':
    railway_entry = Path(os.environ['APPDATA'])/'npm/node_modules/@railway/cli/bin/railway.js'
    assert railway_entry.is_file(), 'Resolve the installed Railway entrypoint first'
    CLI = [shutil.which('node.exe'), str(railway_entry)]
else:
    CLI = [shutil.which('railway')]
assert CLI[0], 'Railway runtime is not installed'


def railway(query, variables=None):
    args = [*CLI,'api',query,'--compact']
    if variables is not None:
        args += ['--variables',json.dumps(variables)]
    done = subprocess.run(args,capture_output=True,text=True,encoding='utf-8')
    if done.returncode:
        raise RuntimeError('Railway control-plane request failed')
    response = json.loads(done.stdout)
    if response.get('errors'):
        raise RuntimeError('Railway control-plane rejected request')
    return response['data']


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--destination',type=Path,required=True)
    parser.add_argument('--evidence',type=Path,required=True)
    args=parser.parse_args()
    destination=args.destination.resolve(); evidence=args.evidence.resolve()
    workspace=Path('D:/LogisticOptimization-_Capstone_168').resolve()
    assert destination.is_relative_to(workspace/'backups') and evidence.is_relative_to(workspace/'work')
    assert not (destination/'manifest.json').exists(), 'Never overwrite an existing verified backup'
    destination.mkdir(parents=True,exist_ok=True)
    keyname='portwatch-local-critical-'+uuid.uuid4().hex
    key=evidence/keyname
    registered=False; process=None; opened=None; completed=None; begin=None; files=[]
    lookup='query {sshPublicKeys(first:100){edges{node{id name}}}}'
    try:
        subprocess.run(['ssh-keygen','-t','ed25519','-N','','-C',keyname,'-f',str(key),'-q'],check=True,capture_output=True)
        registered=True
        railway('mutation($input:SshPublicKeyCreateInput!){sshPublicKeyCreate(input:$input){id name}}',
                {'input':{'name':keyname,'publicKey':Path(str(key)+'.pub').read_text().strip()}})
        source=Path(__file__).with_name('critical_export_remote.py').read_bytes()
        encoded=base64.b64encode(source).decode()
        command="python -B -c 'import base64;exec(base64.b64decode(\""+encoded+"\"))'"
        argv=[*CLI,'ssh','--project','983b8896-688f-47ea-a693-6985e84ab03b',
              '--environment','7a940de4-9c13-411e-ad59-eb30ee42a9d4',
              '--service','128a61e8-a333-4c93-aa77-550d4e923495','--identity-file',str(key),'--',command]
        with (evidence/'export-transport-errors.log').open('wb') as errors:
            process=subprocess.Popen(argv,stdout=subprocess.PIPE,stderr=errors)
            for line in process.stdout:
                if not line.startswith(b'PWDB:'):
                    continue
                row=json.loads(line[5:])
                if row['type']=='begin':
                    begin=row
                    print('Exporting',row['count'],'critical databases from',row['sourceSha'][:7],flush=True)
                elif row['type']=='file':
                    relative=Path(row['path'])
                    target=(destination/'databases'/relative).resolve()
                    assert target.is_relative_to(destination/'databases') and not target.exists()
                    target.parent.mkdir(parents=True,exist_ok=True)
                    compressed=Path(str(target)+'.gz')
                    opened=compressed.open('xb'); current=row; current_target=target; current_gzip=compressed
                elif row['type']=='chunk':
                    assert opened is not None
                    opened.write(base64.b64decode(row['data'],validate=True))
                elif row['type']=='endfile':
                    opened.close();opened=None
                    assert current_gzip.stat().st_size==row['gzipBytes'] and digest(current_gzip)==row['gzipSha256'], 'Compressed transport checksum failed'
                    with gzip.open(current_gzip,'rb') as src, current_target.open('xb') as dst:
                        while block:=src.read(1024*1024):dst.write(block)
                    assert current_target.stat().st_size==current['bytes'] and digest(current_target)==current['sha256'], 'Local database checksum failed'
                    db=sqlite3.connect(current_target.as_uri()+'?mode=ro&immutable=1',uri=True)
                    try:
                        assert db.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
                        for table,count in current['tables'].items():
                            quoted='"'+table.replace('"','""')+'"'
                            assert db.execute('SELECT COUNT(*) FROM '+quoted).fetchone()[0]==count
                    finally:db.close()
                    record={**current,**row,'path':current['path'],'localPath':str(current_target),
                            'localChecksumVerified':True,'localIntegrityCheck':'ok','localRowCountsVerified':True}
                    record.pop('type',None);files.append(record)
                    (destination/'IN_PROGRESS.json').write_text(json.dumps({'verifiedDatabases':len(files),'expected':begin['count']},indent=2))
                    print(f"Verified {len(files)}/{begin['count']} {current_target.name}",flush=True)
                elif row['type']=='complete':completed=row
            if process.wait()!=0:
                raise RuntimeError('Remote export failed; incomplete local files retained for investigation')
        assert begin and completed and len(files)==begin['count']==completed['count']
        manifest={'version':'portwatch-local-critical-v1','verifiedAt':datetime.now(timezone.utc).isoformat(),
                  'source':begin,'completion':completed,'databases':files,
                  'notIncluded':'Provider caches, full-volume originals, files and release backup sets. This is a critical DB export, not a full volume backup.'}
        (destination/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
        checks=''.join(r['sha256']+'  databases/'+r['path']+'\n' for r in files)
        checks+=digest(destination/'manifest.json')+'  manifest.json\n'
        (destination/'SHA256SUMS.txt').write_text(checks,encoding='utf-8')
        print(json.dumps({'verifiedDatabases':len(files),'databaseBytes':sum(r['bytes'] for r in files),
                          'destination':str(destination),'manifestSha256':digest(destination/'manifest.json'),
                          'checksumListSha256':digest(destination/'SHA256SUMS.txt')}),flush=True)
    finally:
        if opened is not None:opened.close()
        if process and process.poll() is None:
            process.terminate();process.wait(timeout=20)
        removed=not registered
        if registered:
            for attempt in range(5):
                try:
                    keys=railway(lookup)['sshPublicKeys']['edges']
                    for item in keys:
                        if item['node']['name']==keyname:
                            railway('mutation($id:String!){sshPublicKeyDelete(id:$id)}',{'id':item['node']['id']})
                    removed=not any(item['node']['name']==keyname for item in railway(lookup)['sshPublicKeys']['edges'])
                    if removed:break
                except (RuntimeError,OSError,ValueError):pass
                time.sleep(2)
        (evidence/'export-key-removed.json').write_text(json.dumps({'name':keyname,'removed':removed},indent=2))
        for item in (key,Path(str(key)+'.pub')):
            assert item.parent==evidence
            if item.exists():item.unlink()
        if not removed:raise RuntimeError('Temporary SSH key removal is not verified')


if __name__=='__main__':main()
