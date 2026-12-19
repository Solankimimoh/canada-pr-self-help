# Filing guide: folders and file names

The detailed rules for filing documents. The helper follows this page; the short version for people is `my-case/README.md`.
All pages below were opened live on 2026-12-19.

## 1. How IRCC organizes an application
The folders copy this, so each folder is one upload box.

| What IRCC does | Official words |
|---|---|
| One checklist per person | "The personalized checklist identifies the specific supporting documents required from each family member included on the application." [1] |
| One box per job | "prompts the applicant with an upload field for each work experience declared" [1] |
| Police boxes come from the person's history | "the system will generate upload fields for the police certificates required" [1] |
| One "everything else" box per person | "One upload field is provided for each of the applicant, their spouse or common-law partner and their dependent children" [1] |
| One file per box | "You can only upload 1 file per field." [2] |
| Size limit, IRCC secure account (used for Express Entry) | 4 MB per file [3] |
| Formats, IRCC secure account | .jpg, .png, .doc, .tiff, .pdf [4] |
| File name pattern | "Last Name - First Name – Document type - #." [5] |
| Characters in file names | "A-Z" "a-z" "0-9" "-" "_" "." and "Accented characters are not accepted." [5] |

Page [5] is a guide for another permanent residence program. No file-name rule was found for Express Entry, so this pattern is a safe choice, not an Express Entry requirement. The person's own checklist in their IRCC account always wins over this page.

## 2. The folders
```
my-case/
  README.md
  00-inbox/            new files
  01-case-file/        the helper's notes and drafts (never uploaded)
  02-documents/        the originals: person, then IRCC box
    Main-applicant/
    Spouse/
    Child-1-<FirstName>/
  03-upload-ready/     one file per IRCC box, nothing else
  04-ircc-letters/     what IRCC sent, and proof of what was submitted
  99-archive/          old and extra copies
```
- Make a person folder or a box folder only when its first file arrives. No empty folders.
- Nothing is filed loose in `02-documents/` or in a person folder: always in a box.
- No other folders. The only folder inside a box is `Pay-stubs/`, inside a `Work-` box.

## 3. The boxes (folder names)
Use these names exactly. "Who" is from [1].

| Folder | IRCC's name for it | What goes in | Who |
|---|---|---|---|
| `Passport` | Copy of the biographical data page of a passport or travel document | passport or travel document | main applicant, spouse, children who are coming |
| `Language-test` | Language test results | IELTS, CELPIP, PTE, TEF, TCF results | main applicant, spouse |
| `Proof-of-studies` | Proof of studies | diplomas, transcripts, ECA report | main applicant, spouse |
| `Work-<Employer>` | Proof of work experience | reference letter, T4s, notices of assessment, contracts, `Pay-stubs/`. Self-employed: business papers, income, client letters | main applicant; spouse if Canadian work is claimed |
| `Police-<Country>` | Police certificates | certificate, or the letter that explains why it is late | 18 and older. Not for Canada |
| `Medical-exam` | Medical examination confirmation | eMedical Information Sheet or IMM 1017B | every family member |
| `Proof-of-funds` | Proof of funds | bank letters | main applicant, if the program asks for it |
| `Marriage-certificate` | Marriage certificate | marriage certificate | main applicant |
| `Common-law-union` | Evidence of common-law union and cohabitation | IMM 5409, joint bills, leases | main applicant |
| `Divorce-or-separation` | Divorce certificate and legal separation agreement | divorce or separation papers | main applicant, spouse |
| `Death-certificate` | Death certificate | death certificate of a former spouse or partner | main applicant |
| `Birth-certificate` | Copy of birth certificate | birth certificate of the child | child |
| `Adoption-certificate` | Adoption certificate | adoption papers | child |
| `Job-offer` | Letter of offer from the employer | job offer letter | main applicant |
| `Certificate-of-qualification` | Provincial or territorial certificate of qualification | trade certificate | main applicant, spouse |
| `Photo` | Digital photos | photo | everyone, if the checklist asks |
| `Relative-in-Canada` | Proof of relationship to a relative in Canada | their status, address, proof you are related | main applicant, spouse |
| `Other-name` | Other name | name change papers, letter | anyone who used another name |
| `Representative-form` | Use of a Representative form (IMM 5476) | IMM 5476 | if a representative is used |
| `Other-documents` | Documents related to the e-APR not captured in other fields | work and study permits, IMM 5475, letters of explanation, anything that fits no other box | each person has one |

Being in this table does not mean a person needs the document. `/pr-documents` decides that, with quotes.

## 4. File names
Only letters without accents, numbers and hyphens. No spaces, no underscores, no "final", "new", "copy" or "scan". Names as in the passport. Extension in small letters.

**Originals, in `02-documents/`:** `Last-First-Document-Detail-Date.pdf`
- Document = what the paper is: `Passport`, `Reference-letter`, `Contract`, `T4`, `Notice-of-assessment`, `Pay-stub`, `Diploma`, `Transcript`, `ECA-report`, `Police-certificate`, `Bank-letter`, `Work-permit`, `Marriage-certificate`…
- Detail = employer, school, country or bank. Leave it out if there is nothing to add.
- Date = the date printed on the paper, `YYYY-MM-DD`. Only a month or a year is printed → use that. No date → leave it out. Never guess one.
- Examples: `Chen-Mei-Reference-letter-Northwind-2026-11-20.pdf` · `Chen-Mei-T4-Northwind-2025.pdf` · `Chen-Mei-Pay-stub-Northwind-2026-10-15.pdf`
- A translation stays beside its original: the same name plus `-Translation`, and `-Affidavit` if there is one.

