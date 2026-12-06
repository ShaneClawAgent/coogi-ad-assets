# COOGI ad assets

Hosted creative for COOGI (coogi.com) marketing: Meta, Google and TikTok ads, email banners, site and Tapcart images, and video. Files here are served by URL to ad platforms and email tools, so a path that is live in a campaign must not move or change name.

## Rules

- Never rename, move or delete a file that may be live in a campaign or email. Add a new file instead.
- COOGI knit patterns come from real sweater photos only. Never invent or generate a pattern. Show real products on real people.
- Put new work in the folder for its channel, in a subfolder named for the campaign. Follow the naming already used in that folder.
- Name files so the size or ratio is clear, for example `REG_2_GiftGuide_4x5.jpg`.
- Do not commit source files over 100 MB. GitHub rejects them.
- Show the plan and wait for a yes before any commit that touches more than one campaign folder.

## How work is run here

The main session is the orchestrator. It plans, writes briefs and checks results. It does not do bulk work itself when a worker can.

Workers, in `.claude/agents/`:

- `scout` (Haiku, low): finds files and answers questions about the repo. Never edits.
- `builder` (Haiku, medium): small, exact changes to a clear brief. Renames of new files, resizes, exports, HTML tweaks, running a script.
- `engineer` (Sonnet, high): judgment work. Multi-file jobs, a new email or landing layout, a problem with no obvious cause.
- `reviewer` (Sonnet, high, read-only): checks a diff against its brief.

Quick, clearly defined work goes to scout or builder. Work that needs judgment goes to engineer. Every change of substance gets a reviewer pass.

Every brief has three parts:

1. Goal: one sentence.
2. Files to read: exact paths.
3. Done when: a check that can be run or seen. For example, `the file exists at email/x/hero.jpg and is 1200 px wide`, or `the HTML opens with no broken image links`.

Before accepting any output, the orchestrator runs the check itself. If it fails, the work goes back with the failure. If builder fails the same check twice, the job goes to engineer. A worker's report is never passed on unchecked.

## Sessions

- Start: read this file, `docs/progress.md`, `docs/decisions.md` and `docs/known-issues.md`.
- End: update `docs/progress.md` with one dated line, add any new decisions and gotchas, then run the `reflect` skill. Nothing from reflect is applied until Shane approves it.

## Folder map

- `evergreen/`: always-on ad images, by ratio (`4x5`, `9x16`)
- `bfcm-2026/`: Black Friday and Cyber Monday 2026 ads and references
- `google-ads/`: Google Ads images, logos and video
- `tiktok/`: TikTok creative
- `social/`: organic social posts and carousels
- `email/`: email banners and HTML, one folder per send
- `site/`: coogi.com images
- `tapcart/`: mobile app images
- `video/`: video files
- `brand/`: brand library
- `jersey-drop/`: jersey drop campaign
- `etonic/`: Etonic email banners
- `archive/`: retired files
- `docs/`: project state for Claude
