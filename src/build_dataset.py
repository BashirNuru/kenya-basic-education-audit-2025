"""Build the curated dataset from the Auditor-General's report on the
State Department for Basic Education (Kenya), FY ended 30 June 2025.

Every value below was read from the report and checked against the page image.
`pdf_page` is the page position in the 194-page PDF (not the printed page number).

Usage:
    python src/build_dataset.py [output_csv]
"""
import csv
import sys
from pathlib import Path

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "data" / "processed" / "sdbe_audit_fy2024-25_data.csv"
R=[]
def a(sec,ind,fy,bud,act,unit,pg,src,note=""):
    var = (bud-act) if (isinstance(bud,(int,float)) and isinstance(act,(int,float))) else ""
    pct = round(act/bud*100,1) if (isinstance(bud,(int,float)) and isinstance(act,(int,float)) and bud) else ""
    R.append(dict(section=sec,indicator=ind,fiscal_year=fy,budget_or_target=bud,actual=act,variance=var,pct_of_budget_or_target=pct,unit=unit,pdf_page=pg,source=src,note=note))
K="Kshs"
# Budget vs actual (Statement of comparison)
S="Budget vs actual - receipts"; src="Statement of Comparison of Budget and Actual Amounts"
a(S,"Exchequer releases","2024/25",134095090656,131056553483,K,67,src,"Original budget 139,296,122,192")
a(S,"Transfers from other government entities (donors)","2024/25",530000000,305173013,K,67,src,"KfW 52,983,793; Kuwait Fund 252,189,220 (p.86)")
a(S,"Miscellaneous income","2024/25",2138000000,2143908540,K,67,src)
a(S,"Total receipts","2024/25",136763090656,133505635036,K,67,src,"Original budget 142,263,122,192; Auditor-General: under-funding Kshs 3,257,455,620 (p.56)")
a(S,"Total receipts (prior year)","2023/24",155358042736,145971103485,K,105,"Appendix I - prior-year audit issues","Under-funding Kshs 9,386,939,251 (6%)")
S="Budget vs actual - payments"
for n,b,ac in [("Compensation of employees",5017964868,4986386595),("Use of goods and services",8789863461,8572783380),("Transfers to other government units",37129247429,35585067048),("Other grants and transfers",85419793027,85380699783),("Acquisition of assets",406221871,619251314),("Total payments",136763090656,135144188119)]:
    a(S,n,"2024/25",b,ac,K,67,src,"Over budget by 213,029,443 (152%) - paid for motor vehicles procured in FY2023/24 (p.56, 68)" if n=="Acquisition of assets" else "")
S="Programme execution"; src="Budget Execution by Programmes and Sub-Programmes"
for n,b,ac in [("Primary Education (programme)",29470603004,28326964349),("  Free Primary Education",24016161847,22765172752),("  Special Needs Education (primary)",781248083,827658644),("  Early Child Development and Education",18448319,18335711),("  Primary Teachers Training and In-servicing",429469379,419343498),("  Alternative Basic Adult & Continuing Education",55275376,53989599),("  School Health, Nutrition and Meals",3600000000,3542464150),("  Expanding Education Opportunities in ASALs",570000000,699999997),
("Secondary Education (programme)",89808502018,89765804713),("  Free Day Secondary Education",89004229349,88981200932),("  Secondary Teachers Education Services",231689981,231689979),("  Secondary Teachers In-Service",372582688,366993910),("  Special Needs Education (secondary)",200000000,185919893),
("Quality Assurance and Standards (programme)",12543144316,12340365245),("  Curriculum Development",1458221559,1256891016),("  Examination and Certification",9796814577,9796814577),("  Co-Curriculum Activities",1288108180,1286659653),
("General Administration, Planning and Support (programme)",4940841318,4711053811),("  Headquarters Administrative Services",1869884116,1814393581),("  County Administrative Services",3070957202,2896660231),("Grand total",136763090656,135144188119)]:
    a(S,n.strip(),"2024/25",b,ac,K,70,src,"sub-programme" if n.startswith("  ") else "programme total")
