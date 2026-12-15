# Publish with GitHub Pages

[Program home](README.md) · [All resource files](RESOURCE_FILES.md)

## Site and workflow

The expected project-site URL is **https://oel8ca.github.io/togaf-learning/**. It becomes available after GitHub Pages is enabled and the first workflow deployment succeeds. All assets use relative paths, so the guide also works below a repository subpath or on a custom domain.

The workflow in `.github/workflows/pages.yml`:

1. Runs on pushes to `main`, pull requests targeting `main`, and manual dispatch.
2. Uses Python 3.12 to build the file catalog and static guide into `_site/`.
3. Restores missing internet PDFs from their manifest URLs, verifies recorded checksums, and checks source content, local links, deployment links, resource copies, and JavaScript syntax.
4. Uploads **only `_site/`** as a Pages artifact on `main`.
5. Deploys that artifact with GitHub's Pages actions and the `github-pages` environment.

Pull requests validate the build but do not deploy. Deployment uses the built-in `GITHUB_TOKEN` with `pages: write` and `id-token: write` only on the deploy job. No personal access token or custom secret is needed. The build reuses checked-in PDFs and downloads only missing copies with `--ensure`. Every copy must match its recorded SHA-256; changed publisher files fail with an actionable message instead of silently updating provenance. Prefer committing resource copies to keep builds independent of publisher availability. `--check` remains the offline-only verification mode.

## One-time repository setup

1. Add and commit the project files, including `.github/workflows/pages.yml`, scripts, guide assets, Markdown, images, and `resources/`. `_site/` and Python caches are ignored.
2. Push the changes to the repository's `main` branch, normally through your feature-branch/pull-request workflow.
3. In **Settings → Pages → Build and deployment → Source**, select **GitHub Actions**.
4. Open **Actions → Build and deploy study guide**. Let the push-triggered run complete or select **Run workflow** on `main` after enabling Pages.
5. Follow the URL from the deployment job or **Settings → Pages**. If environment protection requires review, approve the `github-pages` deployment in GitHub.

This repository is prepared locally; adding the files does not itself enable the repository setting, create a commit, push changes, or make the site live.

## What the site contains

- The complete generated guide and its Markdown source pages.
- All existing PDF course materials, BoK volumes, practice papers, Word templates, and diagrams.
- Downloaded public certification PDFs in `resources/internet/`, with original URLs, retrieval timestamps, sizes, and SHA-256 checksums in `resources/internet-sources.json`.
- A direct [file catalog](RESOURCE_FILES.md) and generated HTML folder indexes, because GitHub Pages does not provide automatic directory listings.

The deployed files are downloadable by the site's audience. The supplied materials retain their original licensing/use restrictions; GitHub Pages does not add authentication to the PDFs, and authenticated Bosch source links remain accessible only with Bosch access. Repository visibility and Pages-site visibility are separate settings. This layout includes the existing resources as requested; it does not change their use rights.

## Local build and preview

```bash
python3 scripts/download_resources.py --check
python3 scripts/build_pages.py
python3 scripts/check_guide.py
python3 scripts/check_pages.py
node --check guide.js
python3 -m http.server 8000 --directory _site
```

Open **http://localhost:8000/**. Stop the preview with Ctrl+C. `build_pages.py` regenerates `RESOURCE_FILES.md` and the root `index.html`, then replaces only the project's generated `_site/` directory. It copies resources byte-for-byte, excludes `.DS_Store`, creates folder indexes, and writes `.nojekyll`. No Jekyll configuration, package installation, or database is required.

## Add or refresh a referenced file

1. Put supplied/local files under `resources/` and link to their exact paths in the weekly guide or library. Spaces and non-ASCII names must be URL-encoded in Markdown link targets.
2. For a public internet PDF, add its title, HTTPS URL, and resource-relative destination to `resources/internet-sources.json`.
3. Run `python3 scripts/download_resources.py` to save a real PDF copy and record its timestamp/checksum. The downloader rejects HTML login/error pages masquerading as PDFs.
4. Rebuild and run the checks above. The file catalog adds direct links automatically, including every individual Word template.
5. Commit the new file and manifest with the source changes. The next merge/push to `main` rebuilds and publishes the site.

Web pages used as live reference/navigation links remain web links. They are not binary document downloads. Bosch Docupedia source pages require authentication and are not scraped into the public resource folder. Avoid substituting a login screen for a missing publication.

## Progress and updates

The [study calendar](STUDY_CALENDAR.md) is the default landing page. It tracks 56 daily sessions with start date, per-session due-date overrides, completion timestamps, and to-do/today/overdue/completed filters. Daily checkboxes in the weekly guides and calendar stay aligned. Extra checklists remain saved but are excluded from the daily completion total.

Progress stays in each visitor's browser, not in GitHub. Export progress before changing browser/device or moving from `file://` to the hosted site: those locations have separate browser storage. Import the backup on the published site to restore matching task IDs and dates. Version 2 backups include the calendar; version 1 checkbox backups are accepted and can have a start date added afterwards. Import replaces rather than merges progress. Same-site tabs refresh from browser storage events, but there is no automatic cloud/device synchronization or reminder service. GitHub Pages requires no new secret, service, or deployment action for this local-first calendar.

For deployment problems, inspect the failing Actions step. Missing local files fail the build before upload. A Pages configuration error normally means the repository's Pages source must be set to GitHub Actions. If you rename the default publishing branch, update all `main` trigger/condition references in the workflow.

Workflow structure follows [GitHub's custom Pages workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).
