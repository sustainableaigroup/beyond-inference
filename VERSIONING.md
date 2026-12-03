# Versioning and Release Policy

This report recommends a method and a default value that others use to produce reported numbers. Every published version therefore stays available, unchanged, at its own permanent address, and every change between versions is recorded. The policy follows the one used for SAIG's [Closed AI Emissions Calculation](https://github.com/sustainableaigroup/ai-emissions/blob/main/VERSIONING.md).

## Version Identifiers

Versions are named `BI-MMYY` after the month of release, for example `BI-1226`. Each version has

- a git tag and GitHub Release with the same name, with the distributed PDF attached
- a DOI minted by Zenodo from that release (the Zenodo concept DOI always resolves to the latest version)
- a permanent URL, `https://reports.sustainableaigroup.com/beyond-inference/MMYY/`
- an entry in `versions.json`, which drives the version switcher and the "superseded" banner on every page

`https://reports.sustainableaigroup.com/beyond-inference/` always shows the latest version. Citations should use the permanent URL of the version, never the bare address.

A correction that changes a number and cannot wait for the next release ships as a point release, `BI-MMYY.1`, with its own tag, release, DOI and change record. Typos and broken links wait for the next release.

## What Never Changes

Once a version is released it is not edited. Archived versions live in `archive/MMYY/`, rendered from the release commit, with a `SHA256SUMS` file that the deploy workflow checks on every build. The build fails if any archived file has changed.

`main` renders on every push. Release work is done on a `release/MMYY` branch and merged on release day.

## Change Records

Every change between versions gets an identifier, `CMMYY-NN` (for example `C0627-03`), and one of four types.

| Type | Meaning | Badge in text |
|---|---|---|
| Method | Changes the recommended method or its boundary | Yes |
| Data | Updates a value, such as the default development ratio, from new evidence | Yes |
| Clarification | Rewords or expands text with no numerical effect | No |
| Editorial | Typos, links, formatting | No |

Each change record states the section, the type, the trigger (the disclosure, filing or study that prompted it) and the before and after values. The full record is kept in a Version History annex in the report, so the PDF carries it. GitHub release notes summarize it and link to the comparison between tags.

Method and Data changes are also marked where they occur with a `.change` block, which renders as a "Changed in MMYY" badge in the web version and as a marked note in the PDF. Section anchors are fixed with explicit IDs (`# 8. Provider-level development ratio {#sec-ratio}`) so that links between versions survive renamed or renumbered headings. Never change an existing ID.

## Release Checklist

1. Create `release/MMYY` from `main`. Make all changes there and log each one.
2. Update the version block at the top of `index.qmd` (version, date, PDF name, permalink, citation month, typst output file); `version`, `publication_date` and the `isIdenticalTo` URL in `.zenodo.json`; `version` and dates in `CITATION.cff`; and add the new entry to `versions.json` with `latest` pointing to it (`doi` stays `null` for now).
3. Open a pull request into `main`, review the preview, and merge on release day.
4. Download the PDF from the live site and run `scripts/freeze-version.sh MMYY path/to/BI-MMYY.pdf` on `main`. Add the version to the table in `README.md`. Merge through a pull request.
5. Publish a GitHub Release with the tag `BI-MMYY` on that merge commit, with the PDF attached. Zenodo mints the DOI.
6. Add the DOI to `versions.json`, `CITATION.cff` and `README.md`.
7. Check that both permanent URLs and PDFs resolve, the DOI resolves, and the previous version shows the superseded banner.
