# Workforce and geography evidence

New sources retrieved 2026-12-21. Review recorded against the program's 14 December 2026 baseline. WDI metadata includes later updates. Treat downloaded files as a separate revision, with no claim that those values were available by the baseline. Original publishers are independent of NexUP. None measured NexUP outcomes.

- [ILO, ISCO-08 volume I, 2012](https://webapps.ilo.org/ilostat-files/ISCO/newdocs-08-2021/ISCO-08/ISCO-08%20EN%20Vol%201.pdf) provides global occupational definitions. OX lists PDF page locators and paraphrased duty tests. High confidence in codes, lower in proposed roles. US compensation comparisons trace to BL entries in the [source register](../23-datasets/source-evidence-register.csv). No formal US-to-ISCO concordance assumed.
- [MoSPI, ASUSE 2023–24](https://www.mospi.gov.in/sites/default/files/publication_reports/ASUSE_2023_24_Full_Report-L.pdf), statement 16. Internet for entrepreneurial purposes over 365 days in India's surveyed unincorporated non-agricultural sector. [MoSPI, CMS Telecom 2025](https://www.mospi.gov.in/sites/default/files/publication_reports/CMST_report_m.pdf), table 5, rural female ages 15–24. Official national sample surveys. Confidence is higher in the reported estimates than in comparisons of narrow subgroups. The latter survey also underlies IN1.
- [World Bank economy classifications](https://api.worldbank.org/v2/country?format=json&per_page=400) in local-income.json supply the GX frame. Exclude aggregate regions. Match by three-character economy code. [WDI 2023 example](https://api.worldbank.org/v2/country/all/indicator/IT.NET.USER.ZS?date=2023&format=json&per_page=400) gives the retrieval pattern. Substitute each series ID in the table. JSON header records revision and response size. Individual missing observations remain OPEN. Moderate confidence for descriptive comparison given source revisions and differences in statistical coverage.

| File in this directory | GX observation |
|---|---|
| local-IT.NET.USER.ZS.json | Individuals online as share of population |
| IT.CEL.SETS.P2.json | Mobile subscriptions per 100 people |
| IT.NET.BBND.P2.json | Fixed broadband subscriptions per 100 people |
| local-NY.GDP.PCAP.PP.CD.json | GDP per capita at PPP in current international dollars, a poor substitute for household budgets |
| local-SE.TER.ENRR.json | Gross tertiary enrolment ratio |
| SL.TLF.CACT.ZS.json | Modelled participation rate, age 15 and older |
| NV.SRV.TOTL.ZS.json | Services value added as share of GDP |
| local-IT.NET.SECR.P6.json | Secure internet servers per million people, sensitive to hosting location |
