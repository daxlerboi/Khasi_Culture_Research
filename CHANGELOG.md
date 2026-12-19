# Changelog

This file records material changes to the research archive, including additions, corrections, changes in interpretation and metadata-policy changes. It is intentionally concise; detailed source-by-source review status remains in `RESEARCH_PROGRESS.md` and `SOURCES.md`.

The entries below are a retrospective baseline reconstructed from the repository's research tracker and current documents. Earlier changes may not be exhaustively represented.

## [0.4.0] — 2026-12-19

### Added
- Converted bibliography entries 1–44 into structured source records, bringing the JSONL register to 57 records.
- Added a local JSON Schema validation script and GitHub Actions workflow for source/glossary metadata, duplicate IDs and source-reference integrity.

### Methodology
- Entries 1–44 are explicitly marked `bibliographic_only`; metadata conversion does not imply that the source has been read or independently verified.
- Rights, licence and AI-training permissions remain unknown unless separately established.

## [0.3.0] — 2026-12-16

### Added
- Introduced a machine-readable metadata system under `metadata/`.
- Added JSON Schemas and templates for source and glossary records.
- Added a JSON Lines source register for Phase 2 sources 45–57.
- Added explicit fields for source review depth, evidence role, community/variety scope, rights, licence, AI-training permission, consent and restrictions.

### Methodology
- Unknown rights, consent or AI-use status must be recorded as `unknown`, never inferred from public accessibility.
- Abstracts, catalogues and bibliographic records must not be labelled as full-text reviewed.
- Community-reported knowledge and oral tradition must retain attribution and access restrictions where consent permits.

## [0.2.0] — 2026-12-16 (retrospective baseline)

### Added
- Added the Phase 2 detailed chapters on archaeological evidence, Proto-Khasian comparative linguistics, and Khasi-language primary-source discovery and print history.
- Expanded the source catalogue with entries 45–57.
- Updated the root navigation, topic READMEs and research progress tracker.

### Methodology
- Distinguished full-text review from abstract, catalogue and bibliographic discovery.
- Recorded unresolved questions and access barriers rather than presenting incomplete review as completed research.

## [0.1.0] — 2026-12-16 (retrospective baseline)

### Added
- Established the 22-domain research structure, foundational topic documents, source catalogue, methodology, contribution guidance and progress tracker.
- Introduced evidence labels and principles for community distinctions, source criticism, consent and rights.

## Change policy

- Add a dated entry for every material correction or reinterpretation; do not silently overwrite a consequential claim.
- State what changed, why it changed, and which source(s), page(s), field evidence or community review support it.
- Preserve the earlier interpretation in the changelog when it helps explain the research history.
- Routine typo fixes and formatting-only edits need not receive individual entries.
- A version number is a synthesis milestone, not a claim that the whole repository is complete.
- Git commit history remains the detailed technical record. Git tags may be added for stable releases, but are not implied by these changelog labels.
