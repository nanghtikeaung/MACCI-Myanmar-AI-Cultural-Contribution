# MACCI Community Submission Pipeline
Creator/curator: Nang Htike Aung (ORCID 0009-0006-4711-4533)

Live form: https://docs.google.com/forms/d/e/1FAIpQLSfTyjxCFT4gwqsHGSoGKJg8S2HFonl_JjW0KmSUyKrClSUx4w/viewform
Form ID: 1l3ybRH77l91NM6G71BmW9-thHzL3gN9VXAGOXMzEiS0 (owner nanghtikeaung@gmail.com, file upload enabled)

## Weekly flow (cron macci-form-submissions-weekly)
1. Read new responses (Forms API if connector account has permission; else browser signed in as owner / response Sheet+Drive folder). Watermark last response id/time in state.json; never reprocess.
2. Status REVIEW_REQUIRED. QC: own-photo consent all ticked, licence choice recorded (plain choice -> CC BY / CC BY-NC note / ask-first = hold, do not publish ask-first or NC into main CC dataset without founder decision), no child-main, faces agreed, no private details/watermark/downloaded image, Myanmar cultural relevance, quality, SHA-256 dedupe vs Main.
3. Privacy: contact phone/email never published; strip EXIF/GPS before publish.
4. Founder Nang Htike Aung approves batch. Only then assign MACCI ID, contributor credit = submitter name, source="Community submission via MACCI form", integrate Main+subset, update HF/GitHub/landing/Kaggle/ModelScope counts.
5. Acknowledgement: add to contributors registry + public acknowledgement page (name, count, category, date; no contact), send thank-you (email if provided) with dataset link + their credit line.
6. Rejected: reason logged, file deleted after notice, no public listing.

## Blocker 2026-12-31
Forms connector account returns 403 for this form (owner is nanghtikeaung@gmail.com, connector is a different Google account). Fix: owner shares form (editor) + response Drive folder with connector account, or weekly run uses browser as owner. Until then pipeline is ready but automated response reading is blocked.
