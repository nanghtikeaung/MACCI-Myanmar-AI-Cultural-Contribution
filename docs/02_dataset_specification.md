# Myanmar Cultural Dataset Specification (MACCI)

Creator/curator: Nang Htike Aung. Version: dataset_v1 pilot (2026-12-29).

## Structure

MACCI/dataset_v1/ with images/ (characters, clothing, historical, culture,
architecture), videos/ (dance, activities, ceremonies), audio/
(burmese_speech, vocabulary), metadata/ (assets.csv, metadata.jsonl,
source_registry.csv, license_registry.csv, annotation_registry.csv) and
reports/ (research_report.md, quality_report.md, license_report.md,
needs_review.csv), plus dataset_card.md and README.md.

## Record schema

Each record carries: record_id (MACCI-000001), category, subcategory,
title, original_title, caption_my, caption_en, media_type, media_path,
file_format, original and downloaded dimensions, sha256, dhash, source
website/URL/download URLs, creator, credit, publication_date,
source_description, discovered_via, license, license_url, usage_terms,
commercial_use, redistribution, attribution_required, attribution_text,
rights_conditions, copyright_restrictions, clothing, colour, accessories,
pose, camera_angle, environment, activity, historical_period,
cultural_context, quality_flags, review_notes, rights_status, quality_status, human_verified,
dataset_creator_curator, project. Missing values are UNKNOWN, never
fabricated.

## Rules

Only human-verified APPROVED records enter a publication-ready release.
Images keep their original licenses; the dataset ships a license registry
instead of claiming a blanket license. Ethnicity, religion and identity
are never inferred from appearance.