S="Statement of financial performance"; src="Statement of Financial Performance"
for n,v,p in [("Transfers from Exchequer - recurrent",115624948632,86),("Transfers from Exchequer - development",15431604851,86),("Transfers from Exchequer - total",131056553483,63),("Transfers from domestic and foreign partners",305173013,63),("Miscellaneous income",2143908540,63),("Total revenue",133505635036,63),("Employee costs",4986386595,63),("Use of goods and services",8684870443,63),("  of which other operating expenses",8333546215,88),("  of which hospitality supplies and services",43451136,88),("Transfers to other Government entities",35585067048,63),("  to SAGAs & State Corporations",7284293692,88),("  to other Central Government entities",13231692256,88),("  to Projects",15069081100,88),("Depreciation and amortisation",124760734,63),("Other grants and subsidies",85380699783,63),("  of which subsidies to public entities",85363199783,89),("  of which scholarships",13000000,89),("Total expenses (as printed)",134761574602,63),("Deficit for the year",-1256149566,63)]:
    a(S,n.strip(),"2024/25","",v,K,p,src,"Line items sum to 134,761,784,603 (Kshs 210,001 more than printed total); deficit of 1,256,149,566 matches the line items" if "as printed" in n else "")
S="Statement of financial position (30 June 2025 vs 1 July 2024)"; src="Statement of Financial Position"
for n,c,o in [("Cash and cash equivalents",1593911587,3321926644),("Receivables from non-exchange transactions",293486564,310391695),("Property, plant and equipment",541162557,665923291),("Total assets",2428560709,4298241630),("Trade and other payables",325948503,833112754),("Refundable deposits",440500150,544399323),("Total liabilities",766448653,1377511077),("Net assets",1662112055,2920730552)]:
    a(S,n,"2024/25",o,c,K,64,src,"budget_or_target column = opening balance 1 Jul 2024; actual = closing 30 Jun 2025")
S="Capitation"
for n,v23,v24,p in [("Free Primary Education (FPE) capitation",9047709890,7606873521,"54-55,105"),("Junior Secondary Education (JSE) capitation",30996376724,30443329679,"54-55,105"),("Free Day Secondary Education (FDSE) capitation",63952370146,54756266042,"54-55,105")]:
    a(S,n,"2023/24 vs 2024/25",v23,v24,K,p,"Auditor-General report, Basis for Qualified Opinion; Appendix I","budget_or_target column = FY2023/24 amount; actual = FY2024/25 amount; both years flagged as unconfirmed")
a(S,"Total capitation not confirmed by auditor","2024/25","",92806469242,K,55,"Basis for Qualified Opinion item 2","NEMIS enrolment not verified by Sub-County Directors")
src="Note 23 Program for Results (KPEEL, IDA & GPE)"
for n,b,ac in [("PforR School feeding programme",3503096064,1390890685),("PforR JSS capitation",29606877358,29556442384),("PforR FPE capitation",7597873521,7444514826),("PforR Disbursement to KISE",552903013,426451506),("PforR Recruitment of ICT interns",210000000,150623011),("PforR School examination and invigilation fees",1420213545,0),("PforR total",42890963501,38968922410)]:
    a("Programme for Results (KPEEL)",n,"2024/25",b,ac,K,102,src)
