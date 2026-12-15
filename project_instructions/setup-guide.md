# Setup: chat tutor in Claude or ChatGPT

NotebookLM stays for videos, quizzes, flashcards and infographics. The chat
tutor (Claude or ChatGPT project) does the teaching. Both use the same lessons
and the same instructions: `tutor-instructions.md` (Drive: "Project
instructions" > "Tutor instructions"). Copy the text from "# AI Engineering
Tutor" to the end.

Do the setup on a computer (web app). After that, everything works on the
iPhone app.

## Claude (claude.ai)

1. Settings > Connectors: connect Google Drive with the account that sees the
   "AI Fundamentals" folder.
2. Projects > Create project. Name: "AI Fundamentals Tutor". Keep it private
   (Drive files only work in private projects).
3. Project instructions: paste the tutor instructions.
4. Project knowledge > Add > Google Drive: pick **only the lesson you're
   studying now** (e.g. "02 – Tokens and generation"). Google Docs added this
   way stay synced with Drive.
   - If the shared folder doesn't show up in the picker, open Drive, right-click
     "AI Fundamentals" > Organize > Add shortcut to My Drive, and try again.
5. When you pass a lesson's gate: remove that Doc from the project and add the
   next one. For the interview drill bank later, add lesson 15 the same way.

**Why only one lesson:** Claude reads all project files on every message. The whole
course is about 100k tokens, so you'd use up your limits fast. One lesson is
about 6–10k.

## ChatGPT (chatgpt.com)

1. Projects > New project. Name: "AI Fundamentals Tutor". If you're asked about
   memory, choose project-only memory.
2. Project menu (⋯) > Instructions: paste the tutor instructions.
3. Add files: all 16 lessons (00–15). Either:
   - Add from Google Drive and pick the 16 Docs in "AI Fundamentals", or
   - upload the `.md` files from the `lessons/` folder (skip DRIVE.md).

   These are **copies**: Drive links in ChatGPT projects don't sync. If a lesson
   is ever updated, delete that file in the project and add it again.

ChatGPT searches the files instead of reading them all each time, so having all 16
is fine. It's also handy for the "earlier lessons" warm-up questions.

## Daily use (both apps)

- **One chat per lesson.** The first message is `learn lesson 02`. In later
  sessions, open the same chat and type `continue`.
- If the chat gets very long or starts drifting, type `end session`, open a new
  chat, and paste the progress card with `continue`.
- **Save each progress card** in one Apple Note ("AI progress"). It's your backup
  memory and your record of which lessons are Hero.
- **Pairing with NotebookLM:** do a section in chat first, then watch the matching
  video as a review. Use NotebookLM quizzes and flashcards on the days between
  chat sessions.
- Commands: `next`, `deeper`, `simpler`, `example`, `diagram`, `skip`,
  `quiz me`, `review mistakes`, `boss fight`, `interview me`, `where am I`,
  `end session`. You can also just ask a side question at any time, and
  you'll get a short, direct answer.
- **Can't remember a command?** You don't need to. Every tutor message ends with
  a 👉 Next line that suggests what to type, and plain words like "let's do
  questions" also work.

## When we move on to the next lesson

A lesson is **Interview-ready** when you can do two things:
- Teach back the whole lesson from memory.
- Score 4/5 or higher on 3 interview questions, including one FDE customer scenario.

It becomes **Hero** when, on a later day, you answer its warm-up questions correctly.
The pace adapts to your answers. The full 10-question quiz, the boss fight and
the scored interview round run when you ask for them: `quiz me`, `boss fight`,
`interview me`.
