---
name: pr-check
description: Full check of one document through the helper chain (sorter, checklist checker, letter helper for letters, consistency checker, final checker). Use for /pr-check or "check this document".
---
# Document check chain
1. If the file is in `00-inbox`, run **document-sorter** first. Show the extracted facts for the person to confirm — then keep going in the same reply (don't stop and wait).
2. Run **checklist-checker** (completeness + eligibility math).
3. Only for reference letters / letters of explanation: run **letter-template-helper**.
4. Run **consistency-checker**.
5. Run **final-checker** → verdict ✅ READY / 🔧 NEEDS FIX / 🛑 SEE A PROFESSIONAL. Always give a verdict in this reply: any mismatch with profile.md or unconfirmed fact = 🔧 NEEDS FIX (quote the rule it affects, recount months/hours for each version).
6. Show the person: verdict, must-fix list (max 5, each with the official quote), what was good, next steps. Update documents.md status.
Never edit the person's original document; drafts go to `08-forms-letters` with `_draft` in the name. Never add facts.

Questions to the person (e.g. "which date is true?", "update status.md?") are always numbered multiple choice with "I don't understand — explain please" (AskUserQuestion when available), never open questions. Any claim that is not in a quote is removed or marked "not checked on the official site".
