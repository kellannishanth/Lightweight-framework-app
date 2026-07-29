# -*- coding: utf-8 -*-
"""app.ipynb

Original file is located at
    https://colab.research.google.com/drive/13dDWa61L0QkUwS7nIurMKzHEH4P4lEdl
"""



import streamlit as st
st.set_page_config(
    page_title="Lightweight Bias Risk Assessment Framework",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.main { padding: 1rem 1rem 3rem 1rem; max-width: 780px; margin: 0 auto; }
.phase-card { border-radius: 10px; padding: 14px 18px; margin: 24px 0 10px 0; }
.phase-1 { background: #FFF7ED; border-left: 4px solid #EA580C; }
.phase-2 { background: #FFF7ED; border-left: 4px solid #EA580C; }
.phase-3 { background: #FFF7ED; border-left: 4px solid #EA580C; }
.phase-4 { background: #FFF7ED; border-left: 4px solid #EA580C; }
.phase-5 { background: #FFF7ED; border-left: 4px solid #EA580C; }
.phase-title { font-size: 1.05rem; font-weight: 700; color: #111827; margin: 0 0 4px 0; }
.phase-articles { font-size: 0.78rem; font-weight: 600; color: #6B7280; margin: 0 0 6px 0; letter-spacing: 0.02em; }
.phase-purpose { font-size: 0.85rem; color: #374151; margin: 0; line-height: 1.5; }
.q-card { background: #FFFFFF; border: 1px solid #E5E7EB; border-radius: 8px; padding: 14px 16px 10px 16px; margin-bottom: 6px; }
.q-number { font-size: 0.72rem; font-weight: 700; color: #9CA3AF; letter-spacing: 0.06em; text-transform: uppercase; margin-bottom: 4px; }
.q-text { font-size: 0.92rem; color: #111827; font-weight: 500; line-height: 1.5; margin-bottom: 8px; }
.q-article { display: inline-block; font-size: 0.72rem; font-weight: 600; color: #4F46E5; background: #EEF2FF; padding: 2px 8px; border-radius: 4px; }
.action-box { background: #FFFBEB; border: 1px solid #FCD34D; border-radius: 6px; padding: 10px 12px; font-size: 0.83rem; color: #92400E; line-height: 1.5; margin-top: 4px; margin-bottom: 8px; }
.action-label { font-weight: 700; margin-bottom: 2px; }
.summary-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 16px 0; }
.sum-card { border-radius: 8px; padding: 14px; text-align: center; }
.sum-yes  { background: #F0FDF4; border: 1px solid #86EFAC; }
.sum-no   { background: #FEF2F2; border: 1px solid #FCA5A5; }
.sum-open { background: #F9FAFB; border: 1px solid #E5E7EB; }
.sum-num  { font-size: 2rem; font-weight: 700; line-height: 1; }
.sum-yes .sum-num  { color: #16A34A; }
.sum-no .sum-num   { color: #DC2626; }
.sum-open .sum-num { color: #6B7280; }
.sum-label { font-size: 0.78rem; color: #6B7280; margin-top: 4px; font-weight: 500; }
.outstanding { background: #FEF2F2; border: 1px solid #FCA5A5; border-radius: 8px; padding: 14px 16px; margin-top: 10px; }
.outstanding-title { font-weight: 700; font-size: 0.88rem; color: #DC2626; margin-bottom: 8px; }
.outstanding-item { font-size: 0.83rem; color: #7F1D1D; padding: 4px 0; border-bottom: 1px solid #FECACA; line-height: 1.4; }
.outstanding-item:last-child { border-bottom: none; }
.all-done { background: #F0FDF4; border: 1px solid #86EFAC; border-radius: 8px; padding: 14px 16px; font-size: 0.88rem; color: #14532D; font-weight: 500; text-align: center; margin-top: 10px; }
.prog-wrap { background: #E5E7EB; border-radius: 99px; height: 6px; margin: 6px 0 2px 0; }
.prog-fill { height: 6px; border-radius: 99px; background: #4F46E5; }
.prog-label { font-size: 0.75rem; color: #6B7280; text-align: right; }
.phase4-notice { background: #FAF5FF; border: 1px dashed #C084FC; border-radius: 8px; padding: 12px 14px; font-size: 0.83rem; color: #6B21A8; margin-bottom: 12px; line-height: 1.5; }
.section-divider { border: none; border-top: 1px solid #F3F4F6; margin: 6px 0 10px 0; }
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }
</style>
""", unsafe_allow_html=True)

PHASES = [
    {
        "name": "Phase 1 — System Identification",
        "color": "phase-1",
        "articles": "Articles: 4 · 6 · 11 · 13 · 26(1) · 26(7) · 26(11)",
        "purpose": "Before bias assessment can begin, the SME must identify the AI tool, confirm its legal classification, and ensure all affected parties are informed. High-risk classification is governed by Article 6 and Annex III, Point 4(a).",
        "questions": [
            {"id":"1.1","q":"Have you identified the name, version, and supplier of the AI hiring tool in writing?","article":"Art. 26(1)","action":"Record the tool name, version, and supplier in your compliance record before proceeding."},
            {"id":"1.2","q":"Has the supplier confirmed in writing that this tool is classified as high-risk under Annex III, Point 4(a) of the EU AI Act?","article":"Art. 6, Annex III(4)(a)","action":"Request written confirmation from the supplier. If the supplier cannot confirm, treat the tool as high-risk by default and proceed."},
            {"id":"1.3","q":"Do you have the supplier's technical documentation or a written explanation of how the tool makes hiring decisions?","article":"Art. 11, 13","action":"Request the documentation or a plain-language explanation from the supplier. Record the date of the request."},
            {"id":"1.4","q":"Have all staff who operate or oversee the AI hiring tool received basic training on how it works and what algorithmic bias means?","article":"Art. 4","action":"Provide a written one-page briefing covering what the tool does, what protected characteristics are, and what to do if a biased output is suspected. Document that training occurred."},
            {"id":"1.5","q":"Are job applicants informed that an AI system is being used to assess their application before or at the point of application?","article":"Art. 13, 26(11)","action":"Add a clear disclosure statement to your job advertisement or application form specifying that an AI system is used in the selection process."},
            {"id":"1.6","q":"Have workers and their representatives been notified in writing that an AI system is being used in hiring decisions, before its first use?","article":"Art. 26(7)","action":"Issue a written notice to all employees and, where applicable, worker representatives, before the tool is first used in any hiring decision."},
        ]
    },
    {
        "name": "Phase 2 — Data Governance and Bias Examination",
        "color": "phase-2",
        "articles": "Articles: 10 · 10(5) · 26(4)",
        "purpose": "Operationalise Article 10 into deployer-executable fairness metrics on existing hiring outcome data, without needing access to the provider's training data or building a machine learning model. Four metrics are applied: Demographic Parity, Disparate Impact Ratio, Selection Rate by Subgroup, and Proxy Variable Check.",
        "questions": [
            {"id":"2.1","q":"Do you know what data the AI tool was trained on — for example, historical CVs, past hiring decisions, or psychometric test results?","article":"Art. 10, 26(4)","action":"Request a written description of the training data from the supplier. If the supplier refuses, document the refusal as a high-severity risk in Phase 3."},
            {"id":"2.2","q":"Has the training data been checked to confirm it includes a representative sample of candidates from different genders, age groups, and nationalities?","article":"Art. 10(5)","action":"Request a demographic breakdown of the training data from the supplier. If data is skewed toward one demographic group, document this as a bias risk in Phase 3."},
            {"id":"2.3","q":"Has the tool been checked to confirm that male and female candidates are approved at approximately equal rates? (Demographic Parity)","article":"Art. 10(5)","action":"Calculate the hire rate for male and female candidates separately. If rates differ by more than 5 percentage points, record a demographic parity violation and proceed to Phase 4."},
            {"id":"2.4","q":"Has the disparate impact ratio been calculated for gender and age groups? (Hire rate of lower-rate group divided by hire rate of higher-rate group. Below 0.8 = potential discrimination.)","article":"Art. 10(5)","action":"Calculate the ratio. If below 0.8 for any group, immediately proceed to Phase 4. Document the result."},
            {"id":"2.5","q":"Has the tool been checked for differences in selection rates across multiple demographic groups simultaneously — gender, age bracket, and nationality? (Selection Rate by Subgroup)","article":"Art. 10(5)","action":"Divide candidates into subgroups by gender, age, and nationality. Calculate the hire rate per subgroup. Document any group more than 10 percentage points below the highest-performing group."},
            {"id":"2.6","q":"Have you checked whether non-protected features — such as nationality, university name, residential postcode, or sporting activity — correlate significantly with hiring outcomes? (Proxy Variable Check)","article":"Art. 10(5)","action":"For each non-protected feature, check whether candidates with different values are hired at substantially different rates. If yes, document as a potential proxy variable and escalate to Phase 3."},
            {"id":"2.7","q":"Has the supplier confirmed that the tool does not use identified proxy variables as primary decision factors, or provided an explanation of how they are handled?","article":"Art. 10, 13","action":"Contact the supplier with a list of proxy variables from Q2.6. Request a written explanation. If the supplier cannot respond, document as a high-severity risk in Phase 3."},
        ]
    },
    {
        "name": "Phase 3 — Risk Management",
        "color": "phase-3",
        "articles": "Articles: 9 · 9(2) · 26(5)",
        "purpose": "Translate provider-facing Article 9 into a deployer-side risk register, anchored in the Article 26(5) monitoring and incident-reporting duty. The bias findings from Phase 2 are the primary evidence base for this register.",
        "questions": [
            {"id":"3.1","q":"Have you created a written risk register listing all risks associated with the hiring AI tool, including bias risks from Phase 2, inaccuracy risks, and data security risks?","article":"Art. 9, 26(5)","action":"Create a risk register with columns for: risk description, likelihood (low/medium/high), potential impact on candidates, control measure, and responsible person."},
            {"id":"3.2","q":"Is each risk in the register assigned a specific control measure and a named person responsible for implementing it?","article":"Art. 9, 26(5)","action":"For each risk, assign at least one control measure and write the name and job title of the responsible person."},
            {"id":"3.3","q":"Is the risk register reviewed and updated at least once per hiring cycle or every six months, whichever is more frequent?","article":"Art. 9(2), 26(5)","action":"Set a calendar reminder for the next review date. Record the date of each review and the outcome in the register."},
            {"id":"3.4","q":"Does the risk register include a specific entry for each bias finding from Phase 2, with a severity rating and a mitigation measure linked to Phase 4?","article":"Art. 9, 26(5)","action":"Add an entry for every Phase 2 bias finding. Rate each as low, medium, or high severity. For medium or high ratings, link directly to the Phase 4 mitigation step."},
            {"id":"3.5","q":"Do you have a written procedure for reporting a serious incident — for example, systematic rejection of a protected group — to the supplier and, if unresolved, to the national competent authority?","article":"Art. 26(5)","action":"Write a one-paragraph escalation procedure stating: what counts as a serious incident, who reports it, the timeframe, and which national authority to contact."},
        ]
    },
    {
        "name": "Phase 4 — Bias Mitigation",
        "color": "phase-4",
        "articles": "Articles: 9 · 10 · 26(5) · 26(6)",
        "purpose": "Triggered only when Phase 2 detects a bias violation. If Phase 2 found no violations, skip this phase but document that it was skipped with supporting metric evidence.",
        "questions": [
            {"id":"4.1","q":"Has the supplier been formally notified in writing of the Phase 2 bias findings, with a request to investigate and propose a remediation plan?","article":"Art. 10, 26(5)","action":"Send a written communication to the supplier summarising the Phase 2 findings. Request a response within 30 days."},
            {"id":"4.2","q":"If the supplier has confirmed the bias, has a reweighting adjustment been applied to the training data to reduce the underrepresentation of disadvantaged groups?","article":"Art. 10","action":"Work with the supplier to apply reweighting. If the supplier is unable or unwilling, document the refusal and consider suspending use of the tool pending resolution."},
            {"id":"4.3","q":"After mitigation, have the Phase 2 fairness metrics been recalculated to confirm that bias has been reduced?","article":"Art. 9, 10","action":"Repeat all Phase 2 calculations. Record pre- and post-mitigation values side by side. If disparity remains above the 0.8 threshold, escalate to the supplier again."},
            {"id":"4.4","q":"Has all mitigation activity been documented — what was done, by whom, on what date, and what the metric values were before and after?","article":"Art. 26(5), 26(6)","action":"Create a mitigation log with entries recording: action taken, responsible party, date, and fairness metric values before and after."},
        ]
    },
    {
        "name": "Phase 5 — Human Oversight",
        "color": "phase-5",
        "articles": "Articles: 4 · 9(2) · 14 · 26(2) · 26(5) · 26(6)",
        "purpose": "Assign a named oversight person, establish override authority, and monitor continuously. This phase is ongoing for as long as the AI tool is in use. Article 26(5) covers ongoing monitoring; Article 26(6) covers the six-month log-retention duty.",
        "questions": [
            {"id":"5.1","q":"Is a named individual assigned as the human oversight person responsible for reviewing all AI-generated hiring recommendations before they are acted upon?","article":"Art. 14, 26(2)","action":"Designate a named person by name and job title in writing. Record this in your internal hiring procedure."},
            {"id":"5.2","q":"Can the designated human oversight person override the AI tool's recommendation at any stage, without requiring approval from the AI system or the supplier?","article":"Art. 14","action":"Confirm in writing that the oversight person has override authority. Document this in the internal hiring procedure."},
            {"id":"5.3","q":"Is a written log maintained of every hiring decision in which the human reviewer overrides or modifies the AI tool's recommendation, including the reason for the override?","article":"Art. 14, 26(5), 26(6)","action":"Create an override log with columns for: date, candidate reference, AI recommendation, human decision, and reason for override."},
            {"id":"5.4","q":"Is the human oversight person reviewing a random sample of AI-approved decisions — not just overrides — to check for systematic bias in candidates the AI has accepted?","article":"Art. 14, 26(5)","action":"Establish a procedure for reviewing at least 10% of AI-approved decisions per hiring cycle. Document the outcomes of these spot checks."},
            {"id":"5.5","q":"Are the Phase 2 fairness metrics recalculated at least every six months, or after any significant change to the tool, its training data, or the types of roles being recruited?","article":"Art. 9(2), 14, 26(5)","action":"Set a calendar reminder for the next scheduled Phase 2 review. A significant change includes a new tool version or a change in role types."},
            {"id":"5.6","q":"Is a copy of this completed checklist, risk register, mitigation log, and override log retained for at least six months and available to the national competent authority on request?","article":"Art. 26(6), 9","action":"Store all framework documents in a designated shared location. Ensure the oversight person can produce them within 48 hours if requested."},
        ]
    },
]

if "answers" not in st.session_state:
    st.session_state.answers = {}

def ans_key(phase_idx, q_id):
    return f"p{phase_idx}_{q_id}"

# Header
st.markdown("## Lightweight Bias Risk Assessment Framework")
st.markdown(
    "**For SMEs deploying AI in hiring — EU AI Act Compliance**  \n"
    "Work through each phase in order. Select **Yes** or **No** for every question. "
    "If the answer is No, complete the required action before moving on. "
    "Keep this completed checklist as your compliance evidence."
)

total_q  = sum(len(p["questions"]) for p in PHASES)
answered = sum(1 for v in st.session_state.answers.values() if v in ["Yes","No"])
pct      = int((answered / total_q) * 100) if total_q else 0

st.markdown(
    f'<div class="prog-wrap"><div class="prog-fill" style="width:{pct}%"></div></div>'
    f'<div class="prog-label">{answered} of {total_q} questions answered</div>',
    unsafe_allow_html=True
)
st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

outstanding_items = []

for i, phase in enumerate(PHASES):
    st.markdown(
        f'<div class="phase-card {phase["color"]}">'
        f'<div class="phase-title">{phase["name"]}</div>'
        f'<div class="phase-articles">{phase["articles"]}</div>'
        f'<div class="phase-purpose">{phase["purpose"]}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

    if i == 3:
        st.markdown(
            '<div class="phase4-notice">'
            '<strong>Conditional phase.</strong> Complete this phase only if Phase 2 detected a bias violation '
            '(disparate impact ratio below 0.8 or a statistically significant demographic parity violation). '
            'If Phase 2 found no violations, select Yes for all questions and note '
            '"Phase skipped — no violation detected" in your compliance record.'
            '</div>',
            unsafe_allow_html=True
        )

    for q in phase["questions"]:
        key    = ans_key(i, q["id"])
        answer = st.session_state.answers.get(key, "Select")


        st.markdown(
            f'<div class="q-card">'
            f'<div class="q-number">Question {q["id"]}</div>'
            f'<div class="q-text">{q["q"]}</div>'
            f'<div class="q-article">{q["article"]}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns([3, 1])
        with col2:
            new_answer = st.selectbox(
                label=f"q{q['id']}",
                options=["Select", "Yes", "No"],
                index=["Select","Yes","No"].index(answer),
                key=key,
                label_visibility="collapsed"
            )
            st.session_state.answers[key] = new_answer

        if new_answer == "No":
           st.warning(f"**Action required:** {q['action']}")
           outstanding_items.append(f"Q{q['id']} — {q['q'][:80]}{'...' if len(q['q'])>80 else ''}")

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

# Summary
st.markdown("### Compliance Summary")
st.markdown(
    "The summary shows your current assessment status across all 28 questions. "
    "All questions must be answered Yes before this assessment is complete. "
    "Any No answer requires the corresponding action to be completed and documented before resubmitting."
)

all_yes  = sum(1 for v in st.session_state.answers.values() if v == "Yes")
all_no   = sum(1 for v in st.session_state.answers.values() if v == "No")
all_open = total_q - all_yes - all_no

st.markdown(
    f'<div class="summary-grid">'
    f'<div class="sum-card sum-yes"><div class="sum-num">{all_yes}</div><div class="sum-label">Compliant</div></div>'
    f'<div class="sum-card sum-no"><div class="sum-num">{all_no}</div><div class="sum-label">Action required</div></div>'
    f'<div class="sum-card sum-open"><div class="sum-num">{all_open}</div><div class="sum-label">Not answered</div></div>'
    f'</div>',
    unsafe_allow_html=True
)

if all_no > 0:
    items_html = "".join(
        f'<div class="outstanding-item">No — {item}</div>'
        for item in outstanding_items
    )
    st.markdown(
        f'<div class="outstanding">'
        f'<div class="outstanding-title">Outstanding actions — complete these before closing the assessment</div>'
        f'{items_html}'
        f'</div>',
        unsafe_allow_html=True
    )
elif all_open > 0:
    st.info(f"{all_open} question(s) not yet answered. Complete all questions to finish the assessment.")

# ── Download section
st.markdown("---")

from datetime import datetime

# Determine document type
all_complete = (all_yes == total_q)

if all_complete:
    st.success("All 28 questions answered Yes. Your assessment is complete.")
    doc_type  = "Completion Confirmation"
    doc_label = "Download Completion Confirmation"
    doc_note  = (
        "This document is your compliance evidence record under Article 26(5). "
        "Store it securely for at least six months."
    )
else:
    st.warning(
        f"Assessment not yet complete — {all_yes} of {total_q} questions answered Yes. "
        f"You can download a progress report now, but it is not a compliance evidence document."
    )
    doc_type  = "Progress Report (Incomplete)"
    doc_label = "Download Progress Report"
    doc_note  = (
        "This is a progress report only. It is not compliance evidence under Article 26(5). "
        "Complete all outstanding actions and answer all questions Yes to obtain the completion confirmation."
    )

st.markdown(f"#### {doc_label}")
st.markdown(
    "Enter your organisation name below. It will appear on the document only. "
    "It is not saved or stored anywhere."
)

sme_name = st.text_input(
    label="Organisation name",
    placeholder="e.g. GreenLeaf Retail Ltd",
    max_chars=100
)

if sme_name.strip():
    now = datetime.now().strftime("%d %B %Y, %H:%M")

    lines = []
    lines.append("=" * 70)
    lines.append("LIGHTWEIGHT BIAS RISK ASSESSMENT FRAMEWORK")
    lines.append(doc_type.upper())
    lines.append("=" * 70)
    lines.append(f"Organisation      : {sme_name.strip()}")
    lines.append(f"Date              : {now}")
    lines.append(f"Total questions   : {total_q}")
    lines.append(f"Compliant (Yes)   : {all_yes}")
    lines.append(f"Action required   : {all_no}")
    lines.append(f"Not answered      : {all_open}")
    lines.append("")

    if all_complete:
        lines.append(
            "This document confirms that the above-named organisation has "
            "completed all 28 questions of the Lightweight Bias Risk Assessment "
            "Framework and answered Yes to each item. This record serves as "
            "compliance evidence under Article 26(5) of Regulation (EU) "
            "2024/1689 (EU AI Act)."
        )
    else:
        lines.append(
            "This document is a progress report only. The above-named organisation "
            "has not yet completed all 28 questions of the Lightweight Bias Risk "
            "Assessment Framework. This document does not constitute compliance "
            "evidence under Article 26(5) of Regulation (EU) 2024/1689 (EU AI Act). "
            "Complete all outstanding actions and answer all questions Yes to obtain "
            "the completion confirmation."
        )

    lines.append("")
    lines.append("-" * 70)
    lines.append("CHECKLIST RESPONSES")
    lines.append("-" * 70)
    lines.append("")

    for i, phase in enumerate(PHASES):
        lines.append(phase["name"].upper())
        lines.append(phase["articles"])
        lines.append("")
        for q in phase["questions"]:
            key    = ans_key(i, q["id"])
            answer = st.session_state.answers.get(key, "Not answered")
            if answer == "Select":
                answer = "Not answered"
            status = "Yes" if answer == "Yes" else ("No" if answer == "No" else "Not answered")
            lines.append(f"  Q{q['id']}  [{status}]  {q['q']}")
            lines.append(f"            Article : {q['article']}")
            if answer == "No":
                lines.append(f"            Action  : {q['action']}")
            lines.append("")
        lines.append("")

    lines.append("=" * 70)
    lines.append("LEGAL NOTICE")
    lines.append("=" * 70)
    lines.append(
        "This framework provides the minimum viable compliance pathway for "
        "SME deployers under Articles 4, 6, 9, 10, 11, 13, 14, and 26 of "
        "Regulation (EU) 2024/1689 (EU AI Act). It does not replace legal "
        "advice and does not constitute a formal conformity assessment. "
        "Retain this document for at least six months as required by "
        "Article 26(6) of the EU AI Act."
    )
    lines.append("=" * 70)
    lines.append("")
    lines.append(
        "No personal data was collected or stored during this assessment. "
        "The organisation name above was used solely to generate this document."
    )

    report_text = "\n".join(lines)
    safe_name   = sme_name.strip().replace(" ", "_").replace("/", "-")
    file_type   = "confirmation" if all_complete else "progress"

    st.download_button(
        label=doc_label,
        data=report_text,
        file_name=f"bias_framework_{file_type}_{safe_name}_{datetime.now().strftime('%Y%m%d')}.txt",
        mime="text/plain"
    )

    st.caption(doc_note)

else:
    st.info("Enter your organisation name above to enable the download.")

st.markdown("---")
st.caption(
    "This framework provides the minimum viable compliance pathway for SME deployers under "
    "Articles 4, 6, 9, 10, 11, 13, 14, and 26 of Regulation (EU) 2024/1689 (EU AI Act). "
    "It does not replace legal advice and does not constitute a formal conformity assessment."
)