S="Audit findings"; F="Auditor-General report"
for n,v,p,note in [("Infrastructure grants paid after year-end (cut-off violation; transfers overstated)",1395500000,54,"295 schools; paid July 2025"),
("Capitation (FPE+JSE+FDSE) not confirmed",92806469242,55,"Qualified opinion basis 2"),
("Receivables not confirmed",293486564,55,"Incl. Kshs 39,919,131 foreign attache balance not refunded"),
("e-Citizen revenue omitted (income & receivables understated)",285193970,55,"10,310,270 transferred + 274,883,700 payable"),
("Payables to Postal Corporation omitted",1482472,55,""),
("Receipts under-funding (emphasis of matter)",3257455620,56,"2% of budget"),
("Unbudgeted asset acquisition (emphasis of matter)",213029443,56,"52% above budget"),
("Infrastructure grants to 106 schools not on approved list",672500000,57,"Breach of PFM Act s.43(1)(a)"),
("Approved budget for 209 listed schools",756500000,57,"Only Kshs 84,000,000 received"),
("Amount actually received by 209 approved schools",84000000,57,""),
("11 schools overfunded - amount received",381000000,57,"Approved budget Kshs 97,000,000"),
("57 schools underfunded - amount received",181500000,57,"Approved budget Kshs 377,500,000"),
("Payables outstanding over 3 years",70711912,58,""),
("Total procurement in year",1824083215,58,""),
("PPRA capacity building levy not remitted",547225,58,"0.03% levy"),
("Irregular direct procurement - media live coverage",7375000,58,"National Conversation Forum, 24 Apr 2025"),
("AGPO payments (youth/women/PWD)",334560897,59,"18% vs 30% statutory minimum"),
("Nugatory interest on court fines",10445098,59,""),
("Prior-year NEMIS re-engineering spend (value for money unconfirmed)",239784833,"107-108","FY2021/22, unresolved prior-year issue")]:
    a(S,n,"2024/25" if "Prior-year" not in n else "2021/22","",v,K,p,F,note)
S="Staffing"
a(S,"Staff in post vs approved establishment (Auditor-General)","2024/25",9587,4890,"staff",60,F,"Understaffing 4,697")
a(S,"Positions reported as overstaffed","2024/25",1052,436,"staff",60,F,"Report says overstaffing of 616; figures as worded appear transposed")
a(S,"Basic education staffing (Accounting Officer)","2024/25",9853,4279,"staff",19,"Statement by the Accounting Officer","Deficit 5,574")
a(S,"Quality assurance officers","2024/25",2603,447,"officers",19,"Statement by the Accounting Officer","")
S="Performance against targets"; P="Statement of Performance Against Predetermined Objectives"
for n,t,v,u,p in [("Learners enrolled in public primary schools",7100000,5814102,"learners",22),("Learners in low-cost boarding primary schools",147466,156649,"learners",22),("Public primary schools with renovated infrastructure",250,0,"schools",22),("Toilets/WASH facilities constructed",1053,843,"facilities",23),("Pre-primary 2 learners transited to Grade 1",2888810,2902300,"learners",25),("Learners enrolled in ACE centres",151000,123730,"learners",27),("New primary teacher training colleges completed",4,0,"colleges",26),("PTTCs with asbestos replaced",4,0,"colleges",26),("Students enrolled in public secondary schools",4285671,3268616,"students",29),("Learners enrolled in public Junior Secondary",3212865,2994201,"learners",29),("Classrooms constructed in targeted public secondary schools",439,0,"classrooms",29),("Laboratories constructed in targeted public schools",750,0,"labs",29),("Classrooms in targeted junior public schools",3000,0,"classrooms",29),("Laboratories in targeted public secondary schools",471,0,"labs",30),("Secondary schools provided with computing packages",290,0,"schools",30),("Junior schools provided with desktop computers",300,0,"schools",30),("New Junior School classrooms built",9500,11000,"classrooms",30),("SNE learners in public secondary boarding",20066,23323,"learners",35),("Learners assessed at Grade 3 (KEYA)",1306437,1395132,"learners",36),("Learners assessed at Grade 6 (KPSEA)",1283339,1313093,"learners",36),("KCSE candidates examined",903304,962512,"candidates",37)]:
    a(S,n,"2024/25",t,v,u,p,P)
S="Derived (calculated, not in report)"
for n,amt,enr,rate in [("Implied FPE capitation per learner",7606873521,5814102,1420),("Implied JSE capitation per learner",30443329679,2994201,""),("Implied FDSE capitation per learner",54756266042,3268616,22244)]:
    a(S,n,"2024/25",rate,round(amt/enr),"Kshs per learner","55, 22, 29","Calculated: capitation / NEMIS enrolment","budget_or_target = official annual rate per Citizen Digital, 27 Jul 2025 (external); JSE rate not checked" if rate else "Official rate not checked")
OUT.parent.mkdir(parents=True, exist_ok=True)
with open(OUT, "w", newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(R[0].keys())); w.writeheader(); w.writerows(R)
print(f"Wrote {len(R)} rows to {OUT}")
