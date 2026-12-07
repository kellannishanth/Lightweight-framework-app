# Lightweight Bias Risk Assessment Framework

**MSc thesis, TU Dublin: A Human-Centred AI Risk Assessment for SMEs under the EU AI Act**
Supervisor: Dr. Sachin Sharma · Industry partner: CeADAR

🔗 **Live app:** https://kellannishanth.github.io/Lightweight-framework-app/

## The problem
The EU AI Act treats many AI hiring tools as high-risk. Small companies (SMEs) use these tools, but they often have no experts to check them for bias. My literature review found no framework that does all three of these things: checks for bias, links each step to the EU AI Act articles, and stays simple for non-technical staff.

## What I built
- A checklist of **24 questions in 5 phases**: System Identification, Data Governance and Bias Examination, Risk Management, Bias Mitigation, and Human Oversight
- Each question has a Yes/No-style answer, the matching EU AI Act article and an action step
- A **web app** that shows live progress, lists the actions still open, and creates a downloadable report
- The app is one HTML file with no server. **No data is sent to or stored on any server.**

| Questions | Summary and report |
|---|---|
| ![App questions](images/app-questions.png) | ![App summary](images/app-summary.png) |

## How I did it (Design Science Research)
1. **Literature review** to find the gap
2. **Bias analysis** on a public recruitment dataset, using simple counting and division (see the `analysis` folder)
3. **Framework design** with 28 questions
4. **Usability survey** with 31 participants
5. **Refinement** from 28 to 24 questions (two fairness checks removed, wording made clearer)
6. **Web app** hosted on GitHub Pages

## Key findings

**Bias check on the Utrecht Fairness Recruitment Dataset (4,000 candidates)**

| Check | Result |
|---|---|
| Gender, Disparate Impact Ratio | **0.780** (female 27.49% hired vs male 35.26%). This is below the 0.8 screening limit. |
| Age, Disparate Impact Ratio | 0.847 (not below 0.8) |
| Nationality, Disparate Impact Ratio | 0.969 (not below 0.8) |
| Degree level as a proxy | Strong link to hiring (χ² = 229.53, p < 0.001). Bachelor 20.5% hired, master 42.3%, PhD 45.3% |
| Sport as a proxy | Significant link (χ² = 55.34, p < 0.001) |
| Nationality as a proxy | No significant link (p = 0.885) |
| University grade and number of languages | Both correlate with hiring above the 0.1 flag level (r = 0.138 and r = 0.307) |

![Hire rate by gender](images/hire-rate-gender.png)

![Hire rate by degree level](images/hire-rate-degree.png)

**Usability survey (31 participants)**
- Mean completion time **12.4 minutes**. 25 of 30 people who gave a time finished in under 20 minutes.
- Most people did not know the EU AI Act (19 "not at all", 9 "a little", 3 "well").
- The data governance phase was the least clear. Only 52% rated it fully clear, against 71–81% for the other phases. I improved its wording.

![Survey clarity](images/survey-clarity.png)

## Bias analysis notebook
The notebook `analysis/bias_examination.ipynb` has the full analysis from step 2. It tests four fairness checks: Demographic Parity, Disparate Impact Ratio, Selection Rate by Subgroup and the Proxy Variable Check. After the survey, two were removed from the final framework. Demographic Parity repeats the Disparate Impact Ratio, and Selection Rate by Subgroup took too long for non-experts. The notebook keeps all four for transparency, with saved outputs, so you can read it on GitHub without running it.

To run it:
```bash
pip install -r analysis/requirements.txt
```
1. Download the dataset from [Kaggle](https://www.kaggle.com/datasets/ictinstitute/utrecht-fairness-recruitment-dataset).
2. Save the CSV file as `recruitmentdataset.csv` in the same folder as the notebook.
3. Open the notebook with `jupyter notebook`.

## Limits
- The dataset is **synthetic**, not real hiring records. The analysis shows that bias can be found with simple calculations. It does not describe any real hiring tool.
- A Disparate Impact Ratio below 0.8 is a warning sign, not proof of discrimination.
- Some groups are very small (for example, 83 candidates in the "other" gender group), so those results are noisy.
- The 31 survey participants were members of the public, not staff inside an SME.
- Equal Opportunity and Equalised Odds are not included, because they need model predictions and ground-truth labels that an SME does not have.
- The links to EU AI Act articles come from a literature review. A lawyer has not checked them. **This tool is not legal advice** and does not prove compliance.

## Tech
HTML · JavaScript · GitHub Pages · Python · Pandas · SciPy · Matplotlib · Seaborn · Chi-square testing

## Data
Utrecht Fairness Recruitment Dataset (ICT Institute, Kaggle, 2022). Check the licence on the dataset page. The data file is not stored in this repository.
