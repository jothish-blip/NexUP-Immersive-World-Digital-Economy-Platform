# Consent, Privacy, Recruitment, Anonymization & Coding Protocol

**Status:** Protocol ready for future legal/ethics review prior to any fieldwork. **No participant data collected in Phase 04.**  
[Research Plan](primary-customer-research-plan.md) · [Interview Guide](remote-customer-interview-guide.md) · [Survey Instruments](customer-survey-instruments.md)

---

## 1. Non-Leading Recruitment Templates (Ready — Do NOT Send)

**Consumer/Worker template (channel-neutral):**
> "We are conducting an independent 30–40 minute remote research study on how people currently handle [everyday shopping / remote learning / remote work / group events] and what frustrates them about existing apps. This is **not** a sales call and we are **not** promoting any product. Participation is completely voluntary; you may skip any question or stop at any time. [Insert approved honorarium] is paid for your time regardless of whether your opinions are positive or negative. [Insert privacy notice link & contact]."

**Business/Institutional template:**
> "We are researching how organizations evaluate digital tools for [customer support / product demonstration / practical training / remote collaboration], including why teams **reject or stop using** new software. No product pitch will occur. Findings are anonymized so neither your name nor company is identified in published notes."

*Forbidden recruitment phrasing:* "Help us build the future metaverse," "Exciting immersive startup," "Early adopters wanted for NexUP."

## 2. Informed Consent & Privacy Notice Elements

Every participant must receive plain-language notice (in their chosen language, readable at Grade 6–8 level) covering:
- Who is running the study, purpose (early-stage exploratory research), and expected duration.
- What data is collected (**minimum necessary**: role band, broad region/tier, device class, task notes; NO government IDs, bank passwords, exact home addresses, or private messages).
- Recording policy: **opt-in separate checkbox** for audio/video recording; declining recording does **not** disqualify participation (written notes used instead).
- Legal compliance checkpoint (before launch): **India DPDP Act 2023** (notice, verifiable consent, withdrawal), **GDPR/UK GDPR** (lawful basis, data subject rights), local ethics rules for vulnerable groups or minors (**no under-18 interviews without formal ethics approval + verifiable parental/guardian consent**).
- Storage & access: encrypted storage separate from public Git repository; key-link table destroyed after retention window.
- **Data retention:** Raw recordings deleted within 30 days after transcription/QC; anonymized transcripts/coded tables retained max 24 months (or deleted immediately on withdrawal request prior to publication aggregation).
- **Withdrawal procedure:** One-click email/message withdrawal with **zero penalty** and **full honorarium retained** for time already spent; data deleted unless already irreversibly aggregated.

## 3. Anonymization & De-Identification Rules

- Assign random study IDs (e.g., `P-IND-T2-014`); keep contact-to-ID map offline/encrypted and separate from research notes.
- Strip names, usernames, phone numbers, exact employers (replace with sector + size band, e.g., "Mid-size apparel retailer, 50–200 staff"), rare job titles, and identifiable school/village names.
- Never commit personal contact details, voice files, or raw unredacted transcripts to Git.

## 4. Observation & Research Note Template

```text
Session ID: [e.g., P-IND-T2-014]   Date: [YYYY-MM-DD]   Interviewer: [ID]
Cohort / Stratum: [...]   Device / Connectivity / Language: [...]
Recording Consent: [Yes/No]   Comp Paid: [Yes/No, independent of sentiment]
1. Last concrete incident described (date, stakes, cost, minutes lost):
2. Existing workaround & tools currently paid for:
3. Buying/decision authority (who pays, who approves, who can veto):
4. Abandonment / refusal evidence (actual past stop, not hypothetical):
5. Observed contradiction between stated opinion and past behaviour:
6. Strongest non-immersive alternative mentioned:
7. Preliminary evidence level (D0-D4 max; note if hypothetical only):
8. Interviewer bias / leading-question self-audit flag:
```

## 5. Response Coding Methodology

1. **Dual-layer coding:** First-cycle *descriptive/behavioural* codes (e.g., `WORKAROUND_WHATSAPP`, `BARRIER_STORAGE`, `CHURN_EMPTY_ROOM`, `REFUSAL_IT_SECURITY`, `BUDGET_NONE`), followed by second-cycle *pattern/counterevidence* themes linked to D0–D4 and H1–H10.
2. **Inter-coder reliability:** On ≥20% of transcripts, a second reviewer independently codes without seeing first coder's tags; resolve disagreements explicitly and report simple agreement / Cohen's κ where team size allows.
3. **Negative-case mandatory tracking:** Every theme table must count both **supporting** and **contradictory / null** participants (e.g., "7/14 described problem; 5/14 satisfied with current tool; 2/14 ambiguous").
4. **Separate quotes from paraphrases:** Verify exact verbatim quotes against audio before citing; otherwise mark `[paraphrase]`.

## 6. Researcher Bias Controls

- **Blinding sequence:** Do not reveal founder vision until Part 1 (past behaviour) is fully recorded.
- **Confirmation-bias quota:** At least 25–30% of each wave must actively target **non-users, rejectors, or churned users**.
- **Self-audit log:** After every 5 interviews, flag and rewrite any question where >20% of participants give polite, vague agreement ("sounds cool", "maybe I'd try it") instead of past-behaviour specifics.
- **No cherry-picking:** Pre-register decision gates before reading final synthesis.
