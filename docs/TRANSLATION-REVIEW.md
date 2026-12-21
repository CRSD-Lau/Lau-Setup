<!-- Author: Neil Mitchell; Creator: Neil Mitchell; Last Modified By: Neil Mitchell -->

# Translation review matrix

This is the durable handoff for fluent-reader review of Lau Setup beginner
guides. English remains authoritative. Old localized release notices do not
establish that the full translated body matches the current installer.
All human-review rows below remain unreviewed.

## Ready comparison packets

In a full Git checkout, run `python tools/prepare_translation_review.py`, then open
`reports/native-review/index.html`. There are nine language packets, each with
current English and the existing translation side by side for the three
primary guides. This works offline and makes no translation-service requests.
The manifest records the source revision, exact file hashes and automated
freshness; freshness is separate from human approval. If input files changed
since the recorded revision, use their recorded hashes to identify the snapshot.

Check installation and restore steps, unsigned-installer wording, platform
exclusions, prerequisites and limitations. Keep commands, filenames, URLs,
product names and community credits intact. Partial reviews are useful; state
which documents and sections are still unreviewed.

Copy this for each proposed correction:

```text
Language / document / section:
Source revision and source SHA256 (from manifest.json):
Translation SHA256 (from manifest.json):
English sentence:
Current translated sentence:
Suggested replacement:
Reason / meaning changed:
Reviewer name and date:
Reviewed scope / unreviewed sections:
```

Apply accepted changes through the existing translation source/glossary
workflow, then regenerate and verify. Direct edits to generated pages alone
are not durable. A packet is not a human review and never fills a reviewer row.

## How to use this table

For a review, first select the English source revision that the reviewer will
compare. Record that revision, the reviewer, and a concise result below. Do not
fill in a revision from a later change, and do not treat an empty row as a
review. Correct durable wording in the English source or translation tooling;
generated localized files can be replaced by the translation workflow.

| Language | Primary docs | English source revision selected by reviewer | Reviewer | Result |
| :--- | :--- | :--- | :--- | :--- |
| German (`de`) | `README.md`, `START-HERE.txt`, `wine/README.txt` | Pending | Unreviewed | Unreviewed |
| Spanish (Spain) (`es-ES`) | `README.md`, `START-HERE.txt`, `wine/README.txt` | Pending | Unreviewed | Unreviewed |
| Spanish (Mexico) (`es-MX`) | `README.md`, `START-HERE.txt`, `wine/README.txt` | Pending | Unreviewed | Unreviewed |
| French (`fr`) | `README.md`, `START-HERE.txt`, `wine/README.txt` | Pending | Unreviewed | Unreviewed |
| Korean (`ko`) | `README.md`, `START-HERE.txt`, `wine/README.txt` | Pending | Unreviewed | Unreviewed |
| Russian (`ru`) | `README.md`, `START-HERE.txt`, `wine/README.txt` | Pending | Unreviewed | Unreviewed |
| Simplified Chinese (`zh-CN`) | `README.md`, `START-HERE.txt`, `wine/README.txt` | Pending | Unreviewed | Unreviewed |
| Traditional Chinese (`zh-TW`) | `README.md`, `START-HERE.txt`, `wine/README.txt` | Pending | Unreviewed | Unreviewed |
| Brazilian Portuguese (`pt-BR`) | `README.md`, `START-HERE.txt`, `wine/README.txt` | Pending | Unreviewed | Unreviewed |

The table is a review queue, not evidence of completed language review.
Do not mark all languages reviewed from a single-language sample. See the
[compatibility follow-up](COMPATIBILITY-FOLLOW-UP.md) for the current evidence
boundary and outstanding inputs.
