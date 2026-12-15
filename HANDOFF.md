# HANDOFF

## Goal

Help the learner build and retain AI engineering fundamentals on an iPhone, and be
interview-ready for AI engineer and forward deployed engineer (FDE) roles.
**Key principle:** the learner only picks a topic. The agent writes complete,
self-contained lessons; the learner never has to open source URLs. NotebookLM
("Gemini Notebook") delivers them: video, audio, quizzes, flashcards, mind maps
and interview chat. AGENTS.md has the syllabus (groups 1–14), the lesson format
and the delivery method.

## Done

- 2026-12-05: deep research (research_notes/, reports/).
- Drive connected (owner account in `.local/accounts.md`, git-ignored). Folder "AI Fundamentals"
  (id 1s6Q89BcyCAZ6iPKgLmYbpaXzBmnR-q0d) is shared view-only with the learner's
  NotebookLM Pro account (see `.local/accounts.md`; she uses it under "Shared with
  me"). Doc ids are in `lessons/DRIVE.md`; build Docs with `scripts/lesson_to_doc.py`.
- 2026-12-06: full course in `lessons/` (about 59k words): 00 course guide (tutor
  rules, 10-minute session, running project, review calendar), 01–14 lessons,
  15 interview drill bank. Two Codex reviews applied (details in decisions.log).
- 2026-12-13: video plan. Lessons stay whole. `video_prompts/NN-*.md` holds 2–4
  standalone video prompts plus chat prompts per lesson, mirrored to the Drive
  subfolder "Video prompts" (id 1bGhp7ny4iKJxYq5JEYDpxP1mbH6Gd-vt). Not
  notebook sources. No fixed durations: each prompt lists its ideas, a hook,
  "if time is short" priorities and on-screen answers. Only 02 exists (pilot).
- 2026-12-13: lesson 02 expanded and ChatGPT reviews applied (details in
  decisions.log). Lesson 02 is considered DONE: stop expanding it.
- 2026-12-13: chat prompts are now generic, with no placeholders (the learner
  ticks the lesson as the source): `video_prompts/00-chat-prompts-all-lessons.md`,
  in Drive "Video prompts". Per-lesson files hold video prompts plus only
  lesson-specific extra drills.
- 2026-12-13: NotebookLM chat teaches poorly, so teaching moves to a Claude or
  ChatGPT project (NotebookLM keeps videos, quizzes and infographics).
  `project_instructions/tutor-instructions.md` (paste into either) and
  `setup-guide.md`, mirrored to the Drive subfolder "Project instructions" (id
  1pFHbCfa104SPD0ECfLJGiqve6MAIHbpJ). Claude: only the current lesson Doc, from
  Drive. ChatGPT: all 16 lessons uploaded. Revised after Codex: adaptive pace, direct
  side answers, gate = teach-back + 3 interview Qs, exact misunderstandings.

## Next

1. The learner sets up the tutor project and studies 02 with it; tune the
   instructions from what they report.
2. If the 02 pilot works: write prompts for 01 and 03–14 in the same style, and
   do a "curious learner" gap pass on each lesson (as done for 02). Batch the
   uploads so the learner swaps sources rarely.
3. The learner's iPhone test: a 10-minute session, a deliberate miss, a retry
   the next day, and once without video.
4. Monthly: re-check fast-moving facts (MCP spec, provider APIs and sampling
   defaults, EU AI Act dates, NotebookLM limits) and refresh lessons.
5. Optional: edit Docs in place via the Drive API (no more source swaps); add
   laptop exercises.

## Open questions

- Which retention app on iPhone (Anki iOS is paid)? The current plan uses
  NotebookLM flashcards ("missed only"), mistake notes and the calendar in
  lesson 00.
