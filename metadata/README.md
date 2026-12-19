# Structured Metadata

This directory provides a machine-readable companion to the human-readable research chapters and `SOURCES.md`.

## Files

- `schemas/source.schema.json` — JSON Schema for source records.
- `schemas/glossary.schema.json` — JSON Schema for glossary records.
- `templates/source.template.json` — blank source-record template.
- `templates/glossary.template.json` — blank glossary-record template.
- `sources.jsonl` — one JSON source record per line, covering bibliography entries 1–57. Entries 1–44 were converted from the human-readable catalogue and deliberately marked `bibliographic_only` pending individual verification.
- `glossary.jsonl` — one JSON glossary record per line. It is initially empty; do not seed it with unverified definitions.

## Format rules

1. JSONL means one complete JSON object per line, UTF-8, with no Markdown fences or comments.
2. Use stable IDs: `SRC-0001`, `SRC-0002` for sources and `GLS-0001` for glossary entries. Never recycle an ID.
3. Keep the human-readable bibliography in `SOURCES.md`; metadata records complement it rather than replacing readable citations.
4. Use ISO 8601 dates (`YYYY-MM-DD`) and BCP 47 language tags where known (for example `kha`, `en`). Do not guess a language tag for multilingual or mixed material.
5. Use `unknown` when rights, licence, consent or AI-use permissions have not been established. Do not treat a publicly accessible URL as permission to redistribute, scrape or train on a work.
6. Distinguish the language of publication from the language variety/community discussed.
7. `review_status` describes what the project team actually inspected: `full_text`, `partial_text`, `abstract_only`, `catalogue_only`, `bibliographic_only`, or `not_reviewed`.
8. `evidence_role` describes how the source can be used: for example `primary_record`, `archaeological_report`, `linguistic_analysis`, `community_testimony`, `secondary_analysis`, or `catalogue_record`.
9. Do not use a source's metadata record as proof that every claim in that source is correct. Record relevant limitations in `notes`.
10. For interviews and community-contributed material, record consent scope and restrictions only in ways consistent with the consent agreement. Do not put private contact details or identifying information in public metadata.

## Evidence and review labels

Evidence status for claims and synthesis documents should use the repository's established labels: `VERIFIED`, `WELL-DOCUMENTED`, `ORAL TRADITION`, `DISPUTED`, and `REQUIRES VERIFICATION`. These are not interchangeable with source review status.

## Adding a source

1. Assign the next unused `SRC-` ID.
2. Copy `templates/source.template.json` and fill every required field.
3. Validate the object against `schemas/source.schema.json` by running `python scripts/validate_metadata.py` (also enforced by GitHub Actions).
4. Append it as one line to `sources.jsonl`.
5. Add/update the human-readable citation in `SOURCES.md`.
6. Update `RESEARCH_PROGRESS.md` if review status or a research priority changes.
7. Add a `CHANGELOG.md` entry for material corrections or changes in interpretation.

## Adding a glossary term

1. Assign the next unused `GLS-` ID.
2. Copy `templates/glossary.template.json`.
3. Record the language variety, locality/community scope and spelling/orthography.
4. Add a source ID for every sourced definition or usage note.
5. Do not merge near-synonyms across Khasi, Pnar, War, Bhoi or Lyngngam without evidence.
6. Mark community validation honestly; do not claim a term is community-verified without review by relevant speakers or knowledge holders.

## Current limitations

The source register now contains all 57 bibliography entries. Entries 1–44 are structured transcriptions of the existing bibliography, not newly verified research; their review status is `bibliographic_only` and permissions remain unknown. Entries 45–57 retain their individual review-depth records. The glossary register remains empty pending sourced, variety-specific and reviewable entries.
