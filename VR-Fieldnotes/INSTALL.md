# Install on macOS (review first)

Unzip the package. The README and assets are ready for local inspection. Do not run the workflows on main until you approve the preview.

```bash
git clone https://github.com/VIKNESHRAJD/VIKNESHRAJD.git
cd VIKNESHRAJD
git switch -c feature/vr-profile-v5
# Copy package contents into this clone; do not replace .git or delete unrelated files.
# Example, if the extracted folder is in Downloads:
cp -R ~/Downloads/VR-Fieldnotes/. .
python3 scripts/validate.py
git add README.md assets scripts .github/workflows INSTALL.md ATTRIBUTIONS.md CHANGELOG.md docs
git commit -m "V5.0 — Field Notes / multicolour research profile"
git push -u origin feature/vr-profile-v5
```

Open the branch README on GitHub and inspect it before merging. The refresh workflow runs on a branch push when scripts or workflow change; the scheduled runs operate on the default branch only. New manually dispatched workflows may need to exist on the default branch before GitHub allows dispatch. A token with the necessary workflow permission is needed when pushing workflow files. The repository Actions settings and branch protections must permit bot commits. If disabled, the initial graphics remain readable.

The generator uses Python standard library only. In a GitHub runner, GH_TOKEN is the built-in repository token. Do not add a private-access PAT. Calendar counts are GitHub-visible, possibly including anonymous private contributions according to public profile settings; repo names are public only. The initial atlas contains the previously verified public repository names; actual numerical activity is not filled until a successful refresh.

Rollback after a merge: revert the merge or the corresponding commit through GitHub; avoid force push. To discard an unmerged branch, delete it after review. The existing main branch remains unchanged by this package.

Third-party actions use documented mutable tags (including Pac-Man @main); review and pin exact SHAs before enabling automation on main. Network, GitHub rendering, external image availability, and actual Actions execution need testing online. The quote and icon widgets remain external; core panels are local.
