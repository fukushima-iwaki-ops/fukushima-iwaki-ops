CONTRIBUTING — Audit Packages Guidelines
========================================

Rules (short)
-------------
- Text-only changes for packages: audit package directories should contain only text-based artifacts (reports, manifests, logs, checklists).
- One package = one directory under `audit_packages/`.
- Do NOT rename package directories.
- Do NOT edit frozen packages. Once a package is frozen (tag created and pushed), treat it as immutable.

How to add a new package (safe flow)
------------------------------------
1. Create a new package directory with a unique package id:
   - Example id: `audit-2026-01-24-01`.
2. Add package files (text only). Include a `README.md` and a minimal `manifest.json`.
3. Locally stage and test:
   - `git add audit_packages/<package_id>`
   - `git status` to review staged changes
4. Commit:
   - `git commit -m "Add audit package <package_id>"`
5. Freeze when ready:
   - Create an annotated tag (example): `git tag -a "audit/<package_id>/frozen-$(Get-Date -Format yyyy-MM-dd)" -m "Freeze <package_id>"`
6. Push branch and tags:
   - `git push origin main`
   - `git push origin --tags`

If a mistake is found after freezing
-----------------------------------
- Do NOT modify the frozen package.
- Create a new package that references the frozen package id and contains any corrections or errata.

Why these rules
----------------
- Single-directory packages simplify review and discovery.
- Freezing via tags provides exact, immutable snapshots for audits and evidence chains.
- Text-only policies keep diffs reviewable and avoid surprises from CRLF/binary drift.

Questions
---------
Open an issue for process changes or ask the repo maintainers.