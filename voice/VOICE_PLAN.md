# MACCI Burmese Voice — Plan

**Project:** Myanmar AI Cultural Contribution Initiative (MACCI)
**Creator:** Nang Htike Aung — ORCID [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)
**Parent dataset:** DOI [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373) ·
[huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
**Status:** Preparation phase — sentence bank ready (`sentences.csv`, 534 sentences), no audio recorded yet.
**Prepared:** 2026-12-30

## 1. Why

Burmese is severely under-resourced for speech AI. In MACCI's earlier check, Mozilla Common
Voice listed Burmese with **0 validated / 0 recorded hours** (re-verify the current figure on
the Common Voice languages page before any outreach — numbers change). Without open,
consented Burmese speech, TTS and ASR systems either skip Burmese or train on scraped,
unconsented audio. MACCI Voice aims to be the clean alternative:

- **Cultural-vocabulary first** — sentences built around the 670-term MACCI glossary
  (`../glossary/glossary.csv`): clothing, food, festivals, architecture, music, dance,
  cultural concepts, plus everyday speech. These are exactly the words generic corpora miss
  (longyi, acheik, mohinga, Thingyan, hsaing waing…).
- **TTS-quality, single-speaker first** — the creator's own voice, recorded cleanly, so the
  first release is usable for text-to-speech training, not just ASR.
- **Consent-clean** — every speaker signs the bilingual consent form (`consent_form.md`)
  before recording; nobody else's voice is used without explicit written consent.

## 2. Sentence bank (done)

`sentences.csv` — 534 original sentences written for MACCI (no copied text, so they can be
released CC0), columns `id, sentence_my, transliteration, english, category, source_term`.

| Category | Count | Source |
|---|---:|---|
| food | 97 | glossary food terms |
| cultural | 80 | glossary cultural terms |
| clothing | 75 | glossary clothing terms |
| festival | 71 | glossary festival terms |
| everyday | 71 | original everyday sentences (greetings, numbers, time, travel, work) |
| architecture | 60 | glossary architecture terms |
| music | 40 | glossary music terms |
| dance | 40 | glossary dance terms |
| **Total** | **534** | |

Design rules applied: natural spoken Burmese, short (TTS-friendly, roughly 5–15 words),
one clear idea per sentence, no political content, no brand names, digits spelled out as
words. Transliteration is a practical romanisation for non-Burmese readers, not a phonemic
transcription.

**Growth target:** 534 is a seed. Common Voice activation needs far more (see §3), and a
good single-speaker TTS set wants 2,000–5,000 sentences (~3–8 hours). Expansion path:
remaining glossary terms (daily_life, rest of architecture/cultural), then new frames per
term, then phonetically balanced everyday sentences. Each batch stays original/CC0.

## 3. Mozilla Common Voice activation (verified 2026-12-30)

Checked against Mozilla's Common Voice FAQ and project documentation:

- Sentences must be **CC0 / public domain** (or your own writing released as CC0) and
  **shorter than 15 words**. Our bank already meets this; release the sentence text CC0
  explicitly so it can be imported.
- Sentences are added via the Sentence Collector (Write page) or **bulk import via GitHub**,
  and each sentence must be **reviewed and accepted by two people** before it enters the pool.
- A language launches for recording when (a) the website interface is localised via
  Mozilla's Pontoon platform (FAQ: site ready at ~75% translated; older project docs cite
  90% localisation) and (b) enough sentences are collected (project docs cite **5,000
  sentences** for a language to be contributable). Treat 5,000 as the planning target and
  confirm current thresholds with the Common Voice team, since requirements evolve.
- Recordings are validated by community votes (two up-votes = validated); datasets are
  released roughly quarterly under **CC0**, and since October 2025 downloads are served
  through the **Mozilla Data Collective** rather than Hugging Face.
- Contact: commonvoice@mozilla.com.

**Activation steps for Burmese:**

1. Re-check Burmese status on Common Voice (localisation %, sentence count, hours) — it may
   already be partially set up; join, don't duplicate.
2. If localisation is incomplete: translate the interface on Pontoon (creator + volunteers).
3. Bulk-import the MACCI sentence bank (CC0) via the GitHub sentence-import route; recruit
   at least two independent reviewers for sentence approval.
4. Grow the bank toward 5,000 sentences (glossary expansion + community writing sessions).
5. Once recording opens, seed it with MACCI speakers and run community recording events.
6. In parallel, keep publishing the MACCI-native dataset (§6) — Common Voice is a
   distribution/community channel, not a substitute for the curated TTS set.

## 4. Recording specifications

Master recordings (see `recording_guide.md` for the practical setup):

- **Format:** WAV, mono, 48 kHz, 16-bit minimum (24-bit preferred). Never record the master
  as MP3/AAC; compressed copies are derived later.
