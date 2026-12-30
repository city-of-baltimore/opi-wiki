# Contributing

**Content contributions:** see the published
[Contributing](docs/resources/contributing.md) page — it is the source of
truth for suggesting edits, reporting errors, and how review works. No
GitHub or Markdown knowledge required there.

**New to the product or repository?** Read
[`onboarding.md`](onboarding.md) for the plain-language product, content model,
review flow, and local-preview overview.

**Looking for something else?**
[Which document answers which question](README.md#which-document-answers-which-question)
maps the guides and supporting sections.

## Working in this repo

```bash
task setup      # one-time: installs dependencies and the pre-push gate
task serve      # http://127.0.0.1:5208/opi-wiki/ (stop with Ctrl+C)
task ci         # static checks only (pull requests targeting main)
task prepush    # static checks, tests, strict build and built-site checks
```

The pull-request workflow runs only the first tier of [the verification
plan](scripts/verify.py). The GitHub web editor cannot run the local hook.
Have a maintainer run `task prepush` on the proposed revision before merging
web edits. The Pages workflow runs `task validate`, which also exercises
the site in Chromium before publication.

- Keep navigation and links current. The static checks cover raw HTML links
  in Markdown. The pre-push plan also checks the generated files, including
  links produced by macros. A section link needs an actual landing page.
  Check external destinations and section bookmarks separately.
- The source-language ratchet runs in the static tier; the pre-push and deploy
  gate also inspect the exact rendered HTML for every canonical page.
- Record completed reviews in `.metadata.yml`. Use `YYYY-MM-DD` for both
  dates. `last_reviewed` cannot be in the future. Set `next_review` to today
  or a future date within 200 days of `last_reviewed`. A review due today
  passes. Change the dates only after reviewing the content.
- Python automation is linted (ruff), typed (mypy --strict), and tested
  (pytest). New or changed automation ships with tests.
- Repo conventions live in [`AGENTS.md`](AGENTS.md) and the README; follow
  the page data model (`page_header()`, `.cards.yml`, `.data.yml`) instead
  of hand-rolled markup.

Follow the [editorial review tiers](README.md#editorial-workflow).
Substantive edits need section-owner review on the pull request. Structural
changes need recorded ED/CDO sign-off. A maintainer may commit typo fixes
directly to `main` under the same publication holds as any other change.
