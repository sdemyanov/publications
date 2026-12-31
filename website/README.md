# demyanov.net

The home page lists Essays before Research Papers. The original URLs remain at `/articles/` and `/research/`. The latter displays each abstract in the HTML. Each entry has a standalone page, a Markdown document and a text version. The sitemap lists canonical HTML pages. The text index at `/llms.txt` separates complete papers, supplementary material and abstracts.

To build from a trusted checkout, use Python 3.12, lxml and Pandoc 3.1. Run the following from the repository root. The five additional Markdown snapshots come from the public site. Only the reviewed public copies are used. No access to private drafts is required.

```sh
set -eu
work=$(mktemp -d)
cp website/{build.py,check.py,style.css,mark.svg,sergey-demyanov.jpg} "$work/"
mkdir -p "$work/content/papers"
cp -R taxing-wealth-without-filing could-a-wealth-tax-replace-the-income-tax my-daughter-will-help-pay-for-your-retirement "$work/content/"
for slug in assessment-without-appraisal valuation-by-open-refusal money-velocity capital-mobility equity-backed-dollar; do
    curl -fsS "https://demyanov.net/research/$slug/text.md" -o "$work/content/papers/$slug.md"
done
(cd "$work" && python3 build.py && python3 check.py)
echo "$work/dist/"
```

Only the generated dist directory belongs on the public server. The scheduled server build reads the original five Markdown sources and their attachments from GitHub, and adds five pinned Markdown snapshots from local storage. Updating a private draft never changes those snapshots. To change an entry, deploy a reviewed snapshot and rerun the checks. The scheduled job never executes downloaded code.