- **One sentence per file**, 0.3–0.5 s of silence at head and tail, no trimming into speech.
- **Levels:** peaks between −6 and −3 dBFS, no clipping, consistent mic distance.
- **Noise:** quiet room, target noise floor below −50 dBFS; no fan/AC/traffic, no echoey
  bare walls (soft furnishings or a closet of clothes works).
- **Delivery:** natural pace, clear articulation, same voice energy across a session;
  re-record any take with a stumble, cough, or misread word — do not edit mid-sentence.
- **Sessions:** 100–150 sentences per session (~30–45 min with breaks) to avoid voice fatigue;
  534 sentences ≈ 4–5 sessions ≈ 1–1.5 hours of finished audio.

## 5. Consent process

1. Speaker reads and signs `consent_form.md` (English/Myanmar) **before** recording.
2. Speaker chooses the licence: **CC0** (recommended; required for Common Voice
   compatibility) or **CC BY 4.0** (attribution). The choice is recorded per speaker and
   travels with the metadata. Mixed-licence speakers are kept in separate subsets, never
   silently relabelled.
3. The form states plainly that open release means anyone may use the voice, including for
   AI training and voice synthesis, and that published copies cannot be fully recalled.
   A separate opt-in line covers voice-cloning/synthesis use for CC BY speakers.
4. Phase 1 is adults only (18+). No minors, no third-party recordings, no scraped audio.
5. Speakers are identified by pseudonymous IDs (`spk01`, `spk02`, …); real names appear
   only if the speaker opts in to attribution. Signed forms are stored privately, never
   published.
6. Withdrawal: a speaker may withdraw before publication at any time; after publication,
   MACCI removes the speaker from future releases on request and notes the change in the
   changelog (already-downloaded copies cannot be recalled — stated in the form).

## 6. Dataset structure & publishing

```
voice/
  VOICE_PLAN.md          this plan
  sentences.csv          sentence bank (CC0)
  consent_form.md        bilingual consent form
  recording_guide.md     creator recording guide
  audio/spk01/           WAV masters, one file per sentence
    MACCI-V-0001.wav
    ...
  metadata.csv           id, file, sentence_my, transliteration, english,
                         category, source_term, speaker_id, licence,
                         duration_s, sample_rate, consent_on_file
  README.md              dataset card (created at first audio release)
```

File naming: `<sentence_id>.wav` inside `audio/<speaker_id>/`, e.g.
`audio/spk01/MACCI-V-0001.wav`. IDs are stable forever; corrected re-recordings replace the
file and bump the dataset version, never renumber.

**Publish plan:**

1. **GitHub** (`MACCI-Myanmar-AI-Cultural-Contribution`, `voice/` folder): plan, sentences,
   consent form, recording guide — public now, so the method is transparent before audio exists.
2. **Hugging Face:** new dataset repo (e.g. `nanghtikeaung/macci-burmese-voice`) with the
   audio + metadata in `datasets` audio format, dataset card stating licence per subset,
   speaker count, hours, and the consent basis. Link it from the parent MACCI dataset card.
3. **Zenodo:** versioned archive of each release with its own DOI, cross-linked
   (IsSupplementTo / IsPartOf) to the parent DOI 10.5281/zenodo.25744373, so the voice set
   is citable independently.
4. **Common Voice:** sentence bank contributed CC0 (§3); recordings also donated there once
   Burmese recording is active, if the speaker's licence choice allows (CC0 speakers only).

## 7. Proposal / outreach targets

Send only after the first audio release exists (a working dataset beats a promise), and only
with the creator's explicit approval per send:

- **Mozilla Common Voice** (commonvoice@mozilla.com): Burmese activation partnership —
  MACCI brings a CC0 cultural sentence bank, reviewers, and seed speakers; ask for current
  activation thresholds and Pontoon status.
- **Alibaba** (Qwen / CosyVoice / FunAudioLLM teams): Burmese is absent or weak in most
  multilingual TTS/ASR models; offer the consented cultural-vocabulary set as a reference
  corpus for Burmese support, with citation to the Zenodo DOI.
- Secondary, same template: other multilingual speech teams (e.g. Meta MMS / Seamless,
  Google USM, OpenAI Whisper community fine-tunes) once the DOI is live.

Each proposal: one page, problem (0 open hours), what MACCI provides (hours, sentences,
licence, consent basis), what is asked (activation help / model support / citation), links
to HF + Zenodo + GitHub. No partnership is claimed until one is agreed in writing.

## 8. Milestones

1. ✅ Sentence bank v1 (534) + consent form + recording guide (2026-12-30)
2. Creator records spk01 pilot: first 100 sentences → QC listen-through
3. Complete 534 (spk01) → metadata.csv → HF + Zenodo v1 release
4. Expand bank to 2,000 sentences; recruit 2–5 consented speakers (gender/age/regional mix)
5. Common Voice: Pontoon + sentence import + reviewers → activation push toward 5,000
6. Outreach proposals (Mozilla, Alibaba) with live DOI
