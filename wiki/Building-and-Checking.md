# Building and checking

```sh
python3 site/build.py --offline   # builds _site/ without asking GitHub for live data
python3 site/check.py             # checks the build
```

The checker fails on broken links and anchors, images without alt text, missing titles, and pages missing from the search index. The site is plain HTML, CSS and a little JavaScript, and works with JavaScript off. The script only adds search, copy buttons and the "On this page" highlight.
