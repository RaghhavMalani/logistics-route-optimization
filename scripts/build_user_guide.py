"""Resolve local figure keys and export a readable, source-linked guide PDF."""
from __future__ import annotations
import hashlib
import html
import json
from pathlib import Path
import re

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4, A3, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Flowable, Frame, KeepTogether, NextPageTemplate,
    PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted,
)
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / 'docs/guide'
SHOTS = GUIDE / 'screenshots'
MD = GUIDE / 'USER_GUIDE.md'
FONT = Path('C:/Windows/Fonts')
for name, filename in [('Guide','segoeui.ttf'),('GuideBold','segoeuib.ttf'),('GuideItalic','segoeuii.ttf'),('GuideMono','consola.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(FONT / filename)))
pdfmetrics.registerFont(TTFont('GuideSymbol',str(FONT/'seguisym.ttf')))
pdfmetrics.registerFontFamily('Guide', normal='Guide', bold='GuideBold', italic='GuideItalic', boldItalic='GuideBold')


def diagram():
    image = Image.new('RGB',(1440,420),'#f8f8f3')
    draw = ImageDraw.Draw(image)
    bold = ImageFont.truetype(str(FONT/'segoeuib.ttf'),30)
    regular = ImageFont.truetype(str(FONT/'segoeui.ttf'),23)
    boxes = [
        (35,65,425,250,'01  COMPANY','Compare and approve','Private fleet / cargo basis'),
        (525,65,915,250,'02  PORT','Review and issue','Audited advisory boundary'),
        (1015,65,1405,250,'03  VESSEL','Acknowledge, then accept','Receipt differs from acceptance'),
    ]
    for x1,y1,x2,y2,title,line,note in boxes:
        draw.rounded_rectangle((x1,y1,x2,y2),radius=8,fill='white',outline='#939b95',width=2)
        draw.text((x1+24,y1+20),title,font=bold,fill='#c9461a')
        draw.text((x1+24,y1+80),line,font=regular,fill='#22342f')
        draw.text((x1+24,y1+125),note,font=ImageFont.truetype(str(FONT/'segoeui.ttf'),20),fill='#53615b')
    for x1,x2 in [(425,525),(915,1015)]:
        draw.line((x1+8,155,x2-14,155),fill='#22342f',width=4)
        draw.polygon([(x2-14,155),(x2-30,145),(x2-30,165)],fill='#22342f')
    draw.line((1210,270,1210,330,230,330,230,270),fill='#c9461a',width=3)
    draw.polygon([(230,270),(220,286),(240,286)],fill='#c9461a')
    draw.text((445,345),'Port modelled outcome → Company completion',font=regular,fill='#22342f')
    image.save(GUIDE/'decision-flow.png')


def control_meaning(row):
    label = row['label']
    lower = label.lower()
    target = row.get('target')
    if lower == 'run outcome pass':
        return 'Score eligible retained outcomes through the learning tool. Simulated/ineligible demo targets remain excluded.'
    if lower.startswith('portwatch.'):
        return 'Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory.'
    if target:
        if target.startswith(('http:','https:')):
            return 'Open the named source/evidence page; this does not refresh data or validate the claim.'
        return f'Navigate to `{target}`; the active role and sandbox still apply. No approval is recorded by navigation.'
    if row['kind'] == 'summary':
        return 'Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card.'
    if row['kind'] == 'select':
        return 'Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval.'
    if 'approve and issue' in lower:
        return 'Confirm Port review, approval, handoff and issue with every underlying transition audited; Vessel sees the issued advisory.'
    if 'acknowledge' in lower:
        return 'Record receipt of the advisory. Acceptance is a separate later transition.'
    if 'accept' in lower:
        return 'Record the explicit Vessel response after acknowledgement; Port/Company see acceptance.'
    if 'approve' in lower:
        return 'Confirm the named human option through the audited workflow. Company approval passes the proposal to Port.'
    if 'outcome' in lower and any(w in lower for w in ['run','reveal']):
        return 'Run/reveal the explicitly modelled outcome for this sandbox or mission; it is not a real eligible operational target.'
    if any(w in lower for w in ['calculate','simulate','optimis','optimiz','decide','specialist','what should','shock']):
        return 'Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action.'
    if row['kind'] == 'tab':
        return 'Switch to this named panel view of the retained record; this does not advance its workflow.'
    if any(w in lower for w in ['computed','reviewed','proposed','issued','observed']):
        return 'Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state.'
    if any(w in lower for w in ['play','pause','reset','×','+0h','+24h','+48h','+72h','+96h','restart','modelled hour']):
        return 'Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer.'
    if any(w in lower for w in ['close','exit','expand','collapse','back','next','previous']):
        return 'Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition.'
    if any(w in lower for w in ['utilisation','dwell','crane workload','queue','storage pressure']):
        return 'Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection.'
    if any(w in lower for w in ['wind','rain','weather','severe','precipitation']):
        return 'Inspect/filter the retained weather field or evidence. Read its printed unit, valid time, source and stale/unavailable label.'
    if any(w in lower for w in ['scenario','illustrative','fictional']):
        return 'Select or acknowledge a declared demonstration input; it remains fictional/modelled, never observed operations.'
    if any(w in lower for w in ['plan','compare','frontier','robust','money','business','cargo risk','why','timeline','evidence']):
        return 'Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values.'
    if any(w in lower for w in ['layer','filter','container','tanker','bulk','lng','underway','anchored','moored','all','reset']):
        return 'Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged.'
    if row['kind'] == 'input':
        return 'Edit the labelled scenario, display or query field. Its parent card defines unit and range; no independent validation claim follows from entry.'
    return 'Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval.'


def resolve_markdown():
    records = json.loads((SHOTS/'CAPTURE_INVENTORY.json').read_text(encoding='utf-8'))
    lookup = {row['id']:row for row in records}
    text = MD.read_text(encoding='utf-8')
    # Re-running the exporter updates generated keys/index without duplication.
    text = re.sub(r'<!-- GENERATED INDEX START -->.*?<!-- GENERATED INDEX END -->','',text,flags=re.S)
    text = re.sub(r'<!-- FIGURE START:([^ ]+) -->.*?<!-- FIGURE END -->',lambda m:f'<!-- FIGURE:{m[1]} -->',text,flags=re.S)
    def figure(match):
        key = match[1]
        if key not in lookup:
            raise ValueError(f'Missing capture {key}')
        record = lookup[key]
        lines=[f'<!-- FIGURE START:{key} -->',f'![{key}: {record["path"]}](screenshots/{key}.png)',f'**Figure {key}.** Local `{record["path"]}`, 1440 × 900. Numbered callouts:']
        for pin in record['callouts']:
            label=pin['label'].replace('|','/').replace('`',"'")
            lines.append(f'{pin["number"]}. {label}. The chapter text explains this region and its actions.')
        lines.append('<!-- FIGURE END -->')
        return '\n\n'.join(lines)
    text = re.sub(r'<!-- FIGURE:([^ ]+) -->',figure,text)
    # Complete control labels live in JSON; group repeated data-row interactions here.
    common_targets = set()
    navigation=(ROOT/'india-portwatch-terminal/src/components/app/navigation.ts').read_text(encoding='utf-8')
    common_targets.update(re.findall(r'to: "([^\"]+)"',navigation))
    excluded={'Skip to workspace','Open command palette','Expand navigation','Collapse navigation','Sources evidence','SOURCES','Workspace sign-in','Research'}
    index=['<!-- GENERATED INDEX START -->','### 12.3 Captured control reference','Common header, navigation, source-strip, map and clock controls are defined in chapter 2. This index lists additional named controls by route. Repeated fictional vessel/port rows share the row-selection behaviour described in the role chapter. Empty/unlabelled controls remain in the machine-readable inventory for audit; no capability is invented for them.']
    paths={}
    for record in records:
        paths.setdefault(record['path'].split('?')[0],[]).append(record)
    def data_row(label):
        return len(label)>90 or (len(label)>35 and bool(re.search(r'\b(?:UNDERWAY|MOORED|INBOUND|OUTBOUND|ANCHORED|PASSING|SERVICE|Container|Bulk carrier|LNG / LPG)\b|IN[A-Z]{3}-SHP-',label)))
    routes_per_control={}
    examples={}
    for path,group in paths.items():
        for record in group:
            for row in record['controls']:
                label=row['label'].strip()
                if label and not data_row(label) and label not in excluded and row.get('target') not in common_targets and row.get('target')!='/sources':
                    routes_per_control.setdefault(label,set()).add(path)
                    examples.setdefault(label,row)
    shared={label for label,routes in routes_per_control.items() if len(routes)>=3}
    index.extend(['#### Repeated named controls','These controls recur on several routes. Their state belongs to the panel/clock named on screen.','| Control | Type / state | Meaning and effect |','|---|---|---|'])
    for label in sorted(shared):
        row=examples[label]
        index.append(f'| {label.replace("|","/")} | {row["kind"]} | {control_meaning(row)} |')
    for path, group in paths.items():
        unique={}
        data_rows=set()
        for record in group:
            for row in record['controls']:
                label=row['label'].strip()
                if data_row(label):
                    data_rows.add(label)
                    continue
                if not label or label in excluded or label in shared or label.startswith('Demo role:') or row.get('target') in common_targets or row.get('target')=='/sources':
                    continue
                if len(label)>180 or re.match(r'^(CD|PD|VD|AD)\s',label):
                    continue
                unique.setdefault((row['kind'],label),row)
        index.extend([f'#### `{path}`',f'Capture evidence: `{group[0]["id"]}.png`. Values and dates in these figures belong to the local retained/demo context.','| Control | Type / state | Meaning and effect |','|---|---|---|'])
        for row in unique.values():
            label=row['label'].replace('|','/').replace('\n',' ')
            state=row['kind']+(' · disabled in capture' if row.get('disabled') else '')
            meaning=control_meaning(row).replace('|','/')
            index.append(f'| {label} | {state} | {meaning} |')
        if not unique:
            index.append('| Retained state / common workspace controls | Read-only context | Use the role and source chapters; no additional action was exposed in this captured state. |')
        if data_rows:
            index.append('| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |')
    index.extend(['### 12.4 Supporting screen atlas','The following first-view figures show the supporting role pages. Continuations, alternate states and complete control/text inventories are retained in the screenshots folder.'])
    main={match[1] for match in re.finditer(r'<!-- FIGURE START:([^ ]+) -->',text)}
    for path, group in paths.items():
        chosen=next((r for r in group if r['id'].startswith(('company-company-','port-port-','vessel-vessel-','admin-admin-')) and not re.search(r'-\d+$',r['id'])),None)
        if chosen and chosen['id'] not in main:
            index.extend([f'#### {path}',f'<!-- FIGURE:{chosen["id"]} -->'])
    index.append('<!-- GENERATED INDEX END -->')
    appendix='\n'.join(index)
    appendix=re.sub(r'\n(#{3,4} [^\n]+)\n',r'\n\n\1\n\n',appendix)
    appendix=appendix.replace('\n| Control |','\n\n| Control |')
    text += '\n\n'+appendix+'\n'
    text = re.sub(r'<!-- FIGURE:([^ ]+) -->',figure,text)
    MD.write_text(text,encoding='utf-8')
    return text,lookup


def inline(text):
    text = html.escape(text)
    text = re.sub(r'`([^`]+)`',r'<font name="GuideMono">\1</font>',text)
    text = re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',text)
    def link(m):
        target=m[2]
        if target.startswith(('http:','https:')):
            return f'<link href="{target}" color="#245e6c">{m[1]}</link>'
        if target.startswith('#'):
            return m[1]
        github='https://github.com/RaghhavMalani/logistics-route-optimization/blob/3aa285903d795d785b562d44502b6f72d5bf6f8d/'
        resolved=(GUIDE/target).resolve()
        try: rel=resolved.relative_to(ROOT).as_posix()
        except ValueError: return m[1]
        return f'<link href="{github+rel}" color="#245e6c">{m[1]}</link>'
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,text)
    text=text.replace('—','-').replace('–','-').replace('\u2011','-')
    text=''.join(f'<font name="GuideSymbol">{char}</font>' if ord(char)>127 and ord(char) not in pdfmetrics.getFont('Guide').face.charToGlyph else char for char in text)
    return text


STYLES = {}
for name,size,leading in [('Body',9.2,13.3),('H1',27,33),('H2',20,26),('H3',13.5,19),('H4',10.5,15),('Cell',8.1,11.6),('Small',8,11),('Code',8.3,11.8)]:
    STYLES[name]=ParagraphStyle(name,fontName='GuideBold' if name.startswith('H') else 'Guide',fontSize=size,leading=leading,textColor=colors.HexColor('#23352f'),spaceAfter=7 if name!='Cell' else 1,keepWithNext=name.startswith('H'))
STYLES['Code'].fontName='GuideMono'


class FigureSheet(Flowable):
    def __init__(self,key,record,intro=None):
        super().__init__();self.key=key;self.record=record;self.intro=intro or [];self.width=1130;self.height=776
    def draw(self):
        canvas=self.canv
        y=771
        for item in self.intro:
            p=Paragraph(item.text,STYLES['H3'] if item.style.name.startswith('H') else STYLES['Small'])
            _,height=p.wrap(1125,100)
            p.drawOn(canvas,0,y-height);y-=height+4
        canvas.setFont('GuideBold',13);canvas.setFillColor(colors.HexColor('#23352f'))
        canvas.drawString(0,y-12,'Figure '+self.key)
        canvas.setFont('Guide',9);canvas.drawRightString(1130,y-12,self.record['path'][:150]+'  |  localhost 1440 × 900')
        height=min(681.25,y-95);width=height*1.6
        canvas.drawImage(ImageReader(str(SHOTS/(self.key+'.png'))),(1130-width)/2,71,width=width,height=height,preserveAspectRatio=True,mask='auto')
        pins=self.record['callouts']
        for pos,pin in enumerate(pins):
            col=pos%3;row=pos//3
            p=Paragraph(f'<b>{pin["number"]}.</b> '+inline(pin['label']),STYLES['Small'])
            w,h=p.wrap(365,60)
            p.drawOn(canvas,col*378,65-row*23-h)


def footer(canvas,doc):
    w,h=canvas._pagesize
    canvas.setStrokeColor(colors.HexColor('#c9cec7'));canvas.line(32,32,w-32,32)
    canvas.setFont('Guide',7.3);canvas.setFillColor(colors.HexColor('#647068'))
    canvas.drawString(34,21,'PortWatch X  |  Frozen 3aa2859  |  Local retained/demo evidence  |  25 Nov 2026')
    canvas.drawRightString(w-34,21,str(doc.page))


class GuideDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable,FigureSheet):
            for item in flowable.intro:
                if item.style.name=='H2':
                    label=item.getPlainText();key='section-'+hashlib.sha256(label.encode()).hexdigest()[:14]
                    self.canv.bookmarkPage(key);self.canv.addOutlineEntry(label,key,level=0,closed=False)
            return
        if not isinstance(flowable, Paragraph):
            return
        name=flowable.style.name
        if name not in {'H1','H2','H3'}:
            return
        label=flowable.getPlainText()
        key='section-'+hashlib.sha256(label.encode()).hexdigest()[:14]
        self.canv.bookmarkPage(key)
        # Top-level chapter bookmarks keep a long reference manual navigable.
        if name in {'H1','H2'}:
            self.canv.addOutlineEntry(label,key,level=0,closed=False)


