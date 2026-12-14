# Publishing

The **Website** workflow (`.github/workflows/pages.yml`) builds and checks the site on every push to `main`, then publishes it to GitHub Pages at [maddie.etworks.xyz](https://maddie.etworks.xyz/). A failed check stops the publish, so the live site is always the last good build.

This GitHub wiki is published from the `wiki/` folder by the **Publish wiki** workflow. GitHub only creates a wiki once you open the Wiki tab and save a page, so do that once.
