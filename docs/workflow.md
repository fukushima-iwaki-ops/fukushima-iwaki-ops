docs/workflow.md — Step-by-step workflow
=======================================

This document shows a minimal, repeatable workflow for creating and freezing an audit package. PowerShell-first commands are shown first, with a bash equivalent below each step.

1) Prepare your git environment (recommended)
PowerShell:
  git config --global core.autocrlf false
Bash:
  git config --global core.autocrlf input

2) Create a new package directory
PowerShell:
  $id = "audit-$(Get-Date -Format yyyy-MM-dd)-01"
  New-Item -ItemType Directory -Path "audit_packages\$id"
  Set-Location "audit_packages\$id"
Bash:
  id="audit-$(date +%F)-01"
  mkdir -p "audit_packages/$id"
  cd "audit_packages/$id"

3) Add package files (example)
PowerShell:
  New-Item -Path "README.md" -Value "# $id`nDescribe this audit package."
  New-Item -Path "manifest.json" -Value "{`n  \"id\": \"$id\"`n}"
Bash:
  printf "# %s\nDescribe this audit package.\n" "$id" > README.md
  printf '{\n  \"id\": "%s"\n}\n' "$id" > manifest.json

4) Stage and inspect changes
PowerShell:
  Set-Location -Path ../../
  git add "audit_packages\$id"
  git status --porcelain
Bash:
  cd ../../
  git add "audit_packages/$id"
  git status --porcelain

5) Commit
PowerShell / Bash:
  git commit -m "Add audit package $id"

6) Freeze (create annotated tag) — do this when the package is final
PowerShell:
  $tag = "audit/$id/frozen-$(Get-Date -Format yyyy-MM-dd)"
  git tag -a $tag -m "Freeze $id"
Bash:
  tag="audit/$id/frozen-$(date +%F)"
  git tag -a "$tag" -m "Freeze $id"

7) Push commit and tags
PowerShell / Bash:
  git push origin main
  git push origin --tags

Notes
-----
- Do not edit or rename a frozen package directory. If changes are required after freezing, create a new package.
- Keep package contents text-only for easy diffs and long-term preservation.
- The tag naming convention is flexible; the team should standardize on one format (this repo recommends `audit/<package_id>/frozen-YYYY-MM-DD`).