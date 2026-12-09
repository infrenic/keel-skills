# Security

Keel Skills contains only Markdown instructions and JSON manifests. Nothing in a plugin runs code when you install it. The only script in the repo, `.github/scripts/check_skills.py`, runs in CI and is never installed.

Skills still shape what your agent does with your permissions, so a harmful instruction would be a security issue. If you find one, or any way a skill could lead an agent to leak data, act without approval or follow injected instructions, please report it privately through [GitHub security advisories](https://github.com/infrenic/keel-skills/security/advisories/new) rather than a public issue. We aim to respond within 3 business days.

To vet any third-party skill before installing it, use the `skill-security-review` skill in `keel-foundation`.
