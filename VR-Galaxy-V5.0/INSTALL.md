# Install (Mac terminal)

1. Unzip the package. Preview `preview.html` in a browser or use the GitHub README preview.
2. Clone your profile repository if needed: `git clone https://github.com/VIKNESHRAJD/VIKNESHRAJD.git`.
3. Copy `README.md`, `assets/`, `scripts/`, and `.github/workflows/vr-observatory.yml` into the clone. Keep all unrelated files. Do not overwrite other workflows. Inspect `git status` and `git diff` before committing.
4. `git add README.md assets scripts/generate.py .github/workflows/vr-observatory.yml`
5. `git commit -m "V5.0 — VR Galaxy Observatory"` and `git push`.
6. On GitHub, open Actions → VR Observatory → Run workflow on the default branch. The workflow uses the repository's built-in token, not a personal token. Allow contents write if your repo/org policy permits. Review third-party actions and pin them to verified commit SHAs before enabling if required by your security policy.
7. On first successful run, the activity placeholder, skyline and snake become real generated contributions. Schedule runs daily at 06:00 IST (00:30 UTC), subject to GitHub scheduling delays. If a step fails, see the Actions log; the existing assets stay in place until successful commit.

No changes have been pushed from this draft. To revert after installation, use `git revert <your-V5-commit>` and push (also revert generated commits if needed).
