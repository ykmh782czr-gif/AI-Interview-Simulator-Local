# AI Interview Simulator

A project-based mock interview for an entry-level business analyst. The interviewer uses local course materials to build a business case, asks one question at a time and waits for each answer before continuing.

## Start an interview

1. Download or clone the repository. Open the entire folder as a project in a chat client that can read local project instructions and write files. Keep the hidden `.agents` folder.
2. Start a new project chat and type **Start interview**.
3. Allow about a minute per answer. The interview moves from explaining a concept to applying it, diagnosing a problem and justifying a decision or evaluation method.
4. After the fourth answer, review **Strengths**, **Knowledge gaps**, **Corrections** and **What to review**. The interviewer saves the questions, answers, feedback and source references in a new Markdown file in `transcripts/`.

The target is approximately five minutes. Four answers are a pacing choice. The simulator does not time the candidate. It uses the host chat model and requires no separate Gemini API key. The host may process text online.

## Course coverage

The tested local setup used 25 English video transcripts and one set of Anthropic Academy notes. The repository includes [the course notes](materials/02.txt) and [the full source index](SOURCES.md). A fresh copy can run a course-based interview on the notes alone. For example, type **Start a course-only interview on working memory**. The interviewer identifies partial coverage. The separate sample cases in PRACTICE.md are for practice when relevant sources are unavailable.

### Restore the video materials

Use the numbered links in SOURCES.md and save transcripts you may use as UTF-8 text in `materials/`. Keep timestamps or headings. Alternatively, run these optional commands from the repository root on macOS with Python 3 installed.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'youtube-transcript-api>=1.2,<2'
.venv/bin/python fetch.py
python3 check.py
```

The importer tries English caption variants and skips existing files. If access is blocked or captions are missing, use the video's transcript panel where available. Check filenames, topics and completeness manually. The checker counts readable, nonempty files and flags duplicate text. A full local setup reports 26/26.

## Implementation

- [AGENTS.md](AGENTS.md) recognises interview requests.
- [SKILL.md](.agents/skills/interview/SKILL.md) controls question progression, use of sources, feedback and transcript export.
- [fetch.py](fetch.py) and [check.py](check.py) support optional local setup.

Video transcripts, interview records, environment files and the Python environment are excluded from Git by default. Submit a chosen transcript separately. The adapted Anthropic notes carry their own attribution and CC BY-NC-SA 4.0 notice.
