# Data card: Capstone Feasibility Prototype for CodeFounder AI

## Source and licence
Larson et al. (2019), *An Evaluation Dataset for Intent Classification and Out-of-Scope Prediction*.
[Original repository](https://github.com/clinc/oos-eval), [direct JSON](https://raw.githubusercontent.com/clinc/oos-eval/master/data/data_full.json), [UCI listing](https://archive.ics.uci.edu/dataset/570/clinc150), DOI 10.24432/C5MP58.
The original repository's LICENSE is CC BY 3.0 Unported; the UCI catalog lists CC BY 4.0. We downloaded the original repository's JSON, retain its original licence in data/LICENSE and attribute the authors. [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Reproducible loader: python -m chat_agent.fetch_data, which checks the SHA-256 after download or local read.

## Kind of data
Public stand-in, crowdsourced English single-intent utterances; not sponsor data or observed reservations. Labels were supplied by dataset creators using seeded scenarios and paraphrases. Booking simulator records are invented at demo time, never training examples.

## Size and columns
23,700 utterances in the original file; 3,000 used in selected task (1,300 train, 340 validation, 1,360 test).
12 in-domain intents, 100/20/30 each; OOS has 100/100/1,000. Text pairs have two fields; split name is JSON metadata.

| Column | Meaning | Known at prediction time? | Used? | Reason if not used |
|---|---|---|---|---|
| utterance | English example query | Yes | Feature | n-grams only |
| intent | Publisher-assigned label | No | Target only | Would leak answer if feature |
| split | Publisher-defined partition | No | Partition only | Not predictive information |

## Label
Intent is one of the selected labels: accept_reservations, cancel_reservation, confirm_reservation, restaurant_reservation,
restaurant_suggestion, restaurant_reviews, how_busy, schedule_meeting, meeting_schedule, greeting, goodbye, thank_you,
or oos. OOS comes from original OOS splits; other 138 original in-domain labels are excluded rather than relabelled.
Crowdsourced labels are useful but do not guarantee agreement with local business intent definitions.

## Quality
All raw pairs validated as nonempty strings with two fields. No missing fields per validation. The original publisher splits are retained.
Exact normalized overlap: train/validation = 1, train/test = 0, validation/test = 0. Potential semantic duplicates not audited.
Equal training support per selected class; test is deliberately OOS-heavy (1,000/1,360). No numeric outliers; varied utterance length and vocabulary.
Longer or multi-intent live messages may behave differently. See reports/final.json (integrated), models/metrics.json (T checkpoint).

## Bias and privacy
English-only crowdsourced single intents; not representative of multilingual, accents, informal local speech, multi-turn booking or actual business demand.
Some prompts use example names and restaurant names; no real customer/contact or sponsor data was collected. No sensitive profile features are used.
Do not enter real customer information. Actual microphone recognition may be handled by the browser vendor; type for offline use.

## Fingerprint
Raw downloaded file SHA-256: 36923c3705a59e08fe9c3883d8bc2dd966ef93e22cb78ac41171782a698d56e0.
Training subset SHA-256 (UTF-8 JSON list of pairs, preserve order, separators comma/colon, ensure_ascii=False):
d5018d68afd00d42ae196bdbc2f43c63125ef981bcc396c1022f9462122c40a2.
The run log and registry metadata independently record these values.

## Confidentiality statement
No credentials, sponsor files, actual calls or employee records. 
