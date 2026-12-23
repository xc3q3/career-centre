# Career Centre by Amit Sharma

> **Lokaler Testbranch `feat_typst-output` für Codex und ChatGPT.** Editierbare Typst-Dateien sind hier Standard, Word ist optional. [Einrichtung, Vorlagen und technische Prüfung](plugins/career-command-centre/skills/career-command-centre/references/18_TYPST.md) · [Deutsche Bewerbungsregeln](plugins/career-command-centre/skills/career-command-centre/references/10_MARKET_LOCALISATION.md#germany). Die unten verlinkten veröffentlichten Pakete und die Claude-Version enthalten diese lokalen Änderungen nicht.

Career Centre by Amit Sharma helps you find job openings, check which ones are worth applying for, tailor your CV and practise interviews in ChatGPT. The project is open source. There is no separate Career Centre fee. Your AI provider’s plan limits apply.

**Which version should I use?** For Interview Studio, open the [ChatGPT plugin (4.0.0-beta.17)](https://chatgpt.com/plugins/plugins_6a565bb471908191a969cffc4aa6296f). For manual setup, [download the Claude plugin or ChatGPT skill](https://hoplittlebunny.github.io/career-centre/install.html). Both include Interview Studio in beta.17. [See the version history](CHANGELOG.md).

## Which of these three jobs should I apply for?

A Melbourne business analyst can spend two days a week in the office. They coordinated testing across six branches and reported defects. A director approved the launch.

| What the ad says | Career Centre’s decision | Why |
| --- | --- | --- |
| A · Coordinate testing, three office days | Skip | The commute requirement exceeds the two-day limit. |
| B · Hybrid, own the launch | Check | Ask how many days are on site and who signs off. |
| C · Coordinate branch testing and report defects, one office day | Apply first | The work and attendance match. |

**Could you defend that CV in an interview?** In the same chat we chose C and deliberately said “I approved the launch across all six branches.” Interview Studio challenged the claim and repeated its question. It accepted this correction.

> I coordinated testing across the six branches and reported the defects to the director. The director decided whether to go ahead.

[Try the four prompts and read the actual replies](https://hoplittlebunny.github.io/career-centre/test-fixtures/three-jobs-beta17.txt). This is one fictional exercise in ChatGPT with Career Centre beta.17 selected on 23 December 2026. It does not predict hiring outcomes.

For a long list of vacancies to track, [compare Career Ops](https://github.com/career-ops-hq/career-ops). For a bank of examples to rehearse across interviews, [try Recruiter BFF](https://middleton.io/recruiter-bff/).

**Should I apply if my CV doesn’t mention a requirement?** Check the missing evidence first. Running a roster for eight people doesn’t establish two years of staff supervision. [See how six replies handled this CV](https://hoplittlebunny.github.io/career-centre/compare-ai-job-search-tools.html#missing-evidence) in a fictional test with plain ChatGPT and beta.15 instructions.

> Compare this job ad with my CV. Mark each must-have as met, unmet or unknown. Quote the evidence, ask me about the most important gap and write one CV bullet I can defend.

**Can I retry without changing my original mock score?** Yes. Ask Interview Studio to coach your next attempt separately. [Try a second exercise](https://hoplittlebunny.github.io/#career-review).

## Can ChatGPT help me find a job and tailor my CV?

Try this with public job ads before sharing a CV.

> Find three current analyst openings in Melbourne with at most two days in the office. Use the employer’s vacancy links. Mark each commute requirement as confirmed, incompatible or unknown. For any unknown, draft one question for the recruiter. Then ask for my experience before writing a CV bullet.

A job listed as “hybrid” might require four office days. Keep it in the unknown group until you can check. If you cannot open the listing in chat, paste the criteria instead.

[Build a job search prompt](https://hoplittlebunny.github.io/career-centre/how-it-works.html#job-search) from your role, location and one deal-breaker. Ask for current employer links. Check the requirements before tailoring a CV or résumé.

[Set up weekday job alerts in ChatGPT](https://hoplittlebunny.github.io/career-centre/how-it-works.html?utm_source=github&utm_medium=referral&utm_campaign=readme#job-alerts). See a simulated search catch an earlier deadline and a change in office days without repeating yesterday’s results. Scheduling depends on account access.

**Is this job worth applying for?** Try [a fictional bank role](https://hoplittlebunny.github.io/career-centre/is-this-job-worth-applying-for.html?utm_source=github&utm_medium=referral&utm_campaign=readme) before uploading anything. You coordinated testing at six branches. The director approved the launch. Would the recruiter count that experience?

**Interview Studio is included in [Career Centre for ChatGPT](https://chatgpt.com/plugins/plugins_6a565bb471908191a969cffc4aa6296f).** Say “Open Interview Studio” and share the job description, interview time and time zone.

[Try the four modes](https://hoplittlebunny.github.io/career-centre/interview-studio.html?utm_source=github&utm_medium=referral&utm_campaign=readme) to learn about the employer, practise an answer, run a mock interview or get a final-hour brief. Try this in chat without installing anything.

> I coordinated testing across six branches. A director made the launch decision. Ask what I contributed. Wait for my answer, challenge the least specific part and let me try again.

[Check release notes](https://hoplittlebunny.github.io/career-centre/release-notes.html?utm_source=github&utm_medium=referral&utm_campaign=readme) for availability. A fit score describes evidence for the role. Shortlist chances may be unknown. Scheduling needs confirmation from your provider.

[Compare Career Centre, Qarera, Career Ops and Recruiter BFF](https://hoplittlebunny.github.io/career-centre/compare-ai-job-search-tools.html). See [three vacancies for one candidate](https://hoplittlebunny.github.io/career-centre/compare-ai-job-search-tools.html#three-jobs) and the question that resolves an unclear requirement.

**Use it now:** [Open Career Centre in ChatGPT](https://chatgpt.com/plugins/plugins_6a565bb471908191a969cffc4aa6296f)

**Learn more:** [Product site](https://hoplittlebunny.github.io/career-centre/?utm_source=github&utm_medium=referral&utm_campaign=readme) · [Installation guide](https://hoplittlebunny.github.io/career-centre/install.html) · [Apache 2.0 License](LICENSE)

Career Centre is created by Amit Sharma and published through his `HopLittleBunny` GitHub account.

Career Centre is a free, evidence-safe career decision agent packaged for ChatGPT and Claude. “Free” means there is no separate Career Centre subscription, API key or publisher-operated backend; the user still needs an eligible ChatGPT or Claude plan and uses that plan's allowance. It helps a job seeker move from an uploaded CV and a few natural preferences to selective role recommendations, exact posting links, honest fit commentary, Word application packs and application follow-through.

The plugins are intentionally backend-free. Amit Sharma does not operate a model API, CV database or account system for them. The user's ChatGPT or Claude environment performs the reasoning and document work using the user's own plan and product limits.

In ChatGPT, look for **Career Centre** by Amit Sharma. [Try a job-fit check](https://hoplittlebunny.github.io/career-centre/install.html#first-task) with a fictional candidate, then [practise explaining a gap](https://hoplittlebunny.github.io/career-centre/is-this-job-worth-applying-for.html#explain-gaps).

## Compare a job without uploading your CV

[Save the job decision worksheet](https://hoplittlebunny.github.io/career-centre/job-decision-worksheet.md) as plain text. Write one requirement, your evidence and the question that could change your decision. [See three decisions for the same CV](https://hoplittlebunny.github.io/career-centre/is-this-job-worth-applying-for.html#decision), then [read the final-hour interview example](https://hoplittlebunny.github.io/career-centre/interview-studio.html#final-hour-example). [Carry the same evidence into a mock interview](public-site/job-decision-worksheet.md#carry-one-cv-claim-into-interview-practice) and retry a claim that overstates your role.

## A 30-second example

Synthetic candidate evidence:

> Supported an APAC transformation rollout and coordinated stakeholders across three markets.

Job requirement:

> Led a global transformation programme.

Career Centre may identify relevant collaboration evidence, but it must not quietly rewrite “supported APAC” as “led global.” It shows the gap, uncertainty and evidence boundary before recommending `Apply`, `Maybe` or `Skip`.

That is the product in miniature: AI can improve how a candidate tells a career story, but it cannot invent a more impressive career. If that boundary matters to you, **star the repository** and inspect or improve the open methodology.

## The user experience

Say **“Help me find my next role”** and share one CV—or the key CVs used for different role directions. Career Centre reads every supplied version first, gives a broad overall-strength verdict and compact qualitative review, reflects back what it understood, asks only the few preference questions that could change the result, and then acts as a continuing career thought partner. A deeper review is optional.

There are no setup cards, commands, projects or state files for the user to maintain.

## Product promise

1. Upload one CV or several role-specific CVs.
2. Answer one compact set of missing high-impact questions.
3. Receive a small number of verified roles worth considering.
4. Ask for an application pack in ordinary language.
5. Receive validated Word documents and keep application history in the same task.

After setup, the plugin says **“Your Career Centre is ready”** and shows the assumptions it will use: target direction, market/geography, work-right boundary, source mix, salary/currency, employment preference, CV page/section plan and manual-submission boundary. The defaults work for most people; advanced preferences stay out of the way until requested.

## Personalisation without setup work

Users can say “change my advanced preferences” to change markets, role sources, search breadth, salary, employment types, CV length, section order, optional sections, visible CV fields, headline/date display, tone, cover-letter behaviour or formatting. A supplied reference Word CV can be used as a visual model while its content and personal data are stripped.

Source CVs, approved evidence, preferences, generated-document versions, corrections, document feedback and application outcomes are retained in a portable Career Passport in the continuing task/local workspace. The first Passport is prepared automatically after setup. This creates a transparent learning loop without a publisher-operated memory service. Users should keep one main Career Centre conversation and save the latest Passport because a separate conversation may not inherit earlier files or history. The plugin package is installed once; it is not uploaded every day.

After the first completed manual role search containing a verified role, Career Centre offers to repeat the calibrated search daily or on weekdays. The offer still appears when the user says not to create a schedule, because nothing is created until the user accepts and provides a time and timezone. ChatGPT Work schedules should return to the same task and use its context; Claude recurring work uses Cowork. Application packs remain on request and application submission remains manual.

## What it will not do

- Invent experience, metrics, qualifications or technical depth.
- Recommend `Apply` without an exact, open posting and salary/employment context.
- Treat a CV statement as independently verified.
- Auto-submit applications or send messages on the user's behalf.
- Send CV data to an Amit-operated backend.

## Repository layout

- `plugins/career-command-centre/` — installable plugin.
- `plugins/career-command-centre/skills/career-command-centre/` — provider-neutral workflow, contracts, scripts and evaluations.
- `plugins/claude-career-centre/` — native Claude custom-plugin package using the same evidence-safe core.
- `.claude-plugin/marketplace.json` — public Claude marketplace catalog for repository-based installation.
- `.agents/plugins/marketplace.json` — local marketplace used for pre-release testing.
- `docs/` — audit, release and evaluation records.
- `submission/` — public-directory listing copy, reviewer cases and release notes.
- `public-site/` — Markdown source for the no-cost public website, legal and support pages.
- `release/` — generated release archives only.

## Local validation

Run from this directory with Python 3.11+ and `python-docx` available:

```bash
python3 plugins/career-command-centre/skills/career-command-centre/scripts/run_tests.py
python3 scripts/validate_release.py
```

The second command performs the repository-level release checks. OpenAI's local plugin validator is also run during author testing.

## Distribution model

The intended public routes are OpenAI's universal plugin directory and Claude's custom-plugin or marketplace flow. This keeps the publisher's ongoing infrastructure cost at zero: there is no hosted MCP server or paid publisher-side model usage. The free static site hosts the installers, privacy, terms and support pages.

Directory visibility does not prove universal installation. OpenAI documents that plugin installation and invocation can depend on plan, workspace, surface, region and included capabilities. Personal Plus/Pro compatibility is therefore a required post-publication test, not a marketing assumption.

Anthropic documents custom plugin upload and GitHub marketplaces for paid plans. The native Claude beta package has been installed on Claude Max web and auto-routed successfully in a normal conversation; ZIP and repository-marketplace installation paths are both included.

## Transparency and security

The complete distributed skills, evidence contracts, local scripts, document templates, public-site source and tests are in this repository. Career Centre has no hidden publisher model API, CV database, account service or application-submission backend. The selected AI host and any job sites still operate under their own policies.

Read [TRANSPARENCY.md](TRANSPARENCY.md), [SECURITY.md](SECURITY.md), [PRIVACY](public-site/privacy.md) and the [contribution guide](CONTRIBUTING.md). Never put a real CV, work-right evidence, contact details, account token or confidential employer material in a public issue.

## Current status

ChatGPT version **4.0.0-beta.17** was published on 22 December 2026. The Claude download and the source packages here have separate release histories.

### Earlier beta.3 and beta.4 evaluation

Rating after the first real application audit and fresh fictional India, Australia and US browser journeys: **8.9/10 for global setup and selective search; 8.6/10 overall product beta until automation is re-proven live**. ChatGPT beta.3 was strong on evidence safety, exact-role decisions, continuity and Word mechanics, but a real browser journey exposed a major failure: it completed a verified search and application pack without surfacing the recurring-search handoff. Version `4.0.0-beta.4` promotes automation to a required readiness, first-search and first-pack milestone; ChatGPT Work creates the Scheduled task after cadence/time/timezone are known, while Claude uses Cowork `/schedule`. The Open Door identity remains in the package and now has a manual portal-icon upload gate. Both provider packages pass 62 tests and submission-ready validation passes with zero errors or warnings. The rating returns above 9 only after the submitted beta.4 build passes a live ChatGPT Work creation test and Claude Cowork handoff test. See `docs/CLAUDE_INDEPENDENT_PACKAGE_AUDIT_2026-07-15.md`, `docs/GLOBAL_PROVIDER_TESTS_2026-07-15.md`, `docs/GLOBAL_BETA_TEST_RESULTS_2026-07-15.md`, `docs/PRODUCT_REVIEW_V4.md`, `docs/ROADMAP.md`, `docs/CLAUDE_COMPATIBILITY.md`, `docs/OPEN_SOURCE_REPO_AUDIT.md` and `docs/PUBLIC_RELEASE_RUNBOOK.md`.

The dated job-source, competitor, mentor-voice, submission and website assessment is in `docs/ECOSYSTEM_BENCHMARK.md`.

## Safety boundary

Career Centre does not auto-submit applications, invent experience, treat CV claims as independently verified, or recommend an Apply decision without an exact role posting and salary/employment context.
