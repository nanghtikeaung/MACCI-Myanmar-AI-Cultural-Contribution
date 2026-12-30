# MACCI Burmese Voice — Recording Guide (Creator)

For Nang Htike Aung (spk01) recording the 534 sentences in `sentences.csv`.
Goal: clean, consistent, TTS-quality audio with just a phone. Read `VOICE_PLAN.md` §4–5
for specs and consent; sign your own consent form first (CC0 recommended).

## 1. Phone setup

- Use the phone's built-in voice recorder or any app that records **WAV** (not MP3/M4A).
  If the app only offers compressed formats, pick the highest quality and note it — but
  WAV is strongly preferred for the master.
- Settings: **48 kHz, mono, 16-bit or 24-bit WAV**. Turn off noise suppression / voice
  enhancement / "AI clear voice" if the app exposes those toggles — they distort the voice
  for TTS training. Airplane mode on, notifications off.
- Phone on a stack of books or a small tripod at mouth height, **15–20 cm** from your mouth,
  slightly to the side (not directly in front) so breath pops don't hit the mic.
  Same position every session — mark the spot with tape.
- Optional but helpful: wired earphones with mic are *worse* than the phone mic at close
  range; a cheap USB/lavalier mic is better than both. Don't buy anything for the pilot.

## 2. Room

- Quietest room, soft furnishings: bedroom with curtains/bedding beats a bare office.
  Recording inside a wardrobe full of clothes is a classic free "studio".
- Fan, AC, TV, fridge hum off or door closed against them. Record late evening if the
  street is noisy.
- **Room-tone test:** record 10 seconds of silence and listen back on headphones. If you
  hear hum, traffic, or echo, fix the room before recording sentences.

## 3. Session workflow

1. Warm up: read 5 sentences aloud (not recorded) so your voice settles.
2. Record in ID order, **one file per sentence** if the app allows quick stop/start;
   otherwise record one file per batch of 10 with 2 seconds of silence between sentences
   and note the batch range — files will be split later. One-file-per-sentence is cleaner.
3. Before each sentence: breathe, read it silently once, then speak it **naturally** —
   clear but not slow-motion, same energy as talking to a friend. Leave ~0.5 s silence
   before and after speaking.
4. Mistake, cough, stumble, wrong word → stop, delete, re-record that sentence. Never
   patch mid-sentence.
5. **100–150 sentences per session** (~30–45 min), water nearby, stop if your voice tires.
   534 sentences ≈ 4–5 sessions. Try to record at the same time of day for consistency.
6. After each session, listen back to 5 random files on headphones: check volume is
   consistent, no clipping (harsh distortion on loud syllables), no background noise.

## 4. File naming & handover

- Name files by sentence ID: `MACCI-V-0001.wav`, `MACCI-V-0002.wav`, …
  (batch files: `MACCI-V-0001_0010.wav`).
- Put them in `voice/audio/spk01/` (create the folder; keep the phone originals as backup
  until the dataset is published).
- Note per session: date, sentence range, any re-recorded IDs, room/mic changes.
  A one-line note in `voice/audio/spk01/sessions.txt` is enough.
- Muse will then QC (levels, silence, clipping, duration), build `metadata.csv`, and
  prepare the Hugging Face / Zenodo release. Do not rename IDs or renumber sentences —
  IDs are permanent.

## 5. Quality checklist (per session)

- [ ] WAV, 48 kHz, mono; enhancements off; airplane mode on
- [ ] Room-tone test passed (no hum/traffic/echo)
- [ ] Mic distance/position same as last session
- [ ] Every sentence read exactly as written (no added/changed words)
- [ ] Mistakes re-recorded, not patched
- [ ] Spot-check 5 files on headphones
- [ ] Files named by ID, copied to `voice/audio/spk01/`, session note written
