# silentVIP

Corporate travel run by people you can name, for companies of about 100 to 1,000 employees: options with the full price and policy status, approvals, entity billing and reporting, and no supplier commissions.

[Website](https://www.silentvip.com) · [silentVIP for Good](https://silentvip.org) · [Apps](https://www.silentvip.com/apps)

## What we build

| Product | What it is | Where |
|---|---|---|
| silentVIP | Managed corporate travel: the public website, client portal (policy, approvals, finance, reporting, traveler safety), app API, and the iPhone, iPad, Apple Watch, Android and Wear OS client apps | [www.silentvip.com](https://www.silentvip.com) · [App Store](https://apps.apple.com/us/app/silentvip-business-travel/id6829983151) · [Google Play](https://play.google.com/store/apps/details?id=com.silentvip.clientapp) · repo `silentvip-com` |
| silentVIP Advisor | The companion app for silentVIP's travel advisors: client accounts, request queue, quoting and itineraries, bookings, travel-day operations (iPhone, iPad, Mac, Apple Watch, Android) | [App Store](https://apps.apple.com/us/app/silentvip-advisor/id6829981181) · [Google Play](https://play.google.com/store/apps/details?id=com.silentvip.advisorapp) · repo `silentvip-advisor` |
| Hamptons by silentVIP | A luxury guide to the East End of Long Island for iPhone, iPad, Apple Watch, Android and Wear OS that works on its own, offline and with no account; if you want help, you can ask a silentVIP planner to help plan your trip. Not on Google Play yet | [App Store](https://apps.apple.com/us/app/hamptons-by-silentvip/id6829981793) · repo `hamptons` |
| silentVIP for Good | silentVIP's social impact program: nonprofit, volunteer and education travel. Website and the charity travel app (iPhone, iPad, Android). The app is paused: its features are to move into the silentVIP client app; its first release, 1.0, is still live on [Google Play](https://play.google.com/store/apps/details?id=com.silentvip.forgood) | [silentvip.org](https://silentvip.org) · repos `silentvip-org`, `silentvip-for-good` |
| silentVIP Discover | The next public experience: an editorial site with interactive product demonstrations. Planned; not built or live yet | repo `silentvip-discover` |
| Hotels MCP | Hotel rate and corporate code checker (Hyatt, Marriott, Hilton, IHG) as a remote MCP server | `https://mcp.silentvip.com` · repo `hotels` |

All product repositories are private; this one (`.github`, the organization's shared issue templates, pull request template and security policy) is public.

## How we work

- **Issues start from a template.** The default choices are Work item, Bug, Decision needed, Feature, Epic and Initiative. Each sets the organization's issue type: Work item and Decision needed are both type Task; the others share their type's name. Every one of them adds the `needs-triage` label. Blank issues are also allowed; they start with no type or label. A repository with its own issue templates uses those instead of these defaults.
- **One hierarchy.** Initiative (a portfolio outcome over a quarter or more) > Epic (a shippable body of work) > Feature, Task or Bug, linked as sub-issues. Real blockers are recorded as issue dependencies.
- **Project boards.** Each product has a project named `silentVIP · <Product>` with Status (Backlog, Ready, In progress, In review, Done; the Business Travel board also has Blocked), Priority (P0–P3), Size (XS–XL) and two-week iterations. The portfolio board rolls them up.
- **Pull requests close issues.** Every PR links its issue with `Closes #n` and follows the [pull request template](https://github.com/silentvip-com/.github/blob/main/.github/pull_request_template.md). Merging does not deploy by itself: each repository ships through its own release step (a release script, `npm run deploy` or a store upload), described in its README.
- **Labels are shared.** `needs-triage`, `needs-info`, `blocked`, `security`, `accessibility`, `performance`, `documentation`, `design`, `dependencies`, plus `platform:*` and repository-specific `area:*` labels.

## Contact

- General: [www.silentvip.com](https://www.silentvip.com) · support@silentvip.com
- Urgent help with a trip that's underway: [www.silentvip.com/travel-support](https://www.silentvip.com/travel-support)
- Security: see the [security policy](https://github.com/silentvip-com/.github/blob/main/.github/SECURITY.md); please do not open public issues for vulnerabilities.

Proprietary — © silentVIP LLC. All rights reserved.
