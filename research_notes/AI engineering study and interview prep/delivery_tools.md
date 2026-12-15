# Delivery tools for a free, phone-first, self-refreshing AI-engineering curriculum

Research date: 2026-12-05. Google product facts change often; every NotebookLM claim below should be re-checked against the live help center before it drives a build decision.

## NotebookLM (now "Gemini Notebook"): free-tier limits, paid tiers, mobile app

### Takeaway
NotebookLM was renamed Gemini Notebook in July 2026. The free tier still allows 100 notebooks and 50 sources per notebook. Since September 2, 2026, though, generation is limited by a compute-weighted allowance that refreshes every 5 hours, not by fixed daily counts. The Android and iOS apps now cover the main study features (Audio and Video Overviews, flashcards, quizzes). Paid plans mainly raise allowances (about 2x on AI Plus, 4x on AI Pro) and the source count.

### Cited Findings
- Google announced on July 16, 2026 that NotebookLM is now "Gemini Notebook". It is the same standalone product, now integrated with the Gemini app (cross-app syncing of notebooks), with AI Mode in Search coming later. Notebooks also get code execution on a "secure cloud computer". — [Google blog: NotebookLM is now Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/); [Workspace Updates, Jul 2026](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html)
- Official plan table ("Subject to Change"): notebooks are Free 100, AI Plus 200, AI Pro 500, Ultra 500. Sources per notebook (excluding notes) are Free 50, Plus 100, Pro 300, Ultra 500/600. Note sources per notebook are 500 (600 on Ultra). Daily quotas reset after 24 h and monthly quotas after 30 days. Artifacts generated automatically when sources are added "do not contribute to limits." The page names no product called "NotebookLM Plus". Consumer paid tiers are now the Google AI Plus, Pro, and Ultra plans. — [Gemini Notebook help: Upgrade / plans](https://support.google.com/notebooklm/answer/16213268?hl=en)
- Per-source size limit: 500,000 words, or 200 MB for uploaded files. — [Gemini Notebook FAQ](https://support.google.com/notebooklm/answer/16269187?hl=en); [Add sources help](https://support.google.com/notebooklm/answer/16215270?hl=en)
- Older fixed free caps (pre-September 2026): 50 chats/day, 3 Audio Overviews/day, 3 Video Overviews/day, and 10/day each for reports, flashcards, and quizzes. These come from the search-result summary of Google's help page. The live page no longer shows these numbers. — [Upgrade NotebookLM (search snapshot)](https://support.google.com/notebooklm/answer/16213268); [Google education one-pager](https://services.google.com/fh/files/misc/gemininotebook_gfe_one_pager.pdf)
- In April 2026, AI Pro was reported at 20 Audio Overviews/day, 20 Video Overviews/day, and 2 Cinematic videos/day. — [9to5Google, Apr 2026](https://9to5google.com/2026/04/11/google-ai-pro-ultra-features/)
- New limits announced Aug 28, 2026 and rolled out to consumer web and mobile from Sep 2, 2026: limits reset "every five hours rather than daily". Usage is weighted by prompt complexity, chat length, number of sources, and the features used. When the allowance runs out, Video Overviews and Slide Decks can be deferred and generated later. — [Google blog: new flexible usage limits](https://blog.google/innovation-and-ai/products/gemini-notebook/new-flexible-usage-limits/)
- Secondary reporting says the 5-hour refresh runs up to a weekly cap, with AI Plus at 2x and AI Pro at 4x standard limits. Google's blog post does not state the weekly cap. — [GCN](https://gcn.com/gemini-notebook-switches-compute-based-limits/21309/); the 4x Pro figure is confirmed by [Google study tools blog, Sep 2026](https://blog.google/innovation-and-ai/products/gemini-notebook/new-study-tools-september-2026/)
- Student offers, redeemable until Dec 31, 2026: U.S. college students get 1 year of AI Pro free (4x Notebook limits; normally $19.99/mo). Eligible students in 140+ other markets get 1 year of AI Plus free (2x). — [Google blog, Sep 15, 2026](https://blog.google/innovation-and-ai/products/gemini-notebook/new-study-tools-september-2026/)
- Mobile apps: iOS 17+ and Android 10+. Flashcards and quizzes reached the apps in Nov 2025, and Video Overviews in early 2026. Audio Overviews can be downloaded for offline listening inside the app, but not saved as a file. You can share a website, PDF, or YouTube video from the phone's share sheet into a notebook. — [Google: NotebookLM app launch](https://blog.google/innovation-and-ai/products/notebooklm-app/); [9to5Google, Nov 2025](https://9to5google.com/2025/11/06/notebooklm-app-flashcards-quizzes/); [Android Authority: Video Overviews on mobile](https://www.androidauthority.com/notebooklm-video-overview-android-ios-3636701/); [App Store listing](https://apps.apple.com/us/app/gemini-notebook/id6737527615)
- Sep 2026 features: real-time voice conversation with notebooks (Ultra first, then Pro and others), an audio recorder in the mobile app, interactive "learning overviews" (summary + infographics + quizzes + flashcards, for all users), new quiz formats (short answer, multiple select, fill-in-the-blank), the ability to ask chat about your quiz and flashcard performance and to add or edit questions, and short ~60-second Video Overviews in 80+ languages. — [Google blog, Sep 15, 2026](https://blog.google/innovation-and-ai/products/gemini-notebook/new-study-tools-september-2026/)
- The FAQ describes the mobile app as including "many core features", not full parity. — [Gemini Notebook FAQ](https://support.google.com/notebooklm/answer/16269187?hl=en)

### Inferences
- A free account can likely run a few Audio or Video Overviews plus quizzes per 5-hour window for one lesson notebook. Heavy video generation across many lessons will hit the allowance. Video should therefore be a "nice to have" layer, as AGENTS.md already says.
- Because Overviews that are auto-generated when sources are added don't count against limits, adding one lesson source to a notebook may yield some free artifacts.
- "NotebookLM Plus" as a separate SKU appears to be gone for consumers. Upgrading now means buying a Google AI plan.

### Gaps
- The exact free-tier allowance under the compute-based system (how many Audio, Video, or quiz generations fit in one 5-hour window or one week) is not published in anything I could read. The linked usage-limits support page (support.google.com/gemininotebook?p=usagelimits) was not fetched.
- I found no current official statement on mind maps, infographics, or slide-deck limits for free users.
- I found no feature-by-feature parity table between the mobile app and the web, for example whether Deep Research, mind maps, or editing sources work on mobile.

## NotebookLM source refresh, ingestible formats, curation, and quiz/flashcard tracking

### Takeaway
Google Drive sources (Docs, Sheets, Slides) now auto-sync every few minutes, since a rollout from May 26, 2026. Web URLs are scraped as text, and I found no evidence they re-fetch, so treat them as snapshots. Markdown and TXT uploads are supported. GitHub repos are not a listed source type. Flashcards save "Got it / Missed it" progress and let you drill only missed cards, and they export as CSV. There is no spaced-repetition scheduling.

### Cited Findings
- Automatic Drive syncing: changes to a Drive file are reflected in the notebook without manual re-sync. Deleted files are removed. Explicitly covers Google Docs, Sheets, and Slides. Available to all Workspace and personal accounts, with a rollout from May 26, 2026 that may take 15+ days. There is no user or admin setting. — [Workspace Updates, May 2026](https://workspaceupdates.googleblog.com/2026/05/keep-your-sources-up-to-date-with-automatic-Drive-syncing-in-NotebookLM.html)
- Help center: Drive sources "auto-update and sync every few minutes", and changes appear when you open the notebook. A manual sync is also available. It requires view access or higher. If you lose access or the file is deleted, the source becomes inaccessible but still counts toward the source limit. Footnotes and comments are not imported. — [Add sources help](https://support.google.com/notebooklm/answer/16215270?hl=en)
- Before this, a manual "Click to Sync with Drive" button refreshed Docs and Slides. One university KB said it required write access. — [New School KB](https://services.newschool.edu/TDClient/32/Portal/KB/PrintArticle?ID=1371)
- Supported source types: audio files, pasted text, Google Docs/Slides/Sheets, images, Word, TXT, **Markdown**, PDF, CSV, PowerPoint, notes, Play Books, web URLs, ePub, YouTube URLs, Gemini chats. GitHub is not listed. — [Add sources help](https://support.google.com/notebooklm/answer/16215270?hl=en)
- Web URLs: "Only the text content of the given HTML webpage is scraped." Images, embedded video, nested pages, and paywalled pages are not imported. The help page does not say URLs re-fetch. — [Add sources help](https://support.google.com/notebooklm/answer/16215270?hl=en). A third-party guide says web sources do not auto-update and must be re-imported. — [NLM Tools (third party)](https://www.nlmtools.com/es/blog/notebooklm-source-freshness-sync)
- Curation tools: "Fast Research" searches Web or Drive from the Sources panel and imports the results you pick. "Deep Research" (Web + Deep Research toggle, 18+) takes a couple of minutes, imports all or selected results, and may import only partially when usage limits are hit. — [Add sources help](https://support.google.com/notebooklm/answer/16215270?hl=en)
- Flashcards and quizzes: generated from the Studio panel with options for difficulty (easy/medium/hard), a focus prompt, and count. For flashcards you mark "Got it!" or "Missed it!", and the app "will remember your progress". At session end you can practice the same cards, all cards, or only missed cards. Flashcards download as CSV. The page does not say whether quiz progress persists. Spaced repetition is not mentioned. — [Generate Flashcards or Quizzes help](https://support.google.com/gemininotebook/answer/16958963?hl=en)
- Quizzes have an "Explain" option that gives a cited explanation for an answer. After a quiz you can generate a study guide or flashcards from the missed questions. — [Google blog: 6 ways to use NotebookLM](https://blog.google/technology/google-labs/notebooklm-student-features/); [TechRadar](https://www.techradar.com/ai-platforms-assistants/gemini/i-started-using-notebooklms-new-quiz-tools-and-theyre-actually-great-for-learning)

### Inferences
- The simplest auto-refresh path from a GitHub repo is to mirror each lesson to a Google Doc, for example with a GitHub Action calling the Drive/Docs API. NotebookLM then picks up edits within minutes. Uploaded .md files and URLs (including raw GitHub URLs) are snapshots and would need manual re-adding.
- A refreshed source does not regenerate existing Audio or Video Overviews, quizzes, or flashcards. You would regenerate them, which uses allowance. No source confirmed automatic regeneration.
- NotebookLM covers "drill what I missed now" but not "resurface it in 3 days". Cross-day retention still needs a real SRS app. The CSV flashcard export is a possible bridge into Anki.

### Gaps
- No official statement on whether PDFs or .md files stored in Drive auto-sync. The announcement only names Docs, Sheets, and Slides.
- No confirmation of whether quiz results, as opposed to flashcard progress, persist across sessions.
- The CSV export columns, and whether they import cleanly into Anki, were not verified.

## Free spaced-repetition options on a phone, and generating cards from Markdown

### Takeaway
The strongest free option is Anki: desktop, AnkiWeb sync, and AnkiDroid are all free, while iOS AnkiMobile is paid. Cards can be generated from Markdown in a repo, but most Markdown-to-Anki tools use AnkiConnect, which needs desktop Anki running. For iPhone users, RemNote's free tier includes spaced repetition and sync, and Mochi is free but sync is paid.

### Cited Findings
- Anki desktop is free, AnkiWeb sync is free, AnkiDroid is free (volunteer-built, donation-supported), and AnkiMobile for iOS is paid. — [apps.ankiweb.net](https://apps.ankiweb.net/)
- Repos: ankitects/anki has 33,274 stars and was last pushed 2026-12-05. ankidroid/Anki-Android (GPL-3.0) has 12,390 stars and was last pushed 2026-12-05. open-spaced-repetition/fsrs4anki (the FSRS scheduler; MIT) has 4,157 stars and was last pushed 2026-08-14. — GitHub API, queried 2026-12-05 ([anki](https://github.com/ankitects/anki), [Anki-Android](https://github.com/ankidroid/Anki-Android), [fsrs4anki](https://github.com/open-spaced-repetition/fsrs4anki))
- Markdown-to-Anki tools: Obsidian_to_Anki (GPL-3.0; 2,051 stars; last push 2024-06-16, so it looks stale) requires AnkiConnect. Anki.md / `ankimd` is a CLI that syncs Markdown to Anki Desktop via AnkiConnect (8 stars, last push 2024-09). Several Obsidian plugins (Anki Exporter, Anki Markdown Sync, Anki Flashcard Sync) also require Anki Desktop + AnkiConnect, which is desktop-only. — [Obsidian_to_Anki](https://github.com/ObsidianToAnki/Obsidian_to_Anki); [Anki.md](https://github.com/timgreen/Anki.md); [Anki Markdown Sync plugin](https://community.obsidian.md/plugins/anki-markdown-sync); [Anki Exporter plugin](https://community.obsidian.md/plugins/anki-exporter); star and commit data from the GitHub API, 2026-12-05
- Obsidian Spaced Repetition plugin (st3v3nmw): MIT, 2,632 stars, last pushed 2026-12-05 (actively maintained). — [GitHub](https://github.com/st3v3nmw/obsidian-spaced-repetition)
- RemNote: free tier includes unlimited notes, flashcards, spaced repetition, and sync. AI features are credit-limited (reported as 100 or 250 credits per month; sources conflict). It supports the FSRS scheduler. Pro is around $8–10/mo. — [RemNote spaced repetition](https://www.remnote.com/feature/spaced-repetition); [RemNote FSRS](https://www.remnote.com/feature/fsrs); [RemNote pricing help (2023)](https://help.remnote.com/en/articles/6891970-new-pricing-plans-2023); [toolguide.io](https://toolguide.io/en/tool/remnote/)
- Mochi: "free forever", no sign-up, with offline use and import/export. Sync across devices is not included on Free. Pro is $5/mo. Cards are written in Markdown. — [Mochi pricing](https://mochi.cards/pricing/); [Mochi Markdown docs](https://mochi.cards/docs/markdown/basic-formatting)

### Inferences
- An AnkiConnect-free pipeline fits a GitHub-hosted repo better. A CI job (for example Python `genanki`) could build an `.apkg` deck or a CSV/TSV from the Markdown card blocks, and the learner imports it into AnkiDroid. Re-importing with stable note IDs updates changed cards without losing review history. This is standard Anki behavior, but I did not verify it in this session. It is a design inference.
- For an iPhone learner who won't pay $24.99-class prices for AnkiMobile, AnkiWeb in a mobile browser (free) or RemNote free are the fallbacks.
- Obsidian + the SR plugin works on mobile (Obsidian mobile is free), but repo sync to the phone needs Git or a sync service. Obsidian Sync is paid, so this has more friction than Anki.

### Gaps
- I did not check the current AnkiMobile price or the AnkiDroid `.apkg`/CSV import details in primary docs during this session.
- I did not verify `genanki` (repo, maintenance) or mdanki.

## Open-source projects that turn sources into lessons, quizzes, and spaced repetition, or monitor sources for changes

### Takeaway
No mature open-source project does the whole chain (curated sources -> simplified lessons -> quizzes with SRS -> refresh on source change). The NotebookLM clones (Open Notebook, SurfSense, Podcastfy) handle ingestion, chat, and podcasts, but not spaced repetition. The few "StudyForge" projects that claim quizzes + SRS are tiny (6 stars). changedetection.io is mature and suits the "source changed" trigger.

### Cited Findings
- Open Notebook (lfnovo/open-notebook): MIT, 42,505 stars, last pushed 2026-12-04. It is a self-hosted NotebookLM alternative (sources, chat, podcasts) that needs your own model API keys or local models. — [GitHub](https://github.com/lfnovo/open-notebook); [Android Authority hands-on](https://www.androidauthority.com/notebooklm-alternative-open-notebook-hands-on-3677932/)
- SurfSense (MODSetter/SurfSense): Apache-2.0, 17,371 stars, last pushed 2026-12-05. It positions itself as a NotebookLM-style research workspace plus "live-data primitives for agents". — [GitHub](https://github.com/MODSetter/SurfSense); [openalternative.co comparison](https://openalternative.co/compare/open-notebook/vs/surfsense)
- Podcastfy (souzatharsis/podcastfy): Apache-2.0, 6,883 stars, last pushed 2026-05-04. It generates audio "podcasts" from content and its activity is slowing. — [GitHub](https://github.com/souzatharsis/podcastfy)
- StudyForge variants: Akhilvallala1/studyforge ("turn any material into a personalized course with quizzes, spaced repetition, and an AI tutor") has 6 stars, last push 2026-09-07. zeta-loop/studyforge (a Claude Code skill that turns material into an interactive HTML course) has 6 stars, last push 2026-03-13. — [Akhilvallala1/studyforge](https://github.com/Akhilvallala1/studyforge); [zeta-loop/studyforge](https://github.com/zeta-loop/studyforge) (GitHub search, 2026-12-05)
- changedetection.io (dgtlmoon): Apache-2.0, 36,240 stars, last pushed 2026-12-04. Self-hostable web page change monitoring. — [GitHub](https://github.com/dgtlmoon/changedetection.io)
- Third-party Chrome extension "NotebookLM Source Auto Updater" exists. It is unvetted. — [Chrome Web Store](https://chromewebstore.google.com/detail/notebooklm-source-auto-up/jfpmblpfopachggbfebnfkebleegbhfp)

### Inferences
- Self-hosted clones break the "free on a phone" constraint: they need hosting and model API costs, and they offer no SRS. They are not a better delivery layer than NotebookLM's free tier for this learner.
- For change monitoring, a scheduled GitHub Action that fetches each lesson's source URLs, hashes the normalized text (or checks release or version tags), and opens an issue or PR when something changes is free on public repos and needs no server. changedetection.io is the alternative if a self-hosted UI is wanted. A Free GitHub Actions minute allowance for private repos exists, but I did not verify the current quota.
- The small StudyForge repos could be worth reading for ideas, but they are too immature to adopt.

### Gaps
- I did not check whether Open Notebook or SurfSense have added quiz or flashcard generation in late 2026. Their READMEs were not fetched.
- The current GitHub Actions free-minute quota for private repos was not verified.

## Simplest free architecture: GitHub Markdown lessons -> NotebookLM (audio, video, quizzes) + SRS app (retention)

### Takeaway
A workable zero-cost design has three parts. The GitHub repo is the source of truth (Markdown lessons + card blocks + source and version metadata). A CI step mirrors each lesson to a Google Doc, which NotebookLM auto-syncs. A deck file built in CI goes to AnkiDroid (or RemNote) for cross-day spaced repetition. NotebookLM supplies explanation, audio, video, and same-session quizzes. It cannot be the retention layer, and regenerating artifacts after a refresh is manual and draws on the free allowance.

### Cited Findings
- Google Docs sources auto-sync into NotebookLM every few minutes. — [Add sources help](https://support.google.com/notebooklm/answer/16215270?hl=en); [Workspace Updates, May 2026](https://workspaceupdates.googleblog.com/2026/05/keep-your-sources-up-to-date-with-automatic-Drive-syncing-in-NotebookLM.html)
- Markdown files are an accepted upload type, but uploads are not described as syncing. — [Add sources help](https://support.google.com/notebooklm/answer/16215270?hl=en)
- Free tier: 100 notebooks × 50 sources is enough for 13 curriculum groups as separate notebooks. — [Plans help](https://support.google.com/notebooklm/answer/16213268?hl=en)
- NotebookLM flashcards track missed cards within a deck but have no SRS scheduling. They export as CSV. — [Flashcards help](https://support.google.com/gemininotebook/answer/16958963?hl=en)
- AnkiDroid and AnkiWeb sync are free. — [apps.ankiweb.net](https://apps.ankiweb.net/)

### Inferences
Proposed pipeline. This is a design inference, not a sourced fact.
1. **Repo**: `lessons/<group>/<lesson>.md`, each with front matter (`sources: [{url, version, reviewed: 2026-12-05}]`) and a fenced `cards` block (Q/A + "why"). An AI coding agent maintains the lessons.
2. **Freshness**: a weekly GitHub Action checks each source URL (hash or version), opens an issue listing the affected lessons, cards, and videos, and the agent proposes a PR. A human approves the merge.
3. **NotebookLM delivery**: on merge, an Action uses the Drive API (OAuth refresh token or service account stored in GitHub Secrets, never in files) to write each lesson into a matching Google Doc. Use one notebook per curriculum group, with the Docs as sources. NotebookLM auto-syncs the text. The learner regenerates the Audio or Video Overview and the quiz for changed lessons, within the 5-hour allowance.
4. **Retention**: on merge, the same Action builds an Anki deck (`.apkg` via genanki, with stable GUIDs per card ID) or a CSV, and publishes it as a release asset. The learner imports it into AnkiDroid, where FSRS schedules mixed review across groups. iPhone learners use AnkiWeb in a browser or RemNote free.
5. **Fallback**: if Drive API setup is too much, upload or paste Markdown manually per changed lesson. It is less automatic but costs nothing.
- Trade-offs versus the AGENTS.md "build a PWA" plan: this avoids building anything for video and audio. But quiz content in NotebookLM is AI-generated each time rather than a versioned, reviewed answer key. Explanations are therefore not pinned to sources the way a custom app's would be, and missed-item history is split between NotebookLM and Anki. A small custom PWA remains the only way to get versioned quizzes + SRS + source tracking in one place.

### Gaps
- Not validated end-to-end: the Drive API write -> NotebookLM sync latency, whether the CSV flashcard export imports into Anki, and how many Overviews a free account can actually generate per week under the compute-based limits. These should be tested on the learner's own account.