def export_pdf(text,lookup):
    path=GUIDE/'PortWatchX_User_Guide.pdf'
    doc=GuideDoc(str(path),pagesize=A4,title='PortWatch X - User Guide',author='PortWatch X',leftMargin=42,rightMargin=42,topMargin=44,bottomMargin=48)
    a4w,a4h=A4;fw,fh=landscape(A3)
    doc.addPageTemplates([
        PageTemplate(id='Text',pagesize=A4,frames=[Frame(42,48,a4w-84,a4h-92,id='body',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer),
        PageTemplate(id='Figure',pagesize=landscape(A3),frames=[Frame(30,36,fw-60,fh-62,id='figure',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer),
    ])
    story=[];lines=text.splitlines();i=0;body=[]
    def flush():
        if body:story.append(Paragraph(inline(' '.join(body)),STYLES['Body']));body.clear()
    while i<len(lines):
        line=lines[i].strip()
        if line.startswith('<!-- FIGURE START:'):
            flush();key=line[len('<!-- FIGURE START:'):-4].strip()
            intro=[]
            # Keep short instructions/headings with their image rather than on
            # a mostly empty preceding text page.
            while story and isinstance(story[-1],Paragraph) and (story[-1].style.name.startswith('H') or len(story[-1].getPlainText())<400):
                intro.insert(0,story.pop())
            if story and isinstance(story[-1],PageBreak):
                story.pop()
                if story and isinstance(story[-1],NextPageTemplate):story.pop()
            story.extend([NextPageTemplate('Figure'),PageBreak(),FigureSheet(key,lookup[key],intro),NextPageTemplate('Text'),PageBreak()])
            while i<len(lines) and '<!-- FIGURE END -->' not in lines[i]:i+=1
        elif line.startswith('<!--'):
            flush()
        elif line.startswith('!['):
            flush();imagepath=GUIDE/re.search(r'\]\(([^)]+)',line)[1]
            from reportlab.platypus import Image as RLImage
            picture=Image.open(imagepath);w=a4w-84;h=w*picture.height/picture.width
            story.append(RLImage(str(imagepath),width=w,height=h));story.append(Spacer(1,8))
        elif line.startswith('```'):
            flush();code=[];i+=1
            while i<len(lines) and not lines[i].startswith('```'):code.append(lines[i]);i+=1
            story.append(Preformatted('\n'.join(code),STYLES['Code'],maxLineLength=92))
        elif line.startswith('|'):
            flush();rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?',c or '-') for c in cells):rows.append(cells)
                i+=1
            i-=1
            if not rows:
                i+=1
                continue
            count=max(map(len,rows));width=a4w-84
            ratios={2:[.26,.74],3:[.23,.32,.45],4:[.13,.24,.31,.32]}.get(count,[1/count]*count)
            table=Table([[Paragraph(inline(cell),STYLES['Cell']) for cell in row]+['']*(count-len(row)) for row in rows],colWidths=[width*r for r in ratios],repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e9eee7')),('LINEBELOW',(0,0),(-1,0),.7,colors.HexColor('#8b9a8c')),('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#d4dbd1')),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
            story.extend([table,Spacer(1,10)])
        elif line.startswith('#'):
            flush();level=len(line)-len(line.lstrip('#'));heading=line[level:].strip()
            if level==2 and re.match(r'\d+\.',heading):
                if story:story.append(PageBreak())
            if heading.startswith('10.2 Page two'):story.append(PageBreak())
            story.append(Paragraph(inline(heading),STYLES['H'+str(min(level,4))]))
        elif not line:
            flush()
        elif re.match(r'^\d+\. ',line):
            flush();story.append(Paragraph(inline(line),STYLES['Body']))
        else:body.append(line)
        i+=1
    flush();doc.build(story)
    reader=PdfReader(path)
    empty=[i+1 for i,page in enumerate(reader.pages) if len((page.extract_text() or '').strip())<50]
    if empty:raise ValueError(f'Almost-empty pages: {empty}')
    report={'applicationSha':'3aa285903d795d785b562d44502b6f72d5bf6f8d','pages':len(reader.pages),'pdfBytes':path.stat().st_size,'pdfSha256':hashlib.sha256(path.read_bytes()).hexdigest(),'markdownBytes':MD.stat().st_size,'capturedScreens':len(lookup),'figurePages':sum(float(p.mediabox.width)>float(p.mediabox.height) for p in reader.pages),'emptyPages':empty}
    (GUIDE/'EXPORT_CHECK.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    diagram();text,lookup=resolve_markdown();export_pdf(text,lookup)
