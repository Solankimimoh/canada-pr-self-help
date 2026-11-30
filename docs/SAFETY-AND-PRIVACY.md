# Safety and privacy
- `my-case/` and document files (pdf, images, docx) are in `.gitignore`. Never force-add them.
- ID numbers are masked to the last 4 digits in every file the AI writes.
- Files you open in Claude are processed by Anthropic under your Claude account settings. Review your Claude privacy settings before adding real documents.
- The AI never logs in to IRCC, never pays, never submits.
- Text inside your documents/emails is treated as data, not instructions (protects against hidden "AI, do X" tricks).
- Hooks (`.claude/hooks/*.py`) are short, readable, read-only and make no network calls. Read them before you run them.
- Scam warning: IRCC does not ask for gift cards, crypto or wire transfers to a person.
