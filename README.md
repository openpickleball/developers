# openpickleball/developers

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/openpickleball/developers/badge)](https://scorecard.dev/viewer/?uri=github.com/openpickleball/developers)

The developer site for OPEN, the Open Pickleball Evaluation Network, served at [dev.openpb.org](https://dev.openpb.org). It explains how OPEN works for a technical audience: the architecture, the tech stack, and how a match becomes a rating. For language models, it also publishes [llms.txt](https://dev.openpb.org/llms.txt), a list of its pages, and [llms-full.txt](https://dev.openpb.org/llms-full.txt), the text of every page in one file.

> **Project status:** OPEN is in early development. No official OPEN rating is live. Pilot ratings are unofficial and can change. Confirmed matches recorded in the pilot carry over and count toward official ratings. The rating engine is the reference implementation of the OPEN rating method, and its outputs are not OPEN ratings.

## Preview locally

With [uv](https://docs.astral.sh/uv/) installed:

```bash
uv run zensical serve
```

The site is then at http://localhost:8000. It is built with [Zensical](https://zensical.org). See [CONTRIBUTING.md](CONTRIBUTING.md) for how to write and check pages.

## Security

Please report security problems privately, as the [security policy](https://github.com/openpickleball/.github/blob/main/SECURITY.md) describes.

## License

The site's text is licensed under CC BY 4.0, in `LICENSE`. The build configuration, workflows, and any scripts are licensed under Apache-2.0, in `LICENSE-APACHE`. See [how OPEN is licensed](https://github.com/openpickleball/.github/blob/main/LICENSING.md).
