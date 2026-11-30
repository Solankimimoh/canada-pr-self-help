---
name: pr-check
description: Full check of one document through the helper chain (sorter, checklist checker, letter helper for letters, consistency checker, final checker). Use for /pr-check or "check this document".
---
# Document check chain
1. If the file is in `00-inbox`, run **document-sorter** first; ask the person to confirm the extracted facts.
2. Run **checklist-checker** (completeness + eligibility math).
3. Only for reference letters / letters of explanation: run **letter-template-helper**.
4. Run **consistency-checker**.
5. Run **final-checker** → verdict ✅ READY / 🔧 NEEDS FIX / 🛑 SEE A PROFESSIONAL.
6. Show the person: verdict, must-fix list (max 5, each with the official quote), what was good, next steps. Update documents.md status.
Never edit the person's original document; drafts go to `08-forms-letters` with `_draft` in the name. Never add facts.
