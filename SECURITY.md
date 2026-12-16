# Security Policy

## Supported versions

| Version | Supported |
| --- | --- |
| 1.1.x | Yes |
| 1.0.x | No |

## Reporting a vulnerability

Report privately through GitHub's [private vulnerability reporting](https://github.com/seira-14/unslop/security/advisories/new). If that form is unavailable, open a normal issue that asks for a private channel and leave the details out of the public thread.

Please include the affected version or commit, the exact command you ran, and what happened. A short reproduction script helps more than a long description.

## What to expect

- Acknowledgement within 7 days.
- A fix or a written explanation within 30 days for confirmed issues.
- Credit in the advisory and the changelog unless you ask to stay anonymous.

## Scope

The installer and the audit CLI are the parts that touch a machine, so these are the areas that matter most:

- `skills/unslop/scripts/install.py` copies `SKILL.md`, `references/`, and the Python scripts into a harness skills directory. It never deletes files outside its own target directory and it never calls the network.
- `skills/unslop/scripts/unslop_audit.py` reads only the paths you pass on the command line. It does not follow URLs, download content, or execute scanned files.
- The skill instructions are plain Markdown. A malicious edit to `SKILL.md` is a supply chain issue, so install from a tagged release or a commit you have reviewed.

Out of scope: findings that require an already compromised machine, and reports about text the audit tool chooses to score in a way you disagree with. Style disagreements belong in the issue tracker, not in a security report.
