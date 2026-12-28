# Workflow 1 Receipt: MuseAi-Instagram-Home-Feed-Follows

Receipt template for MuseAiBot GitHub Workflow 1 (29 steps), for the repository `MuseAiBot/MuseAi-Instagram-Home-Feed-Follows`.

Destination rule (Git-FED, 2026-12-24): repositories go to MuseAiBot GitHub, always. If MuseAiBot GitHub is not available, create it on GitLab until GitHub is working.

README banner rule (Git-FED, 2026-12-14): never use capsule-render banners, in any repo. No badges, no banners. README images are real JPG or PNG images only, plural, committed in the repo.

## How to fill this in

- One row per step, filled in as the step is actually done, not in advance.
- Status is one of: `done`, `blocked`, `not applicable` (with the reason in Evidence), or blank if not yet attempted.
- Evidence is something checkable: a URL, a commit SHA, a settings read-back, a count actually read. "Done" with no evidence is not a receipt.
- Steps 17, 18, and 20 require read-backs, not just a successful enable call:
  - Step 17/18: after enabling private vulnerability reporting, read it back and require `enabled: true`.
  - Step 20: code scanning default setup must read back `state: configured`, with a CodeQL analysis that has an empty error. The repository needs real scannable code (for example `planner.py`), not only inline HTML script.
- Step 27 is the verify gate: it fails if any earlier read-back is wrong, and it must pass before labels (step 28) and issues (step 29). Never report PASS without the read-backs.

## Receipt

- Repository: MuseAiBot/MuseAi-Instagram-Home-Feed-Follows
- Build date: YYYY-MM-DD
- Builder: (name or worker)
- Verified by: (name or worker)

| Step | Workflow 1 step | Status | Evidence |
|---|---|---|---|
| 1 | Add images to the readme, most important step, first thing done, without images in the readme you are doing nothing and all your effort means nothing |  |  |
| 2 | Create the repo |  |  |
| 3 | Build the readme.md, eye catching html, and images locally first |  |  |
| 4 | Add a description |  |  |
| 5 | Add tags |  |  |
| 6 | Add the readme.md with images |  |  |
| 7 | Add the eye catching html |  |  |
| 8 | Turn on github pages |  |  |
| 9 | Add LICENSE |  |  |
| 10 | Add CHANGELOG |  |  |
| 11 | Add CONTRIBUTING |  |  |
| 12 | Add CITATION.cff |  |  |
| 13 | Pull requests |  |  |
| 14 | Always create at least one pull request |  |  |
| 15 | Releases |  |  |
| 16 | Security policy |  |  |
| 17 | Security advisories |  |  |
| 18 | Private vulnerability reporting |  |  |
| 19 | Dependabot alerts |  |  |
| 20 | Code scanning alerts |  |  |
| 21 | Secret scanning alerts |  |  |
| 22 | Discussion, create a discussion |  |  |
| 23 | Sponsorship, check the Sponsorship box first, then add .github/FUNDING.yml, so sponsors appear on the sidebar |  |  |
| 24 | Rulesets, create new tag rules, if needed, Protected tags have been deprecated |  |  |
| 25 | Interaction limits |  |  |
| 26 | Packages, add a page if needed |  |  |
| 27 | Verify the repo is done |  |  |
| 28 | Add labels |  |  |
| 29 | Issues |  |  |

## Notes

- Anything blocked, skipped, or done differently from the step text goes here, with the reason and the date.
- Sponsorship (step 23): `.github/FUNDING.yml` currently lists `github: [MuseAiBot]`. Confirm with Git-FED that this is the handle sponsorship should point to before relying on the Sponsor button.
