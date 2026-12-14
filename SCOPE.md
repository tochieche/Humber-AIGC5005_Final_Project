# Scope: Capstone Feasibility Prototype for CodeFounder AI

## Team
Tochukwu Adaobi Okafor /n
Ugochi Igwegbe /n
Maninder Singh Virdi /n


## Problem and user
A small restaurant manager needs timely first responses to customer questions and booking requests, without interrupting service. Staff manually check messages and take reservations. The prototype routes English messages to a safe next action, rather than attempting an autonomous front desk.

## Decision it supports
Route to reservation confirmation, management, FAQ reply or staff handoff. Wrong routing wastes time and may mislead guests; never confirm a reservation automatically.

## Task and target
13-class text classification: 12 published CLINC150 intents plus publisher-labelled out-of-scope (OOS). Target is annotation, not a real booking outcome.

## Data
Public CLINC150 (original CC BY 3.0), 23,700 rows loaded; 3,000 selected, 1,300 train/340 val/1,360 test. 

## Success
Validation macro F1 must exceed majority and Naive Bayes baselines; worth continuing if selected-model benchmark macro F1 ≥0.70 and CPU prediction <5 s. Not feasible if it cannot outperform simple rules or requires autonomous unsafe actions. OOS and errors matter more than accuracy alone.

## Deployment
Marker runs Gradio locally (no member HF Space account supplied); local website dashboard optionally adds browser audio. No external services required.

## Risks
| Risk | Fallback |
|---|---|
| Out-of-scope false confidence | Abstention + human handoff |
| Crowdsourced English domain mismatch | Collect approved anonymized local evaluation set |
| Overbooking/race | Transaction + explicit confirmation |
| Unsupported browser microphone | Typed voice transcript |

## Out of scope
Real telephony, autonomous publishing/email, payments, live CRM/calendar, customer dataset, multilingual or multi-turn slot extraction.

## Capstone link
(https://codefounder.ai/)
