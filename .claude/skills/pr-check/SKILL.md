---
name: pr-check
description: Full check of one document, or a whole set of the same kind (e.g. all pay stubs, all bank letters, all police certificates), through the helper chain (sorter, checklist checker, letter helper for letters, consistency checker, final checker). Can then join a checked set into one PDF in date order. Use for /pr-check, "check this document", or "check all my pay stubs".
---
# Document check chain
**One file or a set?** If the person names several files, a folder, or a kind ("all my pay stubs"), check them as ONE set. Otherwise one file.

1. If files are in `00-inbox`, run **document-sorter** first. Show the extracted facts for the person to confirm — then keep going in the same reply (don't stop and wait).
2. Run **checklist-checker** (completeness + eligibility math). For a set, give it all files of the set at once, sorted by date.
3. Only for reference letters / letters of explanation: run **letter-template-helper**.
4. Run **consistency-checker**.
5. Run **final-checker** → verdict ✅ READY / 🔧 NEEDS FIX / 🛑 SEE A PROFESSIONAL. Always give a verdict in this reply: any mismatch with profile.md or unconfirmed fact = 🔧 NEEDS FIX (quote the rule it affects, recount months/hours for each version).
6. Show the person: verdict, must-fix list (max 5, each with the official quote), what was good, next steps. For a set, add one short table: file · period · key numbers (hours, pay, balance) · ✅/🔧, then the gaps, overlaps and totals. Update documents.md status.

## Join a set into one PDF (only after the person confirmed the facts)
Ask (AskUserQuestion): "Join these N files into one PDF, in date order?" (a) Yes (b) No, keep them separate (c) I don't understand — explain please.
- Say first: the official pages don't say whether to join files; follow your IRCC checklist. Accepted formats: quote the Help Centre page in the path map.
- On yes: `python3 .claude/scripts/merge_pdfs.py my-case/10-upload-ready/<PERSON>_<Type>_<first>_to_<last>.pdf <files oldest first>`. PDFs only; for photos, ask the person to scan or export them to PDF themselves.
- Originals stay where they are. Tell the person to open the new file and check every page before uploading. Add the file to documents.md.
- If the script says "Not merged", show its message and stop. Never install anything without asking.

Never edit the person's original document; drafts go to `08-forms-letters` with `_draft` in the name. Never add facts.

Questions to the person (e.g. "which date is true?", "update status.md?") are always numbered multiple choice with "I don't understand — explain please" (AskUserQuestion when available), never open questions. Any claim that is not in a quote is removed or marked "not checked on the official site".