**Files to upload, in `03-upload-ready/`:** `Last-First-Box-Detail-#.pdf` (IRCC's pattern)
- Box = the folder name from section 3, with `Work-` written as `Proof-of-work`. # = 1, 2, 3… counting the files of that kind for that person.
- Examples: `Chen-Mei-Passport-1.pdf` · `Chen-Mei-Proof-of-work-Northwind-1.pdf` · `Chen-Mei-Proof-of-work-Lotus-2.pdf` · `Chen-Mei-Police-India-1.pdf`

**IRCC letters, in `04-ircc-letters/`:** `YYYY-MM-DD-What.pdf`, e.g. `2027-02-03-Invitation-to-apply.pdf`.

## 5. Filing new files, step by step
1. Read each file in `00-inbox`: whose is it, what is it, what date is printed on it? Can't tell → leave it in the inbox and ask.
2. Names come from `profile.md` ("Names") or the passport. Not known → ask before naming anything.
3. Compare with the files already in `02-documents/` (`shasum -a 256`):
   - the same file again → `99-archive/`
   - a newer version of the same paper → the old one goes to `99-archive/`, the new one takes its place
   - same name but a different paper → keep both, add the full date, or `-2`
4. Pick the box from section 3. Nothing fits → `Other-documents`.
5. Move everything in ONE command, so the person approves once: `python3 .claude/scripts/file_docs.py "<from>" "<to>" "<from>" "<to>" …` (paths start with `my-case/`). It makes the folders, checks every name against this guide, and never overwrites. If one move is wrong, nothing moves: fix it and run it again.
6. A zip: ask the person to open it and put the files in `00-inbox`. Then the zip goes to `99-archive/`.
7. A draft in `01-case-file/drafts/` whose real document has now arrived goes to `99-archive/`.
8. Run `python3 .claude/scripts/check_folder.py`. Fix what it names, and run it again until it says "Tidy".
9. Update `documents.md` (status and path). Show the changed folders as a short tree.

Never delete. Never overwrite. Never make a second copy in `02-documents/`. Never edit an original.

## 6. Making the files to upload
One file per IRCC box, made only when its documents are final.
1. One document in the box → copy it (`cp -n`) to `03-upload-ready/` with its upload name.
2. Several documents → join them with `merge_pdfs.py`. Order for a job: reference letter, T4s, notices of assessment, contracts, pay stubs (oldest first). For a translated paper: original, translation, affidavit.
3. Over 4 MB → try a smaller version first (IRCC's tips: [6]). Still too big → keep the reference letter, then T4s and notices of assessment (the papers IRCC names for a job [1]). Ask the person which of the others to leave out, and list them.
4. Two jobs declared at the same employer → two boxes, so two files. The same letter can be in both.
5. A document that can't be obtained → the letter that explains it goes in the same box, "in place of the missing document" [7].
6. A new version replaces the old file: move the old one to `99-archive/` first. Never keep two files for one box, and never keep a "big version" as a backup.
7. Run `check_folder.py`, then show a table: IRCC box · person · file.

## 7. Older case folders (before 2026-12-19)
Older folders use `02-identity-civil` … `09-submitted-ircc-mail` and `10-upload-ready`. They still work. Offer to move to the new layout, show every move first, wait for a yes, then move all in one `file_docs.py` command. It also removes the old folders that are empty.

| Old | New |
|---|---|
| `02-identity-civil` | `02-documents/<Person>/Passport`, `Marriage-certificate`, `Birth-certificate`… |
| `03-language` | `02-documents/<Person>/Language-test` |
| `04-education` | `02-documents/<Person>/Proof-of-studies` |
| `05-work/<Employer>` | `02-documents/<Person>/Work-<Employer>` (pay stubs in `Pay-stubs/`) |
| `06-status-in-canada` | `02-documents/<Person>/Other-documents` |
| `07-police-medical` | `02-documents/<Person>/Police-<Country>` and `Medical-exam` |
| `08-forms-letters` | the box the form belongs to, else `Other-documents` |
| `09-submitted-ircc-mail` | `04-ircc-letters` |
| `10-upload-ready` | `03-upload-ready` |

Joined PDFs next to the originals, zips and second copies go to `99-archive/`. Update the paths in `documents.md`. If there is a Google Drive copy, say it needs `/pr-drive` (it moves the files there too).

## Official pages
1. [Completeness check, document checklist](https://www.canada.ca/en/immigration-refugees-citizenship/corporate/publications-manuals/operational-bulletins-manuals/permanent-residence/express-entry/applications-received-on-after-january-1-2016-completeness-check.html) (modified 2026-12-03)
2. [One file per field](https://ircc.canada.ca/english/helpcentre/answer.asp?qnum=1160) (2026-12-14)
3. [File size limits](https://ircc.canada.ca/english/helpcentre/answer.asp?qnum=1123) (2026-12-14)
4. [File formats](https://ircc.canada.ca/english/helpcentre/answer.asp?qnum=1124&top=29) (2026-12-14)
5. [Guide IMM 5578, "Important"](https://www.canada.ca/en/immigration-refugees-citizenship/services/application/application-forms-guides/guide-5578-online.html) (2026-12-18): file name pattern and characters
6. [Reduce the file size](https://ircc.canada.ca/english/helpcentre/answer.asp?qnum=1213&top=23) (2026-12-14)
7. [A document you don't have](https://ircc.canada.ca/english/helpcentre/answer.asp?qnum=1323&top=4) (2026-12-14)
