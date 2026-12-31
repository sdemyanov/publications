# demyanov.net

The archive has an index at `/` and separate `/research/` and `/articles/` pages. Each full text has HTML, Markdown and plain-text versions. The build also writes a sitemap and a text index at `/llms.txt`.

To build from a trusted checkout, use Python 3.12, lxml and Pandoc 3.1. Run the following from the repository root.

```sh
work=$(mktemp -d)
cp website/{build.py,check.py,style.css,mark.svg,sergey-demyanov.jpg} "$work/"
ln -s "$PWD" "$work/content"
(cd "$work" && python3 build.py && python3 check.py)
echo "$work/dist/"
```

Only the generated dist directory belongs on the public server. The build reads the five Markdown files listed in build.py and copies the associated PDFs and figures. Changes to those sources appear on the next successful server build. To add a new entry, update the publication list, links and checks, then deploy the reviewed build files. The scheduled job treats the remote repository as content and never executes downloaded code.
