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

## Make the file to upload (only after the person confirmed the facts)
Follow section 6 of `docs/FILING-GUIDE.md`: one file per IRCC upload box, in `03-upload-ready`, with its upload name.
Ask (AskUserQuestion): "Make the upload file for <box> from these N files?" (a) Yes (b) No, not yet (c) I don't understand — explain please.
- Say first why: quote "You can only upload 1 file per field" (https://ircc.canada.ca/english/helpcentre/answer.asp?qnum=1160, read it live).
- On yes, several files: `python3 .claude/scripts/merge_pdfs.py my-case/03-upload-ready/<Last>-<First>-<Box>-<Detail>-<#>.pdf <files in the guide's order>`. PDFs only; for photos, ask the person to scan or export them to PDF themselves. One file: `cp -n`.
- Size: compare with the limit quoted from https://ircc.canada.ca/english/helpcentre/answer.asp?qnum=1123; too big → the guide's section 6, and list what was left out.
- Originals stay where they are. Run `check_folder.py`. Tell the person to open the new file and check every page before uploading. Add the file to documents.md.
- If the script says "Not merged", show its message and stop. Never install anything without asking.

Never edit the person's original document; drafts and notes go to `01-case-file/drafts/` with `_draft` in the name. Never add facts.

Questions to the person (e.g. "which date is true?", "update status.md?") are always clickable choices (AskUserQuestion) with "I don't understand — explain please", never open questions. Any claim that is not in a quote is removed or marked "not checked on the official site".
