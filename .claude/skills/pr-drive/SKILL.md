---
name: pr-drive
description: Copies the person's case folder to their own private Google Drive folder (an online copy) with the Google Drive connector. The folder on this computer stays the main copy. Use for /pr-drive, "copy to Drive", "back up online", "update my online copy", or right after setup when the person chose Google Drive.
---
# Online copy in Google Drive (Step guide)
`my-case/` on this computer is the main copy; all other commands work there. This makes a private copy in the person's own Google Drive.
Never share, never change sharing, never delete anything in Drive. Never use the Drive search tool (strict mode blocks it): keep folder IDs in the list below.

1. No `my-case/` → "not saved yet, run /pr-start" and stop. No Google Drive connector tools (create_file) → say: "Connect Google Drive in Claude first (Settings → Connectors), then type /pr-drive again." and stop.
2. List = `my-case/01-case-file/drive-copy.md` (columns: File · sha256 · Drive file ID · Copied on; plus the Drive folder IDs at the top).
   - No list yet → ask (AskUserQuestion): "Make a private folder **Canada PR – my case** in your Google Drive and copy your case there? Only you can see it." (a) Yes, copy it (b) Not now (c) I don't understand — explain please.
   - On yes: create_file with contentMimeType `application/vnd.google-apps.folder` (not the old `mimeType` field), `inheritedPermissionsDisabled: true`; then the same folders and subfolders as on this computer, as needed (same names, parentId = the folder above). Save the IDs in the list.
   - List exists → check the main folder with get_file_metadata. Gone or in trash → tell the person and ask before making a new one.
3. Copy: every file in every folder of `my-case/`, with subfolders. Skip `00-inbox` (not checked yet), `99-archive`, `.keep`, `README.md`, `drive-copy.md`.
4. Per file: Bash `shasum -a 256 "<absolute path>"`. Same hash and same path as in the list → skip. Same hash, new path (the file was moved or renamed here) → no new upload: update_file on the old copy (new parentId, new title), update its row. In the list but no longer in those folders here → move its Drive copy into the Drive `99-archive`, remove its row. Else create_file: title = file name, parentId = its Drive subfolder, contentMimeType (`application/pdf`, `image/jpeg`, `image/png`, `text/markdown`), `disableConversionToGoogleType: true`, `base64Content` = `sha256:<hash>:<absolute path>` (a file reference: never paste file contents). If the file was copied before, move the old Drive copy into the Drive `99-archive` subfolder (update_file parentId). Update its row.
5. Show: X new, Y updated, M moved, Z unchanged, and the Drive folder link. One line: "Your computer folder is still the main copy. When I say your online copy is out of date, type /pr-drive."

Questions are clickable choices (AskUserQuestion) with "I don't understand — explain please".
