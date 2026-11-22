# Encrypted R2 backup copies — approval required

No bucket, token, environment variable, upload, lifecycle rule or cloud billing
change has been created. This is an optional off-volume proposal. It does not
authorize changing production or deleting any local backup.

## Proposed storage and verification

Use a private Cloudflare R2 **Standard** bucket through its S3-compatible API.
Create one compressed archive per verified critical/full set rather than one
object per database or raw receipt. Keep the on-volume two-critical/one-full
policy. Proposed off-volume retention is the latest 30 critical copies and four
weekly full copies, with manifests and restore tools inside each archive.
Actual deploy frequency determines how many days 30 critical copies cover.
[Cloudflare S3 compatibility](https://developers.cloudflare.com/r2/api/s3/api/).

Encrypt the compressed archive before it leaves the volume, for example with
the recipient-key mode of [age](https://github.com/FiloSottile/age). Include the
private file manifest inside encryption. Record only the set ID, source/target
SHAs, kind, ciphertext hash, size and verification status in external rollback
metadata. Preserve original source dates and archive hashes.

The runtime uploader needs a backup encryption recipient, not the restore
private key. Supply S3 credentials only through environment variables such as
`R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_ACCOUNT_ID`, `R2_BUCKET`,
`R2_ENDPOINT`, and `PORTWATCH_BACKUP_AGE_RECIPIENT`. A trusted restore process
receives its private identity through its own environment. Do not write AWS
credential files, keys into the repository, or secrets into logs/CLI arguments.
R2 also encrypts stored objects at rest and uses TLS in transit.
[Cloudflare data security](https://developers.cloudflare.com/r2/reference/data-security/).

Upload only a locally verified set. Read the remote ciphertext back as a stream
and compare its SHA-256 with the trusted local receipt. Do not treat an S3 ETag
as a SHA-256 checksum. Perform a decrypt/extract/SQLite integrity restore drill
in an isolated approved environment before depending on the remote copy.
Only then mark the remote copy verified. Upload/verification failure preserves
the local verified copy and blocks any retirement that depends on the remote
copy. R2 is not currently a release gate because it has not been approved.

## Costs checked 22 November 2026

R2 Standard includes 10 GB-month, one million Class A operations and ten million
Class B operations per month. Above that, storage is $0.015/GB-month, Class A
$4.50/million and Class B $0.36/million. R2 egress is free. These allowances are
shared with other account use; billable units are rounded up.
[Official R2 pricing](https://developers.cloudflare.com/r2/pricing/).

The following is a planning scenario using conservative local archive budgets,
not a measured bill. It assumes at most one critical upload per day and one
full per week. More deploys increase transfer and may shorten retained history.

| Item | Planning amount | Expected monthly cost |
| --- | ---: | ---: |
| 30 critical copies at 100 MB | 3.000 GB retained | Within R2 free storage if allowance is available |
| Four full copies at 224 MB | 0.896 GB retained | Within R2 free storage if allowance is available |
| Combined steady storage | 3.896 GB before small manifests/encryption overhead | **$0 R2** within the shared free allowance |
| PUT/multipart/HEAD/GET verification | Hundreds of requests, not millions | **$0 R2** within the shared operation allowances |
| Railway upload egress at $0.05/GB | 3.896 GB/month | About **$0.20/month** in metered Railway usage before included credit |
| Initial extra retained/bootstrap full copies | Up to 0.352 GB in this scenario | About $0.02 one-time Railway egress; still within R2 free storage |

Railway’s outbound traffic is separately priced; R2’s free egress does not make
uploads from Railway free. Compression/verification also uses a small amount of
existing service CPU whose duration has not been measured. No plan upgrade is
part of this proposal. [Railway resource pricing](https://docs.railway.com/pricing).

## Boundaries and decision

R2 backup copies protect against volume loss. They do not shrink the live
607 MB weather ledger or stop its history growing. The conservative local
growth projection remains about 0.708 GB/week after file retention and backup
compression. Lossless runtime history compaction or a cold-history store with
tested as-of access is separate work and is not implemented here.

An approval should explicitly cover bucket/token setup, the encryption/restore
key process, upload and restore verification, off-volume retention, and any
local retirement that relies on the remote copies. Until then, all backups
remain on the production volume and the application release remains held.
