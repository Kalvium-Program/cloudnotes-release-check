# CloudNotes Release Check

CloudNotes is a note-taking app. This local lab models how requests reach the app and what happens when a server zone goes offline.

## Run the checks

From the repository root, run `python3 scripts/check.py all`. Use Python 3; the checks need no extra packages. The starter is expected to fail.

| Check | File | What it tests |
| --- | --- | --- |
| `python3 scripts/check.py network` | `config/dns.json`, `config/gateway.json` | DNS target and gateway destination |
| `python3 scripts/check.py dns` | `config/dns.json` | DNS target only |
| `python3 scripts/check.py gateway` | `config/gateway.json` | Backend group and TCP port only |
| `python3 scripts/check.py availability` | `config/deployment.json` | Backend placement and simulated zone outages |

[`docs/lab-spec.md`](docs/lab-spec.md) describes the intended request path. The checks read repository files only. They do not contact a server or change your machine’s network settings.
