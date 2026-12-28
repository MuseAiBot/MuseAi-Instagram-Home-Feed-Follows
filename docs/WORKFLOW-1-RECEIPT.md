# Workflow 1 receipt: MuseAi-Instagram-Home-Feed-Follows

Built 2026-12-28 on MuseAiBot GitHub, Workflow 1, 29 steps, images first, issues last.
No badges, no capsule-render banners. README images are real committed PNGs.

| Step | Name | Status | Evidence |
|---|---|---|---|
| 1 | Add images to the readme | pass | hero.png + pacing.png committed before README (1280x640 PNGs, verified locally) |
| 2 | Create the repo | pass | GET repo full_name=MuseAiBot/MuseAi-Instagram-Home-Feed-Follows private=False url=https://github.com/MuseAiBot/MuseAi-Instagram-Home-Feed-Follows |
| 3 | Build readme/html/images locally first | pass | README, index.html, images built locally first in hidden_files/repo, privacy scan clean, 21 planner tests pass |
| 4 | Add a description | pass | PATCH 200; read-back description/homepage match=True/True |
| 5 | Add tags | pass | PUT topics 200; read-back ['follow-plan', 'git-fed', 'instagram', 'museai', 'pacing', 'planner', 'python', 'receipts'] |
| 6 | Add readme.md with images | pass | README PUT 201; GET /readme 200 |
| 7 | Add eye catching html | pass | index.html on main GET 200 size=9747 |
| 8 | Turn on github pages | pass | GET /pages status=built url=https://museaibot.github.io/MuseAi-Instagram-Home-Feed-Follows/ |
| 9 | Add LICENSE | pass | GET /license 200 spdx=MIT |
| 10 | Add CHANGELOG | pass | CHANGELOG.md GET 200 size=1256 |
| 11 | Add CONTRIBUTING | pass | CONTRIBUTING.md GET 200 size=1916 |
| 12 | Add CITATION.cff | pass | CITATION.cff GET 200 size=542 |
| 13 | Pull requests | pass | retry PATCH 200; squash=True delete_branch_on_merge=True |
| 14 | Always create at least one pull request | pass | PR #1 https://github.com/MuseAiBot/MuseAi-Instagram-Home-Feed-Follows/pull/1 merged=True merged_at=2026-12-28T11:34:50Z |
| 15 | Releases | pass | release https://github.com/MuseAiBot/MuseAi-Instagram-Home-Feed-Follows/releases/tag/v0.1.0 draft=False |
| 16 | Security policy | pass | SECURITY.md at root and .github/; GraphQL securityPolicyUrl=https://github.com/MuseAiBot/MuseAi-Instagram-Home-Feed-Follows/security/policy; community/profile API returns no security field, health 71 |
| 17 | Security advisories | pass | GET /security-advisories 200 count=0 |
| 18 | Private vulnerability reporting | pass | PUT 204; GET read-back 200 enabled=True |
| 19 | Dependabot alerts | pass | vulnerability-alerts GET 204 (204=on); automated-security-fixes enabled=True |
| 20 | Code scanning alerts | pass | fresh read-back: state=configured languages=['python'] analysis id=2499772549 category=/language:python error='' results=0 |
| 21 | Secret scanning alerts | pass | secret_scanning=enabled push_protection=enabled alerts GET 200 count=0 |
| 22 | Discussion, create a discussion | pass | has_discussions=True discussion=https://github.com/MuseAiBot/MuseAi-Instagram-Home-Feed-Follows/discussions/2 |
| 23 | Sponsorship box then .github/FUNDING.yml | manual | hasSponsorshipsEnabled=True (set via GraphQL), FUNDING.yml committed with github: [MuseAiBot], but fundingLinks still empty on read-back; sponsor onboarding/propagation needs Git-FED confirmation |
| 24 | Rulesets, tag rules if needed | pass | rulesets read-back ['Protect release tags'] |
| 25 | Interaction limits | pass | PUT 200; read-back limit=collaborators_only expires_at=2027-01-04T12:14:35Z |
| 26 | Packages page if needed | na | No package manifest or publishable artifact in repo tree; release v0.1.0 is the distribution artifact; no dummy package created |
| 27 | Verify the repo is done | pass | verify gate: advisories list=True PVR enabled=True code-scanning ok=True; failing steps=[]; manual=['23'] na=['26'] |
| 28 | Add labels | pending | labels/issues created after this receipt update; see issue #3 |
| 29 | Issues | pending | labels/issues created after this receipt update; see issue #3 |

Links:
- Repository: https://github.com/MuseAiBot/MuseAi-Instagram-Home-Feed-Follows
- Pages: https://museaibot.github.io/MuseAi-Instagram-Home-Feed-Follows/
- Pull request: https://github.com/MuseAiBot/MuseAi-Instagram-Home-Feed-Follows/pull/1
- Release: https://github.com/MuseAiBot/MuseAi-Instagram-Home-Feed-Follows/releases/tag/v0.1.0
- Discussion: https://github.com/MuseAiBot/MuseAi-Instagram-Home-Feed-Follows/discussions/2
