# demyanov.net

Essays appear first, followed by Research Papers. Each finished work has its full text in static HTML, Markdown and a text file. The PDF link uses a same-origin download. The index at /llms.txt links to individual files, /llms-full.txt contains all works, and /research/full-text.txt contains just the research. A separate section contains later abstracts that differ from the SSRN versions.

Use Python 3.12, lxml and Pandoc 3.1. From a trusted checkout, run:

```sh
set -eu
work=$(mktemp -d)
cp website/{build.py,check.py,style.css,mark.svg,sd-96.png,apple-touch-icon.png,favicon.ico,sergey-demyanov.jpg} "$work/"
mkdir -p "$work/content/papers"
cp -R taxing-wealth-without-filing could-a-wealth-tax-replace-the-income-tax my-daughter-will-help-pay-for-your-retirement "$work/content/"
cp website/archive/* "$work/content/papers/"
for slug in assessment-without-appraisal valuation-by-open-refusal money-velocity capital-mobility; do
    curl -fsS "https://demyanov.net/research/$slug/text.md" -o "$work/content/papers/$slug.md"
done
(cd "$work" && python3 build.py && python3 check.py)
echo "$work/dist/"
```

The server uses local approved snapshots for the four Markdown files in the loop. It reads the public article sources and selected files in website/archive from GitHub. It does not run code from fetched commits. Only dist is public on the server. Keep print editions in sync with the essays when revising them.

The three article pairs in website/archive are SSRN 6201500 (equity-backed-dollar), 6287978 (decision-free-taxation), and 6297759 (central-bank-instruments). The PDFs are originals. Their text versions normalize line wraps and ligatures and preserve wide tables in fixed-width blocks. The separate equity-risk-sharing abstract is the later conference version. The two open-refusal PDFs are the author's November 9 working papers. The essay PDFs are print editions of the HTML.
