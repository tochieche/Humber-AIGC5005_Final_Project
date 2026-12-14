# Model card — 20261214T024501Z-285f7993
## Intended use
Local English-language restaurant intent routing with explicit customer confirmation and staff handoff.
## Model
logistic, seed 42, confidence threshold 0.4.
## Data
CLINC150 public crowdsourced stand-in, 1300 train / 340 validation / 1360 test; 12 intents and OOS.
Training SHA-256: d5018d68afd00d42ae196bdbc2f43c63125ef981bcc396c1022f9462122c40a2.
## Results
Test macro F1 0.8468; accuracy 0.9110; latency 0.001679 s.
## Limits
Test is OOS-heavy; earlier checkpoint looked at the published test benchmark before final comparison, so final score is not an untouched external estimate. No real deployment data, no multilingual/slot extraction, no autonomous sends.
