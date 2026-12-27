"""Écrit site/references.json (CSL-JSON) : références admissibles du volume.

    uv run python scripts/references.py
"""

import json
from pathlib import Path

SORTIE = Path(__file__).resolve().parent.parent / "site" / "references.json"
EG = "Egypt"


def loi(id_, titre, date, note, url=None):
    r = {"id": id_, "type": "legislation", "title": titre, "jurisdiction": EG,
         "issued": {"date-parts": [list(date)]}, "note": note}
    if url:
        r["URL"] = url
    return r


def mof(id_, titre, annee, note, url=None):
    r = {"id": id_, "type": "report", "title": titre,
         "author": [{"literal": "Ministry of Finance (Egypt)"}],
         "issued": {"date-parts": [[annee]]}, "language": "ar", "note": note}
    if url:
        r["URL"] = url
    return r


MOP_PAGES = "https://www.petroleum.gov.eg/ar-eg/media-center/news/news-pages/Pages/"


def mop(id_, titre, date, url):
    """Communiqué publié sur le site du ministère du Pétrole."""
    return {"id": id_, "type": "report", "title": titre,
            "author": [{"literal": "Ministry of Petroleum and Mineral Resources (Egypt)"}],
            "issued": {"date-parts": [list(date)]}, "language": "ar",
            "note": "Statement published on the ministry's website.", "URL": url} if date else {
            "id": id_, "type": "webpage", "title": titre,
            "author": [{"literal": "Ministry of Petroleum and Mineral Resources (Egypt)"}],
            "accessed": {"date-parts": [[2026, 12, 8]]}, "language": "ar", "URL": url}


MOP_COMMUNIQUES = [
    ("mop-2019-07", "مجلس الوزراء أقر زيادة أسعار المنتجات البترولية (statement of the Ministry of Petroleum), 5 July 2019",
     (2019, 7, 5), MOP_PAGES + "mop_05072019_1.aspx"),
    ("mop-comite-2020-04", "اقرار الاسعار الجديدة للمنتجات البترولية (statement of the automatic pricing committee), 10 April 2020",
     (2020, 4, 10), MOP_PAGES + "mop_10042020_4.aspx"),
    ("mop-comite-2021-07", "بيان صحفى بشأن قرار لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 23 July 2021",
     (2021, 7, 23), MOP_PAGES + "mop_23072021_01.aspx"),
    ("mop-comite-2021-10", "بشأن قرار لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 8 October 2021",
     (2021, 10, 8), MOP_PAGES + "mop_08102021_01.aspx"),
    ("mop-comite-2022-02", "بشأن قرار لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 4 February 2022",
     (2022, 2, 4), MOP_PAGES + "mop-04022022-01.aspx"),
    ("mop-comite-2022-04", "بشأن قرار لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 15 April 2022",
     (2022, 4, 15), MOP_PAGES + "mop_15042022_01.aspx"),
    ("mop-comite-2023-11", "بيان صحفى بشأن قرار لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 3 November 2023",
     (2023, 11, 3), MOP_PAGES + "mop_02032023_02.aspx"),
    ("mop-comite-2025-04", "اجتماع لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 11 April 2025",
     (2025, 4, 11), MOP_PAGES + "mop_11042025_01.aspx"),
    ("mop-2025-10", "تحريك أسعار المنتجات البترولية مع تثبيت الأسعار لعام كامل كحد أدنى (statement of the Ministry of Petroleum), 17 October 2025",
     (2025, 10, 17), MOP_PAGES + "mop_17102025_1.aspx"),
    ("mop-chronologie", "ذاكرة البترول — صناعة البترول بمصر (Ministry of Petroleum chronology): entries of 31/3/2019, 3/10/2019, 10/4/2020, 8/7/2020 and 7/10/2020",
     None, "https://www.petroleum.gov.eg/ar-eg/about-ministry/petroleum-industry/Pages/petroleum-industry-development.aspx"),
]


REFS = [
    # Lois de règlement (comptes définitifs)
    loi("cd2016-17", "Final account law of the State budget, fiscal year 2016/17",
        (2018, 6, 5), "الجريدة الرسمية No. 22 bis (ج) of 5 June 2018; table 1 \"الصورة الإجمالية\"."),
    loi("cd2017-18", "Final account law of the State budget, fiscal year 2017/18",
        (2019, 4, 24), "الجريدة الرسمية No. 16 bis (ك) of 24 April 2019; table 1."),
    loi("cd2018-19", "Final account law of the State budget, fiscal year 2018/19",
        (2020, 6, 24), "الجريدة الرسمية No. 25 bis (هـ) of 24 June 2020; table 1.",
        "https://mof.gov.eg/ar/financial-data/final-account"),
    loi("loi73-2010", "Law No. 73 of 2010 on the State budget for fiscal year 2010/11", (2010, 5, 24),
        "الجريدة الرسمية No. 21 (تابع) of 27 May 2010, p. 23-63; in force on 1 July 2010 (art. 19). "
        "Art. 11 (p. 28): replaces item 3 of section 5/b of table 1 annexed to the general sales tax law "
        "(Law No. 11 of 1991): cigarettes, 40 % of the retail price plus 125 piastres per packet of 20; "
        "water-pipe and other tobaccos, 100 % of the value. Read on the facsimile of the Gazette "
        "reproduced by manshurat.org and on the scanned copy of the Ministry of Finance.",
        "https://media.mof.gov.eg/mof-prd/qanwn_rbt_almwaznt_aleamt_lldwlt_lleam_almala_2010_2011_fa53000a6a.pdf"),
    loi("loi114-2008", "Law No. 114 of 2008 opening two additional appropriations in the State budget for fiscal "
        "year 2007/08, granting a special bonus to State employees, raising pensions and amending certain "
        "laws, including the table annexed to the general sales tax law", (2008, 5, 5),
        "الجريدة الرسمية No. 18 bis of 5 May 2008, p. 2-12; in force on publication (art. 14). Art. 8 "
        "(p. 10): replaces items 5/3, 6/a, 6/c and 6/d of table 1 annexed to the general sales tax law "
        "(Law No. 11 of 1991): cigarettes, fixed amount per packet of 20 by factory price band, from 108 "
        "to 325 piastres, the same for local and imported cigarettes; petrol, kerosene and diesel, fixed "
        "amounts per litre. Art. 12 (p. 12): repeals art. 36, point 1, and art. 50, point 2, of the Income Tax "
        "Law (Law No. 91 of 2005). Read on the facsimile of the Gazette reproduced by manshurat.org.",
        "https://manshurat.org/node/28786"),
    loi("decret-loi49-2011", "Decree-Law No. 49 of 2011 amending the general sales tax law (Law No. 11 of 1991)",
        (2011, 6, 21),
        "الجريدة الرسمية No. 24 bis (ب) of 21 June 2011, p. 2-3; in force on 22 June 2011 (art. 2). "
        "Art. 1: cigarettes, 50 % of the retail price plus 125 piastres per packet of 20. Read on the "
        "facsimile of the Gazette reproduced by manshurat.org.",
        "https://manshurat.org/node/10759"),
    loi("loi137-2011", "Decree-law No. 137 of 2011 approving the final account of the State budget, fiscal year 2009/10",
        (2011, 12, 6), "الجريدة الرسمية No. 49 (تابع) of 8 December 2011, p. 3-8; art. 2-5 (expenditure and "
        "revenue by chapter, to the pound). Issued by the Supreme Council of the Armed Forces. Read on the "
        "facsimile of the Gazette reproduced by manshurat.org.",
        "https://manshurat.org/node/10874"),
    loi("loi12-2021", "Law No. 12 of 2021 approving the final account of the State budget, fiscal year 2019/20",
        (2021, 5, 31), "الجريدة الرسمية No. 21 bis (أ) of 31 May 2021; art. 1-2 and table 1."),
    loi("loi28-2022", "Law No. 28 of 2022 approving the final account of the State budget, fiscal year 2020/21",
        (2022, 5, 26), "الجريدة الرسمية No. 21 (تابع) of 26 May 2022; art. 1-4."),
    loi("loi32-2023", "Law No. 32 of 2023 approving the final account of the State budget, fiscal year 2021/22",
        (2023, 6, 19), "الجريدة الرسمية No. 24 bis (د) of 20 June 2023; art. 1-4.",
        "https://mksegypt.org/ar/laws/17367"),
    loi("loi16-2025", "Law No. 16 of 2025 approving the final account of the State budget, fiscal year 2023/24",
        (2025, 5, 13), "الجريدة الرسمية No. 19 bis (ج) of 13 May 2025; art. 1-4 and table 1 (including the 2022/23 column)."),
    loi("loi12-2026", "Law No. 12 of 2026 approving the final account of the State budget, fiscal year 2024/25",
        (2026, 6, 4), "الجريدة الرسمية No. 23 تابع (أ) of 4 June 2026; art. 1-5 and 10.",
        "https://mksegypt.org/ar/laws/24669"),
    loi("loi91-2023", "Law No. 91 of 2023 on the State budget for fiscal year 2023/24",
        (2023, 6, 30), "Text and tables 1-3 reproduced by mksegypt.org.",
        "https://mksegypt.org/ar/laws/17432"),
    # Textes des dispositifs
    loi("dec540-2015", "Prime Minister's decision No. 540 of 2015 (Takāful and Karāma programme)",
        (2015, 3, 11), "الجريدة الرسمية No. 10 مكرر (د) of 11 March 2015, p. 8-12; in force the day after its publication.",
        "https://manshurat.org/node/9318"),
    loi("dec2703-2023", "Prime Minister's decision No. 2703 of 2023 amending decision No. 540 of 2015 (Takāful and Karāma)",
        (2023, 7, 13), "Signed 13 July 2023; الجريدة الرسمية No. 28 (تابع), released on 3 August 2023. Full text reproduced by mksegypt.org.",
        "https://mksegypt.org/ar/decisions/2657"),
    # TVA : bornes des cigarettes au 5/11/2025 (circulaire des douanes 58/2025, connue par la presse)
    {"id": "almal-cigarettes-2025-11", "type": "article-newspaper",
     "title": "مصلحة الجمارك توضح الضريبة الجديدة المفروضة على عبوات السجائر (Customs explain the new tax on cigarette packets)",
     "author": [{"literal": "El-Sayed Fouad"}], "container-title": "Al-Mal (جريدة المال)",
     "issued": {"date-parts": [[2025, 11, 22]]}, "accessed": {"date-parts": [[2026, 12, 11]]}, "language": "ar",
     "note": "Reports Customs tariff circular No. 58 of 2025, issued on a letter of the Egyptian Tax Authority.",
     "URL": "https://almalnews.com/2086108/"},
    # Takāful et Karāma : revalorisations 2023-2025 connues par la presse (actes non lus, numéros
    # introuvables ; décision PM publiée au JO du 3/8/2023)
    {"id": "alsolta-tk-2023-08", "type": "article-newspaper",
     "title": "المبلغ الذى يحصل عليه مستحق تكافل وكرامة شهريًا بعد تعديل المعايير (monthly Takāful and Karāma amounts after the amendment of the criteria)",
     "author": [{"literal": "Samar Mounir"}], "container-title": "Al-Solta (موقع السلطة)",
     "issued": {"date-parts": [[2023, 8, 3]]}, "accessed": {"date-parts": [[2026, 12, 11]]}, "language": "ar",
     "URL": "https://www.alsolta.net/261782"},
    {"id": "youm7-tk-2023-10", "type": "article-newspaper",
     "title": "وزارة التضامن تبدأ زيادة الدعم النقدى تكافل وكرامة الشهر المقبل والصرف بأثر رجعى (15 % increase from October 2023)",
     "author": [{"literal": "Youm7"}], "container-title": "Youm7 (اليوم السابع)",
     "issued": {"date-parts": [[2023, 10, 24]]}, "accessed": {"date-parts": [[2026, 12, 11]]}, "language": "ar",
     "URL": "https://www.youm7.com/story/2023/10/24/x/6350913"},
    {"id": "dostor-tk-2024-03", "type": "article-newspaper",
     "title": "يطبق من مارس 2024.. قيمة معاش تكافل وكرامة بعد الزيادة (Takāful and Karāma amounts after the March 2024 increase)",
     "author": [{"literal": "Al-Dostor"}], "container-title": "Al-Dostor (الدستور)",
     "issued": {"date-parts": [[2024, 3]]}, "accessed": {"date-parts": [[2026, 12, 11]]}, "language": "ar",
     "URL": "https://www.dostor.org/4645428"},
    {"id": "amay-tk-2025-04", "type": "article-newspaper",
     "title": "بدء صرف معاش تكافل وكرامة شهر أبريل 2025 بالزيادة الجديدة (April 2025 payments with the new increase)",
     "author": [{"literal": "Al-Masry Al-Youm"}], "container-title": "Al-Masry Al-Youm (المصري اليوم)",
     "issued": {"date-parts": [[2025, 4]]}, "accessed": {"date-parts": [[2026, 12, 11]]}, "language": "ar",
     "URL": "https://www.almasryalyoum.com/news/details/3424336"},
    {"id": "amay-reglement-2026", "type": "article-newspaper",
     "title": "قرار وزارى بإصدار اللائحة التنفيذية لقانون الضمان الاجتماعي (ministerial decision issuing the implementing regulations of the social security law)",
     "author": [{"literal": "Al-Masry Al-Youm"}], "container-title": "Al-Masry Al-Youm (المصري اليوم)",
     "issued": {"date-parts": [[2026, 6, 28]]}, "accessed": {"date-parts": [[2026, 12, 11]]}, "language": "ar",
     "URL": "https://www.almasryalyoum.com/news/details/4303568"},
    {"id": "veto-reglement-2026", "type": "article-newspaper",
     "title": "لائحة جديدة للضمان الاجتماعي تحدد ضوابط الدعم النقدي ومعايير الفقر (new social security regulations: rules for cash support and poverty criteria)",
     "author": [{"literal": "Vetogate"}], "container-title": "Vetogate (فيتو)",
     "issued": {"date-parts": [[2026, 6, 28]]}, "accessed": {"date-parts": [[2026, 12, 11]]}, "language": "ar",
     "URL": "https://www.vetogate.com/5683238"},
    loi("dec1160-2014", "Prime Minister's decision No. 1160 of 2014 setting the selling price of gasoline",
        (2014, 7, 3), "الجريدة الرسمية No. 27 (تابع) of 3 July 2014, p. 5-6; in force on 5 July 2014.",
        "https://www.petroleum.gov.eg/ar-eg/investment/rules-decisions/Pages/pricing-rules.aspx"),
    loi("dec1435-2017", "Prime Minister's decision No. 1435 of 2017 raising fuel prices",
        (2017, 6, 28), "الجريدة الرسمية No. 25 مكرر of 28 June 2017, p. 3-4; in force on 29 June 2017.",
        "https://www.petroleum.gov.eg/ar-eg/investment/rules-decisions/Pages/pricing-rules.aspx"),
    loi("dec1130-2018", "Prime Minister's decision No. 1130 of 2018 setting the selling price of petroleum products",
        (2018, 6, 13), "الجريدة الرسمية No. 23 مكرر (هـ) of 13 June 2018, p. 3-4; in force on 16 June 2018.",
        "https://manshurat.org/node/44896"),
    loi("dec2764-2018", "Prime Minister's decision No. 2764 of 2018 (committee monitoring the automatic pricing mechanism for petroleum products)",
        (2018, 12, 30), "الجريدة الرسمية No. 52 مكرر (أ) of 30 December 2018, p. 2-3.",
        "https://manshurat.org/node/48199"),
    # Carburants après 2019 : décisions du ministre du Pétrole (الوقائع المصرية, dépôt du SIS)
    loi("decp315-2023", "Decision of the Minister of Petroleum No. 315 of 2023 setting the price of kerosene and diesel",
        (2023, 5, 3), "الوقائع المصرية No. 98 تابع (د) of 3 May 2023; in force on 4 May 2023.",
        "https://mediadr.sis.gov.eg/handle/123456789/26915"),
    loi("decp282-2024", "Decision of the Minister of Petroleum No. 282 of 2024 setting the selling price of petroleum products",
        (2024, 3, 21), "الوقائع المصرية No. 68 تابع (أ) of 21 March 2024; in force on 22 March 2024.",
        "https://mediadr.sis.gov.eg/handle/123456789/56592"),
    loi("decp1595-2024", "Decision of the Minister of Petroleum No. 1595 of 2024 setting the selling price of petroleum products",
        (2024, 7, 24), "الوقائع المصرية No. 159 تابع (أ) of 24 July 2024; in force on 25 July 2024.",
        "https://mediadr.sis.gov.eg/handle/123456789/70968"),
    loi("decp1760-2024", "Decision of the Minister of Petroleum No. 1760 of 2024 setting the selling price of petroleum products",
        (2024, 10, 17), "الوقائع المصرية No. 229 (تابع) of 17 October 2024; in force on 18 October 2024.",
        "https://mediadr.sis.gov.eg/handle/123456789/75665"),
    loi("decp2047-2025", "Decision of the Minister of Petroleum No. 2047 of 2025 setting the selling price of petroleum products",
        (2025, 10, 16), "الوقائع المصرية (issue number not shown); text published by the General Organization for "
        "Government Printing Offices (الهيئة العامة لشئون المطابع الأميرية); in force on 17 October 2025.",
        "https://www.alamiria.com/Sec/TashTxt?id=JjhvNAT+ANQ="),
    loi("decp1269-2023", "Decision of the Minister of Petroleum No. 1269 of 2023 setting the selling price of gasoline",
        (2023, 11, 2), "الوقائع المصرية No. 244 تابع (أ) of 2023 (issue shown on the home page of the Government Printing "
        "Office); text published by the General Organization for Government Printing Offices, page archived "
        "by the Internet Archive on 13 December 2023; in force at 8:00 on 3 November 2023.",
        "http://web.archive.org/web/20231213155406/http://www.alamiria.com/Sec/TashTxt?id=5RGPMSOBb6o="),
    loi("decp166-2025", "Decision of the Minister of Petroleum No. 166 of 2025 setting the selling price of gasoline, kerosene and diesel",
        (2025, 4, 10), "الوقائع المصرية No. 81 تابع of 10 April 2025 (issue shown on the home page of the Government Printing "
        "Office); text published by the General Organization for Government Printing Offices, page archived "
        "by the Internet Archive on 11 April 2025; in force at 6:00 on 11 April 2025.",
        "http://web.archive.org/web/20250411133405/http://www.alamiria.com/Sec/TashTxt?id=DMGEPJlAkSo="),
    loi("decp244-2026", "Decision of the Minister of Petroleum No. 244 of 2026 setting the selling price of petroleum products",
        (2026, 3, 9), "الوقائع المصرية No. 57 (تابع) of 10 March 2026; in force on 10 March 2026.",
        "https://mediadr.sis.gov.eg/handle/123456789/122933"),
    # Carburants : décisions du ministre du Pétrole 2022-2025 reproduites par la presse (texte
    # officiel non ouvert ; captures dans policy-guides-sources/egypt/corpus/presse/<titre>/, *-decision-<n>-<a>-carburants-ar.html)
    *[{"id": id_, "type": "article-newspaper", "title": titre,
       "author": [{"literal": journal}], "container-title": journal_ar,
       "issued": {"date-parts": [list(date)]}, "accessed": {"date-parts": [[2026, 12, 11]]},
       "language": "ar", "URL": url}
      for id_, titre, journal, journal_ar, date, url in [
        ("youm7-decp139-2022", "الجريدة الرسمية تنشر الأسعار الجديدة للبنزين (decision of the Minister of Petroleum No. 139 of 2022)",
         "Youm7", "Youm7 (اليوم السابع)", (2022, 2, 4), "https://www.youm7.com/story/2022/2/4/-/5643262"),
        ("youm7-decp339-2022", "الجريدة الرسمية تنشر أسعار البنزين الجديدة (decision of the Minister of Petroleum No. 339 of 2022)",
         "Youm7", "Youm7 (اليوم السابع)", (2022, 4, 15), "https://www.youm7.com/story/2022/4/15/-/5728925"),
        ("amay-decp581-2022", "تفاصيل قرار وزير البترول بشأن رفع أسعار السولار والبنزين (decision of the Minister of Petroleum No. 581 of 2022)",
         "Al-Masry Al-Youm", "Al-Masry Al-Youm (المصري اليوم)", (2022, 7, 13), "https://www.almasryalyoum.com/news/details/2641411"),
        ("almasdar-decp140-2023", "الوقائع المصرية تنشر قرار زيادة أسعار البنزين والغاز (decision of the Minister of Petroleum No. 140 of 2023)",
         "Al-Masdar", "Al-Masdar (المصدر)", (2023, 3, 2), "https://www.almasdar.com/125520"),
    ]],
    {"id": "mop-comite-2022-07", "type": "report",
     "title": "بشأن قرار لجنة التسعير التلقائي للمنتجات البترولية (statement of the automatic pricing committee), 13 July 2022",
     "author": [{"literal": "Ministry of Petroleum and Mineral Resources (Egypt)"}],
     "issued": {"date-parts": [[2022, 7, 13]]}, "language": "ar",
     "note": "Statement distributed by the State Information Service (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/5332"},
    {"id": "mop-comite-2023-03", "type": "report",
     "title": "بيان صحفى بشأن قرار لجنة التسعير التلقائي للمنتجات البترولية (statement of the automatic pricing committee), 1 March 2023",
     "author": [{"literal": "Ministry of Petroleum and Mineral Resources (Egypt)"}],
     "issued": {"date-parts": [[2023, 3, 1]]}, "language": "ar",
     "note": "Statement distributed by the State Information Service (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/21280"},
    *[mop(id_, titre, date, url) for id_, titre, date, url in MOP_COMMUNIQUES],
    {"id": "cm-electricite-2023-08", "type": "report",
     "title": "مجلس الوزراء يوافق على استصدار قرار بتثبيت أسعار بيع الكهرباء المطبقة حالياً حتى أول يناير 2024 (statement of the Council of Ministers), 17 August 2023",
     "author": [{"literal": "Council of Ministers (Egypt)"}],
     "issued": {"date-parts": [[2023, 8, 17]]}, "language": "ar",
     "note": "Statement distributed by the State Information Service (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/34693"},
    {"id": "moere-2026-04", "type": "report",
     "title": "زيادة أسعار بعض شرائح استهلاك الكهرباء التجاري والمنزلي (statement of the Ministry of Electricity), 4 April 2026",
     "author": [{"literal": "Ministry of Electricity and Renewable Energy (Egypt)"}],
     "issued": {"date-parts": [[2026, 4, 4]]}, "language": "ar",
     "note": "Statement distributed by the State Information Service (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/128175"},
    {"id": "moere-2026-08", "type": "report",
     "title": "تثبيت اسعار الكهرباء للشريحة الأولى وتعريفة محاسبية جديدة لباقي شرائح الاستخدامات المنزلية (statement of the Ministry of Electricity), 2 August 2026",
     "author": [{"literal": "Ministry of Electricity and Renewable Energy (Egypt)"}],
     "issued": {"date-parts": [[2026, 8, 2]]}, "language": "ar",
     "note": "Statement distributed by the State Information Service (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/132446"},
    # Électricité : presse (grille d'août 2026, contredite par le communiqué du régulateur egyptera-tn-2026-08 ; captures dans
    # policy-guides-sources/egypt/corpus/presse/<titre>/, youm7-2026-08-01- et almasryalyoum-2026-08-tarifs-electricite-ar.html)
    {"id": "youm7-elec-2026-08", "type": "article-newspaper",
     "title": "تعرف على الأسعار الجديدة لشرائح الكهرباء بعد تطبيق زيادة 12% (new electricity bracket prices after the 12 % increase)",
     "author": [{"literal": "Rahma Ramadan"}], "container-title": "Youm7 (اليوم السابع)",
     "issued": {"date-parts": [[2026, 8, 1]]}, "accessed": {"date-parts": [[2026, 12, 11]]}, "language": "ar",
     "URL": "https://www.youm7.com/story/2026/8/1/%D8%AA%D8%B9%D8%B1%D9%81-%D8%B9%D9%84%D9%89-%D8%A7%D9%84%D8%A3%D8%B3%D8%B9%D8%A7%D8%B1-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D9%84%D8%B4%D8%B1%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D9%83%D9%87%D8%B1%D8%A8%D8%A7%D8%A1-%D8%A8%D8%B9%D8%AF-%D8%AA%D8%B7%D8%A8%D9%8A%D9%82-%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-12/7499145"},
    {"id": "amay-elec-2026-08", "type": "article-newspaper",
     "title": "رسميًا.. أسعار شرائح الكهرباء الجديدة في مصر بعد زيادة أغسطس 2026 (new electricity bracket prices after the August 2026 increase)",
     "author": [{"literal": "Al-Masry Al-Youm"}], "container-title": "Al-Masry Al-Youm (المصري اليوم)",
     "issued": {"date-parts": [[2026, 8]]}, "accessed": {"date-parts": [[2026, 12, 11]]}, "language": "ar",
     "URL": "https://www.almasryalyoum.com/news/details/4327999"},
    # Électricité : fac-similés diffusés par le régulateur (EgyptERA)
    loi("dec1257-2014", "Prime Minister's decision No. 1257 of 2014 (gradual increase in electricity prices over five years)",
        (2014, 7, 17), "الجريدة الرسمية No. 29 (تابع) of 17 July 2014, p. 2-7; art. 1 and annexed tables (2014/15 to 2018/19).",
        "https://egyptera.org/ar/Download/pdf/2014-2015.PDF"),
    loi("dec2259-2015", "Prime Minister's decision No. 2259 of 2015 amending electricity prices for 2015/16",
        (2015, 8, 18), "الجريدة الرسمية No. 33 مكرر (ج) of 19 August 2015; in force from 1 July 2015.",
        "https://egyptera.org/ar/Download/pdf/2015-2016.PDF"),
    loi("decelec-2016", "Decision of the Minister of Electricity and Renewable Energy No. 436 of 2016 (2016/17 tariffs)",
        (2016, 8, 8), "Signed original of 8 August 2016; in force from 1 July 2016.",
        "https://egyptera.org/ar/Download/pdf/2016-2017.PDF"),
    loi("decelec312-2017", "Decision of the Minister of Electricity No. 312 of 2017 (2017/18 tariffs)",
        (2017, 7, 10), "الوقائع المصرية No. 155 (تابع) of 10 July 2017, annex 1.",
        "https://egyptera.org/ar/Download/pdf/2017-2018.pdf"),
    loi("decelec157-2018", "Decision of the Minister of Electricity No. 157 of 2018 (2018/19 tariffs)",
        (2018, 6, 12), "الوقائع المصرية No. 135 (تابع) of 12 June 2018, annex 1.",
        "https://egyptera.org/ar/Download/pdf/ElecNewTariff2018.PDF"),
    loi("decelec111-2019", "Decision of the Minister of Electricity No. 111 of 2019 (2019/20 tariffs)",
        (2019, 5, 21), "الوقائع المصرية No. 116 تابع (أ) of 21 May 2019, annexes 1 and 2.",
        "https://egyptera.org/ar/Download/pdf/ElecNewTariff2019.PDF"),
    loi("decelec100-2020", "Decision of the Minister of Electricity No. 100 of 2020 (2020/21 to 2024/25 tariffs)",
        (2020, 6, 9), "الوقائع المصرية No. 130 (تابع) of 9 June 2020.",
        "https://egyptera.org/ar/download/pdf/2020_2025.pdf"),
    loi("decelec207-2023", "Decision of the Minister of Electricity No. 207 of 2023 (postponement of the 2023/24 schedule)",
        (2023, 8, 17), "الوقائع المصرية No. 180 تابع (أ) of 17 August 2023; art. 1.",
        "https://egyptera.org/ar/download/Tarrifdesision.pdf"),
    loi("loi87-2015", "Decree-law No. 87 of 2015 promulgating the Electricity Law",
        (2015, 7, 8), "الجريدة الرسمية No. 27 مكرر (ج) of 8 July 2015.",
        "https://egyptera.org/ar/SidePages/img/works/pdf/SitePDF/law2015.pdf"),
    {"id": "eehc-ra-2024", "type": "report",
     "title": "Annual Report 2023/2024",
     "author": [{"literal": "Egyptian Electricity Holding Company (EEHC)"}],
     "issued": {"date-parts": [[2024]]}, "language": "en",
     "note": "Section on the electricity selling tariff, p. 93: decisions of the Minister of Electricity "
             "No. 342 of 2023 (31/12/2023) and No. 146 of 2024 (18/8/2024).",
     "URL": "https://www.eehc.gov.eg/CMSEehc/Files/AnnualReport2024En.pdf"},
    {"id": "egyptera-tarif-2024", "type": "webpage",
     "title": "تعريفة بيع الكهرباء (electricity selling tariffs), January and August 2024",
     "author": [{"literal": "Egyptian Electric Utility and Consumer Protection Regulatory Agency (EgyptERA)"}],
     "issued": {"date-parts": [[2024]]}, "accessed": {"date-parts": [[2026, 12, 8]]}, "language": "ar",
     "note": "Pages Tarrif2024N.aspx (from 1/1/2024 to 31/7/2024) and TarrifAug2024.aspx (from August 2024 consumption).",
     "URL": "https://egyptera.org/ar/TarrifAug2024.aspx"},
    {"id": "egyptera-tarif-2026-04", "type": "webpage",
     "title": "تعريفة بيع الكهرباء بدءاً من استهلاك شهر إبريل 2026 (electricity selling tariffs from April 2026 consumption)",
     "author": [{"literal": "Egyptian Electric Utility and Consumer Protection Regulatory Agency (EgyptERA)"}],
     "issued": {"date-parts": [[2026]]}, "accessed": {"date-parts": [[2026, 12, 10]]}, "language": "ar",
     "note": "Page TarrifApril2026.aspx, read in the Internet Archive copy of 31 May 2026 (the page answers 404 on 8 December 2026).",
     "URL": "https://web.archive.org/web/20260531195825/https://egyptera.org/ar/TarrifApril2026.aspx"},
    {"id": "egyptera-tn-2026-08", "type": "report",
     "title": "بيان إعلامي (press statement on the August 2026 update of residential electricity tariffs)",
     "author": [{"literal": "Egyptian Electric Utility and Consumer Protection Regulatory Agency (EgyptERA)"}],
     "issued": {"date-parts": [[2026, 8, 1]]}, "accessed": {"date-parts": [[2026, 12, 16]]}, "language": "ar",
     "note": "Two pages: increase per bracket in piastres per kWh, monthly bill borne by the user and by the State at eleven levels of consumption.",
     "URL": "https://egyptera.org/ar/Images/TN2026.pdf"},
    loi("loi12-2025", "Law No. 12 of 2025 on social security (الضمان الاجتماعي)",
        (2025, 4, 3), "الجريدة الرسمية No. 14 (تابع) of 3 April 2025, pp. 2-24 (electronic copy of the National "
        "Printing Office, deposited in the digital repository of the State Information Service); repeals Law "
        "No. 137 of 2010.",
        "https://mediadr.sis.gov.eg/xmlui/handle/123456789/94714"),
    loi("loi91-2005", "Law No. 91 of 2005 on income tax",
        (2005, 6, 9), "الجريدة الرسمية No. 23 تابع of 9 June 2005. "
        "Implementing regulations: decree No. 991 of 2005.",
        "https://www.wipo.int/wipolex/en/legislation/details/19870"),
    loi("loi151-2026", "Law No. 151 of 2026 amending certain provisions of the Income Tax Law",
        (2026, 7, 28), "In force the day after its publication.", "https://lawhub.info/eg/?p=19390"),
    loi("loi153-2026", "Law No. 153 of 2026 amending certain provisions of the Stamp Duty Law issued by "
        "Law No. 111 of 1980",
        (2026, 7, 28), "الجريدة الرسمية No. 30 مكرر (أ) of 28 July 2026, p. 21-22; in force on 29 July 2026, "
        "the day after its publication. Text published by the Egyptian Tax Authority (ETA).",
        "https://www.eta.gov.eg/sites/default/files/2026-08/law.no_.153.of_.2026.pdf"),
    loi("loi155-2026", "Law No. 155 of 2026 amending certain provisions of the Comprehensive Health "
        "Insurance System Law issued by Law No. 2 of 2018",
        (2026, 8, 2), "الجريدة الرسمية No. 31 مكرر (أ) of 2 August 2026, p. 2-3; in force the day after "
        "its publication. Gazette pages as reproduced by Law Hub.",
        "https://lawhub.info/eg/wp-content/uploads/2026/08/lawhub.info-eg-law-155-2026.pdf"),
    loi("loi151-2019", "Law No. 151 of 2019 issuing the law establishing the Egyptian Authority for "
        "Unified Procurement, Medical Supply and Medical Technology Management and the Egyptian Drug Authority",
        (2019, 8, 25), "الجريدة الرسمية No. 34 مكرر (أ) of 25 August 2019, p. 3-5 (issuing law); in force the "
        "day after six months from its publication. Gazette scan published by the Egyptian Drug Authority.",
        "https://www.edaegypt.gov.eg/media/52vavp5k/2019-151.pdf"),
    loi("loi6-2025", "Law No. 6 of 2025 on certain tax incentives and facilities for projects whose "
        "annual turnover does not exceed twenty million pounds",
        (2025, 2, 12), "الجريدة الرسمية No. 6 مكرر (و) of 12 February 2025, p. 8-12; in force on 1 March 2025. "
        "Text published by the Egyptian Tax Authority (ETA).",
        "https://www.eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf"),
    loi("loi67-2016", "Law No. 67 of 2016 on value added tax",
        (2016, 9, 7), "الجريدة الرسمية No. 35 مكرر (ج) of 7 September 2016; in force on 8 September 2016. "
        "Text published by the Egyptian Tax Authority (ETA).",
        "https://eta.gov.eg/sites/default/files/2024-03/vat-law_no.67-2016.pdf"),
    # Impôt sur le revenu : textes modifiant l'art. 8 de la loi 91/2005 (registre des sources de l'Égypte)
    loi("loi196-2008", "Law No. 196 of 2008 issuing the Law on the Tax on Built Real Estate",
        (2008, 6, 23), "الجريدة الرسمية No. 25 مكرر (ج) of 23 June 2008, p. 2-19.",
        "https://www.eta.gov.eg/sites/default/files/2026-03/law.no_.196.of_.2008.pdf"),
    loi("dl117-2014", "Decree-law No. 117 of 2014 amending the Law on the Tax on Built Real Estate issued by Law No. 196 of 2008",
        (2014, 8, 17), "الجريدة الرسمية No. 33 مكرر (أ) of 17 August 2014, p. 3-7; in force on 18 August 2014.",
        "https://michaelnabil.com/wp-content/uploads/2026/09/law117-2014.pdf"),
    loi("dl51-2011", "Decree-law No. 51 of 2011 (State budget 2011/12), art. 12 amending the Income Tax Law",
        (2011, 6, 28), "الجريدة الرسمية No. 25 مكرر (ب) of 28 June 2011, p. 29-30.",
        "https://manshurat.org/node/10800"),
    loi("dl101-2012", "Decree-law No. 101 of 2012 amending the Income Tax Law",
        (2012, 12, 6), "الجريدة الرسمية No. 49 تابع (أ) of 6 December 2012, p. 3-13; brought into force on 19 May 2013 by Law No. 11 of 2013, art. 1.",
        "https://manshurat.org/node/8114"),
    loi("loi11-2013", "Law No. 11 of 2013 amending the Income Tax Law",
        (2013, 5, 18), "الجريدة الرسمية No. 20 مكرر of 18 May 2013, p. 2-8; in force on 19 May 2013, the day after "
        "its publication, the schedule applying to wages from 1 June 2013.",
        "https://manshurat.org/node/9134"),
    loi("dl44-2014", "Decree-law No. 44 of 2014 imposing a temporary additional income tax",
        (2014, 6, 4), "الجريدة الرسمية No. 22 مكرر (ج) of 4 June 2014, p. 2.",
        "https://manshurat.org/node/10316"),
    loi("dl53-2014", "Decree-law No. 53 of 2014 amending the Income Tax Law No. 91 of 2005 and the "
        "Stamp Duty Law No. 111 of 1980",
        (2014, 6, 30), "الجريدة الرسمية No. 26 مكرر (أ) of 30 June 2014, p. 2-15.",
        "https://www.eta.gov.eg/sites/default/files/2024-03/law_no.53-2014.pdf"),
    loi("dl17-2015", "Decree-law No. 17 of 2015 amending some provisions of the Companies Law, "
        "the General Sales Tax Law, the Investment Guarantees and Incentives Law and the Income Tax Law",
        (2015, 3, 12), "الجريدة الرسمية No. 11 (تابع) of 12 March 2015, p. 6-33.",
        "https://eta.gov.eg/sites/default/files/2026-03/law.no_.17.of_.2015.pdf"),
    loi("dl96-2015", "Decree-law No. 96 of 2015 amending the Income Tax Law No. 91 of 2005 and "
        "Decree-law No. 44 of 2014 imposing a temporary additional income tax",
        (2015, 8, 20), "الجريدة الرسمية No. 34 (تابع) of 20 August 2015, p. 3-6.",
        "https://www.eta.gov.eg/sites/default/files/2024-03/law_no.96-2015.pdf"),
    loi("loi76-2017", "Law No. 76 of 2017 amending the Income Tax Law and the Stamp Duty Law",
        (2017, 6, 19), "الجريدة الرسمية No. 24 مكرر (ب) of 19 June 2017, p. 2-5; in force on 20 June 2017, the day "
        "after its publication.",
        "https://www.eta.gov.eg/sites/default/files/2024-03/law_no.76-2017.pdf"),
    loi("loi82-2017", "Law No. 82 of 2017 amending the Income Tax Law",
        (2017, 6, 21), "الجريدة الرسمية No. 24 مكرر (ج) of 21 June 2017, p. 12-13.",
        "https://manshurat.org/node/20864"),
    loi("loi97-2018", "Law No. 97 of 2018 amending the Income Tax Law",
        (2018, 6, 23), "الجريدة الرسمية No. 25 مكرر of 23 June 2018, p. 5-6.",
        "https://manshurat.org/node/31519"),
    loi("loi158-2018", "Law No. 158 of 2018 amending some provisions of the Income Tax Law "
        "issued by Law No. 91 of 2005",
        (2018, 7, 25), "الجريدة الرسمية No. 29 مكرر (هـ) of 25 July 2018, p. 3-4.",
        "https://www.eta.gov.eg/sites/default/files/2024-03/law_no.158-2018.pdf"),
    loi("loi26-2020", "Law No. 26 of 2020 amending the Income Tax Law",
        (2020, 5, 7), "الجريدة الرسمية No. 19 تابع of 7 May 2020, p. 10-12.",
        "https://manshurat.org/node/66856"),
    loi("loi199-2020", "Law No. 199 of 2020 amending the Stamp Duty Law and the Income Tax Law",
        (2020, 9, 30), "الجريدة الرسمية No. 39 مكرر (ز) of 30 September 2020, p. 5-11; in force on 1 October 2020, "
        "the day after its publication.",
        "https://www.eta.gov.eg/sites/default/files/2024-03/law_no.199-2020.pdf"),
    loi("loi206-2020", "Law No. 206 of 2020 issuing the Unified Tax Procedures Law",
        (2020, 10, 19), "الجريدة الرسمية No. 42 مكرر (ج) of 19 October 2020, p. 2-3 (articles of issue) and 31-39 (objections and appeals, art. 55-67); in force on "
        "20 October 2020, the day after its publication. Electronic version published by the Egyptian Tax Authority.",
        "https://www.eta.gov.eg/sites/default/files/2024-03/law_no.206-2020.pdf"),
    loi("loi30-2023", "Law No. 30 of 2023 amending the Income Tax Law",
        (2023, 6, 15), "الجريدة الرسمية No. 24 تابع of 15 June 2023, p. 6-11, 16-17 and 19-21; in force on 16 June 2023, the day after its publication. Official electronic version published by the Egyptian Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2024-03/law_no.30-2023.pdf"),
    loi("loi175-2023", "Law No. 175 of 2023 amending the Income Tax Law",
        (2023, 10, 30), "الجريدة الرسمية No. 43 مكرر (ج) of 30 October 2023, p. 2-3.",
        "https://manshurat.org/content/tdyl-bd-hkm-qnwn-ldryb-l-ldkhl-blqnwn-rqm-175-lsn-2023"),
    loi("loi7-2024", "Law No. 7 of 2024 amending the Income Tax Law",
        (2024, 2, 21), "الجريدة الرسمية No. 7 مكرر (أ) of 21 February 2024, p. 3-4. Read in a reproduction.",
        "https://manshurat.org/content/tdyl-bd-hkm-qnwn-ldryb-l-ldkhl-blqnwn-rqm-7-lsn-2024"),
    # TVA : impôt général sur les ventes et modifications de la loi 67/2016
    loi("loi11-1991", "Law No. 11 of 1991 on the general sales tax",
        (1991, 5, 2), "الجريدة الرسمية No. 18 تابع (أ) of 2 May 1991. Read in the Amiriya compilation of 2009."),
    loi("loi99-1992", "Law No. 99 of 1992 on the health insurance system for students",
        (1992, 7, 30), "الجريدة الرسمية No. 31 تابع of 30 July 1992, p. 3-9; in force the next day. "
        "Gazette scan published by Manshurat Qanuniya.",
        "https://manshurat.org/node/14717"),
    loi("dl86-2012", "Decree-law No. 86 of 2012 on the health insurance system for children below school age",
        (2012, 9, 2), "الجريدة الرسمية No. 35 مكرر (ب) of 2 September 2012, p. 3-5; in force the next day. "
        "Gazette scan published by Manshurat Qanuniya.",
        "https://manshurat.org/node/8103"),
    loi("loi3-2017", "Law No. 3 of 2017 amending the social insurance, health insurance and value added tax laws",
        (2017, 1, 15), "الجريدة الرسمية No. 2 مكرر (ب) of 15 January 2017, p. 4-5; in force the next day. "
        "Facsimile published by the Ministry of Finance.",
        "https://media.mof.gov.eg/mof-prd/qanwn_rqm_3_lsnt_2017_btedyl_bed_ahkam_qanwn_aldrybt_ela_alqymt_almdaft_1fd764a06f.pdf"),
    loi("loi208-2017", "Law No. 208 of 2017 amending the value added tax law",
        (2017, 11, 23), "الجريدة الرسمية No. 47 تابع of 23 November 2017, p. 2-3; in force the next day. "
        "Facsimile published by the Egyptian Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2024-03/vat-law_no.208-2017.pdf"),
    loi("loi13-2020", "Law No. 13 of 2020 amending the value added tax law",
        (2020, 2, 24), "الجريدة الرسمية No. 8 مكرر (ب) of 24 February 2020, p. 2-4; in force the next day. "
        "Facsimile published by the Egyptian Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2024-03/vat-law_no.13-2020.pdf"),
    loi("loi3-2022", "Law No. 3 of 2022 amending the value added tax and stamp duty laws",
        (2022, 1, 26), "الجريدة الرسمية No. 3 مكرر (هـ) of 26 January 2022; in force the next day.",
        "https://manshurat.org/content/tdyl-bd-hkm-qnwny-ldryb-l-lqym-lmdf-wdryb-ldmg-blqnwn-rqm-3-lsn-2022"),
    loi("loi177-2023", "Law No. 177 of 2023 amending the value added tax law",
        (2023, 11, 4), "الجريدة الرسمية No. 44 مكرر (أ) of 4 November 2023, p. 2-5; in force on 5 November 2023. "
        "Facsimile published by the Egyptian Tax Authority.",
        "https://www.eta.gov.eg/sites/default/files/2024-03/vat-law_no.177-2023.pdf"),
    loi("loi157-2025", "Law No. 157 of 2025 amending the value added tax law",
        (2025, 7, 17), "الجريدة الرسمية No. 29 تابع of 17 July 2025; in force the next day.",
        "https://eta.gov.eg/sites/default/files/2025-07/vat-law_no.157.of_.2025.pdf"),
    loi("loi149-2026", "Law No. 149 of 2026 amending the value added tax law",
        (2026, 7, 28), "الجريدة الرسمية No. 30 مكرر (أ) of 28 July 2026; in force the next day; "
        "corrigendum in No. 32 مكرر of 8 August 2026.",
        "https://eta.gov.eg/sites/default/files/2026-08/law.no_.149.of_.2026.pdf"),
    loi("arr66-2017", "Minister of Finance decision No. 66 of 2017 issuing the implementing regulations of "
        "the value added tax law", (2017, 3, 7),
        "الوقائع المصرية No. 55 تابع (أ) of 7 March 2017. Gazette pages published by the Egyptian "
        "Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2024-03/vat-law_no.66-2017.pdf"),
    loi("arr329-2017", "Minister of Finance decision No. 329 of 2017 amending the implementing regulations "
        "of the value added tax law (decision No. 66 of 2017)", (2017, 11, 12),
        "الوقائع المصرية No. 255 تابع (ب) of 12 November 2017, p. 2-3; in force the next day. Gazette "
        "pages published by the Egyptian Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2024-03/vat-law_no.329-2017.pdf"),
    loi("arr24-2023", "Minister of Finance decision No. 24 of 2023 amending the implementing regulations "
        "of the value added tax law", (2023, 1, 11),
        "الوقائع المصرية No. 9 تابع (ب) of 11 January 2023. Gazette pages published by the Egyptian "
        "Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2024-03/vat-law_no.24-2023.pdf"),
    loi("arr417-2025", "Minister of Finance decision No. 417 of 2025 amending the implementing regulations "
        "of the value added tax law (decision No. 66 of 2017)", (2025, 10, 23),
        "الوقائع المصرية No. 237 تابع (ج) of 23 October 2025; in force the next day. Signed copy "
        "published by the Egyptian Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2025-12/mof.decision.no_.417.of_.2025.pdf"),
    loi("arr190-2025", "Minister of Finance decision No. 190 of 2025 amending the implementing regulations "
        "of the value added tax law (decision No. 66 of 2017)", (2025, 5, 20),
        "الوقائع المصرية No. 112 تابع of 20 May 2025, p. 2-4; in force the next day. Pages of the "
        "Waqai' as reproduced by Law Hub.",
        "https://lawhub.info/eg/?p=13428"),
    loi("arr125-2015", "Minister of Finance decision No. 125 of 2015 withdrawing decision No. 120 of 2015 "
        "(health insurance duty on cigarettes, Law No. 99 of 1992)", (2015, 2, 24),
        "الوقائع المصرية No. 44 تابع of 24 February 2015, p. 2. Facsimile hosted by manshurat.org.",
        "https://manshurat.org/node/9636"),
    loi("arr93-2025", "Minister of Finance decision No. 93 of 2025 amending the implementing regulations "
        "of the value added tax law (decision No. 66 of 2017)", (2025, 3, 24),
        "الوقائع المصرية No. 69 تابع of 24 March 2025, p. 3; in force the next day. Page of the "
        "Waqai' as reproduced by a tax adviser's website.",
        "https://michaelnabil.com/wp-content/uploads/2025/04/image-9.jpg"),
    loi("arr337-2019", "Minister of Finance decision No. 337 of 2019 amending the implementing regulations "
        "of the value added tax law (decision No. 66 of 2017)", (2019, 5, 19),
        "الوقائع المصرية No. 114 تابع of 19 May 2019, p. 2. Page of the Waqai' published by the "
        "Ministry of Finance.",
        "https://mof.gov.eg/ar/legislation/legislation-5fe868af7bfc600007cbec34"),
    loi("arr780-2019", "Minister of Finance decision No. 780 of 2019 amending the implementing regulations "
        "of the value added tax law (decision No. 66 of 2017)", (2019, 11, 27),
        "الوقائع المصرية No. 266 تابع (أ) of 27 November 2019, p. 2-4; in force the next day. Pages "
        "of the Waqai' published by the Ministry of Finance.",
        "https://mof.gov.eg/ar/legislation/legislation-5fe868c77bfc600007cbecbf"),
    loi("arr197-2020", "Minister of Finance decision No. 197 of 2020 replacing item 5 of art. 38 bis of the "
        "implementing regulations of the value added tax law", (2020, 4, 7),
        "الوقائع المصرية No. 82 تابع (أ) of 7 April 2020, p. 2-3; in force the next day. Pages of "
        "the Waqai' published by the Ministry of Finance.",
        "https://mof.gov.eg/ar/legislation/legislation-5fe868af7bfc600007cbec36"),
    loi("arr160-2020", "Minister of Finance decision No. 160 of 2020 amending the implementing regulations "
        "of the value added tax law (decision No. 66 of 2017)", (2020, 3, 11),
        "الوقائع المصرية No. 59 تابع (أ) of 11 March 2020, p. 2; in force the next day. Page of the "
        "Waqai' published by the Ministry of Finance.",
        "https://mof.gov.eg/ar/legislation/legislation-5fe868a97bfc600007cbeb76"),
    loi("arr343-2020", "Minister of Finance decision No. 343 of 2020 adding an item to art. 62 of the "
        "implementing regulations of the value added tax law", (2020, 7, 19),
        "الوقائع المصرية No. 163 تابع of 19 July 2020, p. 2; in force the next day. Page of the "
        "Waqai' published by the Ministry of Finance.",
        "https://mof.gov.eg/ar/legislation/legislation-5fe868ab7bfc600007cbebd3"),
    loi("arr594-2020", "Minister of Finance decision No. 594 of 2020 replacing the first paragraph of "
        "art. 75 of the implementing regulations of the value added tax law", (2020, 12, 5),
        "الوقائع المصرية No. 274 تابع (أ) of 5 December 2020, p. 2-3; in force the next day. Pages of "
        "the Waqai' published by the Ministry of Finance.",
        "https://mof.gov.eg/ar/legislation/legislation-57"),
    loi("arr125-2021", "Minister of Finance decision No. 125 of 2021 adding a paragraph to art. 38 of the "
        "implementing regulations of the value added tax law", (2021, 3, 8),
        "الوقائع المصرية No. 55 تابع (هـ) of 8 March 2021, p. 2-3; in force the next day. "
        "Typesetting file of the Waqai' as posted by a law firm.",
        "https://alliedforlegalandtaxadvice.com/wp-content/uploads/2021/01/قرار-رقم-125-لسنة-2021-بعدم-الاعتداد-في-خصم-أو-رد-الضريبة-بالفواتير-الورقية.pdf"),
    loi("arr181-2022", "Minister of Finance decision No. 181 of 2022 replacing art. 38 of the implementing "
        "regulations of the value added tax law", (2022, 4, 20),
        "الوقائع المصرية No. 93 تابع of 20 April 2022, p. 2-3; in force the next day. Typesetting "
        "file of the Waqai' published by the Ministry of Finance.",
        "https://mof.gov.eg/ar/legislation/legislation-45"),
    loi("arr249-2023", "Minister of Finance decision No. 249 of 2023 amending the implementing regulations "
        "of the value added tax law", (2023, 5, 17),
        "الوقائع المصرية No. 109 تابع (ب) of 17 May 2023, p. 2; in force the next day. Page of the "
        "Waqai' as reproduced by Manshurat.",
        "https://manshurat.org/sites/default/files/45-alamiria_2023_249.pdf"),
    loi("arr639-2026", "Minister of Finance decision No. 639 of 2026 amending the implementing regulations "
        "of the value added tax law (decision No. 66 of 2017)", (2026, 11, 5),
        "الوقائع المصرية No. 246 تابع (ب) of 5 November 2026, p. 2-6; in force the next day. Pages of "
        "the Waqai' as reproduced by Law Hub.",
        "https://lawhub.info/eg/?p=20365"),
    loi("arr418-2025", "Minister of Finance decision No. 418 of 2025 on the basis of the value added tax on "
        "construction contracts concluded before Law No. 157 of 2025", (2025, 10, 23),
        "الوقائع المصرية No. 237 تابع (ج) of 23 October 2025. Signed copy published by the Egyptian "
        "Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2025-12/mof.decision.no_.418.of_.2025.pdf"),
    loi("loi148-2019", "Law No. 148 of 2019 on social insurance and pensions",
        (2019, 8, 19), "الجريدة الرسمية No. 33 bis (أ) of 19 August 2019.",
        "https://manshurat.org/node/61247"),
    loi("loi79-1975", "Law No. 79 of 1975 issuing the Social Insurance Law", (1975, 8, 28),
        "الجريدة الرسمية No. 35 (تابع) of 28 August 1975; tables pp. 844-848.",
        "https://manshurat.org/node/30710"),
    loi("dec2437-2021", "Prime Minister's decree No. 2437 of 2021 issuing the implementing regulations of the "
        "Social Insurance and Pensions Law", (2021, 9, 28), "الجريدة الرسمية No. 38 مكرر (ب) of 28 September 2021.",
        "https://manshurat.org/node/74436"),
    loi("loi8-2024", "Law No. 8 of 2024 amending the Social Insurance and Pensions Law",
        (2024, 2, 21), "الجريدة الرسمية No. 7 مكرر (أ) of 21 February 2024, p. 5. Read in a reproduction.",
        "https://manshurat.org/content/tdyl-bd-hkm-qnwn-ltmynt-ljtmy-wlmsht-blqnwn-rqm-8-lsn-2024"),
    loi("loi2-2018", "Law No. 2 of 2018 on the comprehensive health insurance system",
        (2018, 1, 11), "الجريدة الرسمية No. 2 تابع (ب) of 11 January 2018.",
        "https://manshurat.org/node/22914"),
    loi("dec909-2018", "Prime Minister's decree No. 909 of 2018 issuing the implementing regulations of the "
        "Comprehensive Health Insurance Law", (2018, 5, 8), "الجريدة الرسمية No. 18 مكرر (أ) of 8 May 2018.",
        "https://manshurat.org/node/44092"),
    *[{"id": f"nosi-bornes-{a}", "type": "webpage",
       "title": f"Minimum and maximum contribution wage from 1 January {a} (notice of the Authority)",
       "author": [{"literal": "National Organization for Social Insurance (Egypt)"}],
       "issued": {"date-parts": [d]}, "accessed": {"date-parts": [[2026, 12, 9]]}, "language": "ar",
       "URL": u}
      for a, d, u in [
          (2022, [2022, 1, 4], "https://www.nosi.gov.eg/ar/News/Pages/4-1-2022.aspx"),
          (2024, [2023, 12, 17], "https://www.nosi.gov.eg/ar/News/Pages/2023-12-17.aspx"),
          (2026, [2025, 11, 30], "https://www.nosi.gov.eg/ar/News/Pages/2025-11-30.aspx")]],
    # Documents budgétaires
    {"id": "worldbank-p145699", "type": "report",
     "title": "Strengthening Social Safety Net Project (P145699): audited financial statements, 2014/15-2023/24",
     "author": [{"literal": "World Bank"}], "issued": {"date-parts": [[2024]]},
     "note": "Audited \"Fund Accountability Statement\" of the Takāful and Karāma programme.",
     "URL": "https://documents.worldbank.org/en/publication/documents-reports/documentlist?projectid_s=P145699"},
    {"id": "worldbank-icr2024", "type": "report",
     "title": "Strengthening Social Safety Net Project: Implementation Completion and Results Report",
     "author": [{"literal": "World Bank"}], "issued": {"date-parts": [[2024]]}},
    {"id": "ari2025", "type": "report", "title": "Egypt's Takaful and Karama Program",
     "author": [{"literal": "Arab Reform Initiative"}], "issued": {"date-parts": [[2025, 4]]},
     "URL": "https://www.arab-reform.net/wp-content/uploads/2025/04/Egypts-Takaful-and-Karama-program.pdf"},
]
for annee in [2016, 2022, 2023, 2024]:
    REFS.append({"id": f"capmas-services-sociaux-{annee}", "type": "report",
                 "title": f"النشرة السنوية لإحصاءات الخدمات الاجتماعية {annee} (annual bulletin of social services statistics)",
                 "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[annee]]},
                 "language": "ar", "URL": "https://www.capmas.gov.eg/"})
for mois, num, url in [
        ("2019-12", "December 2019", "https://metadata.capmas.gov.eg/"),
        ("2020-07", "July 2020", "https://metadata.capmas.gov.eg/"),
        ("2025-12", "December 2025", "https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=32&Year=2025")]:
    a, m = (int(x) for x in mois.split("-"))
    REFS.append({"id": f"capmas-ipc-{mois}", "type": "report",
                 "title": f"Monthly bulletin of the consumer price index, {num}",
                 "language": "ar" if mois == "2025-12" else "en",
                 "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[a, m]]},
                 "note": "Tables \"Urban Egypt (Fiscal years)\" and \"Urban Egypt (Calendar years)\", indices and inflation rates (base 2018/19 = 100)"
                         + ("; annex 5 \"Inflation Rates Series\"." if mois == "2025-12" else "."),
                 "URL": url})
REFS.append({"id": "capmas-ipc-2022", "type": "report",
             "title": "Monthly bulletin of the consumer price index, 2022",
             "language": "ar", "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[2022]]},
             "note": "Table \"Urban Egypt (Calendar years)\", annex 3/1, indices and inflation rates 2018-2022 (base 2018/19 = 100).",
             "URL": "https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=32&Year=2022"})
for annee, tab in [(2012, "19-1"), (2021, "18-2"), (2024, "17-2")]:
    REFS.append({"id": f"capmas-annuaire-{annee}", "type": "report",
                 "title": f"الكتاب الإحصائي السنوي {annee} (statistical yearbook {annee})",
                 "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[annee]]},
                 "language": "ar",
                 "note": f"National accounts chapter, table {tab} \"الموارد والاستخدامات الكلية للاقتصاد المصري\" "
                         "(GDP at market prices, current prices), based on the Ministry of Planning."
                         + (" Prices chapter, table 9-5 (PDF p. 231): monthly urban consumer price index, "
                            "July 2009-December 2011, base January 2010 = 100." if annee == 2012 else ""),
                 "URL": f"https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=166&Year={annee}"})
for ex, page, url in [
        ("2023/24", 10, "https://mped.gov.eg/adminpanel/sharedFiles/GDP__Note_Eng-2_0ef.pdf"),
        ("2024/25", 18, "https://mped.gov.eg/adminpanel/sharedFiles/%5BGDP_Note_Q4_FY24-25%5D_English_version_-_30_Sept._f39.pdf")]:
    a = 2000 + int(ex[2:4]) + 1
    REFS.append({"id": f"mped-pib-{ex.replace('/', '-')}", "type": "report",
                 "title": f"GDP Note, Q4 and fiscal year {ex}",
                 "author": [{"literal": "Ministry of Planning, Economic Development and International Cooperation (Egypt)"}],
                 "issued": {"date-parts": [[a]]}, "language": "en",
                 "note": f"Table 3 \"GDP at market prices\", fiscal year {ex}, current prices (PDF p. {page}); preliminary estimate.",
                 "URL": url})
for debut in range(2015, 2027):
    ex = f"{debut}/{str(debut + 1)[2:]}"
    REFS.append(mof(f"bayan{debut}", f"البيان المالي عن مشروع الموازنة العامة للدولة {ex} (budget financial statement {ex})",
                    debut, "Table \"الدعم والمنح والمزايا الاجتماعية\"; section \"مخصصات الأمان الاجتماعي\".",
                    "https://mof.gov.eg/ar/financial-data/citizens-budget"))
# éditions anciennes (archives Wayback de mof.gov.eg) : réalisé 2008/09, 2010/11-2012/13
for debut, stamp, chemin in [
        (2010, "20110409140809", "Mwazna2010-2011/Financial_statement10-11.pdf"),
        (2012, "20120812225854", "budget2012-2013/Financial_statement12-13.pdf"),
        (2013, "20130512022645", "budget2013-2014/Financial_statement13-14.pdf"),
        (2014, "20140801084215", "budget2014-2015/Financial_statement14-15.pdf")]:
    ex = f"{debut}/{str(debut + 1)[2:]}"
    REFS.append(mof(f"bayan{debut}", f"البيان المالي عن مشروع الموازنة العامة للدولة {ex} (budget financial statement {ex})",
                    debut, "Table \"المصروفات والإيرادات\" (actual columns, فعلى); table of the evolution of "
                    "tax revenue. Internet Archive copy of the Ministry of Finance website.",
                    f"https://web.archive.org/web/{stamp}/http://www.mof.gov.eg/MOFGallerySource/Arabic/{chemin}"))
REFS.append(mof("bayan2011", "البيان المالي عن مشروع الموازنة العامة للدولة 2011/12 (budget financial statement 2011/12)",
                2011, "Actual column (فعلى) 2009/10: table 21 \"المصروفات والإيرادات\" (PDF p. 142), "
                "tables 38-42 of tax revenue (PDF p. 193-203). Copy hosted by manshurat.org; not found on "
                "the Ministry of Finance website or its archives.",
                "https://manshurat.org/node/11050"))
REFS.append({"id": "mof-monitor-2010-06", "type": "report",
             "title": "The Financial Monitor, June 2010",
             "author": [{"literal": "Ministry of Finance (Egypt)"}], "issued": {"date-parts": [[2010, 6]]},
             "language": "en",
             "note": "Table of the cost of petroleum subsidies by product, 2007/08 and 2008/09, from the EGPC "
                     "annual reports (PDF p. 48). Internet Archive copy of the Ministry of Finance website.",
             "URL": "https://web.archive.org/web/20160826175622/http://mof.gov.eg/MOFGallerySource/English/PDF/Monitor%20June%202010.pdf"})
REFS.append({"id": "mof-monitor-2009-09", "type": "report",
             "title": "The Financial Monitor, September 2009",
             "author": [{"literal": "Ministry of Finance (Egypt)"}], "issued": {"date-parts": [[2009, 9]]},
             "language": "en",
             "note": "Table I.4.1 \"Actual Petroleum Products Subsidies\", 2007/08 and 2008/09, from the EGPC "
                     "annual reports (PDF p. 48). Internet Archive copy of the Ministry of Finance website.",
             "URL": "https://web.archive.org/web/20160822093754/http://mof.gov.eg/MOFGallerySource/English/Reports/September2009/Sep%202009%20Monitor.pdf"})
REFS.append({"id": "mof-rapport-mensuel-2012-02", "type": "report",
             "title": "The Financial Monthly Report, February 2012",
             "author": [{"literal": "Ministry of Finance (Egypt)"}], "issued": {"date-parts": [[2012, 2]]},
             "language": "en",
             "note": "Table 11 \"Budget Sector: Summary of Main Budget Operations\", actual columns 2006/07-2010/11 "
                     "(2009/10 preliminary) (PDF p. 32); table 14 \"Expenditures Breakdown\", subsidies to EGPC and GASC (PDF p. 38). Internet Archive copy of the Ministry of Finance website.",
             "URL": "https://web.archive.org/web/20120416235344/http://www.mof.gov.eg/MOFGallerySource/English/Reports/monthly/2012/Feb2012/full%20version.pdf"})
for id_, num, annee, mois, note, url in [
        ("imf-cr10-94", "10/94", 2010, 4,
         "Article IV consultation 2010. P. 9, note 3: one-off transactions of the 2008/09 budget outturn; box III \"Energy subsidies in Egypt\" (PDF p. 23).",
         "https://www.imf.org/external/pubs/ft/scr/2010/cr1094.pdf"),
        ("imf-cr15-33", "15/33", 2015, 2,
         "Article IV consultation 2014. Box \"GCC Assistance FY13/14\" (p. 51); table 4 \"Budget Sector "
         "Operations\" (p. 28); p. 11, note 1 (special deposits of 1991 counted as grants by the authorities).",
         "https://www.imf.org/external/pubs/ft/scr/2015/cr1533.pdf")]:
    REFS.append({"id": id_, "type": "report", "title": f"Arab Republic of Egypt: Staff Report for the Article IV Consultation (Country Report No. {num})",
                 "author": [{"literal": "International Monetary Fund"}],
                 "issued": {"date-parts": [[annee, mois]]}, "language": "en", "note": note, "URL": url})
REFS.append({"id": "cbe-msb-2012-07", "type": "report", "title": "Monthly Statistical Bulletin, July 2012",
             "author": [{"literal": "Central Bank of Egypt"}], "issued": {"date-parts": [[2012, 7]]},
             "language": "en",
             "note": "Table 41 \"Domestic Price Indicators\" (PDF p. 70): monthly and year-on-year changes of the "
                     "urban consumer price index, July 2011-June 2012. Internet Archive copy (15 June 2023).",
             "URL": "https://www.cbe.org.eg/-/media/project/cbe/listing/monthly-statistical-bulletin/bulletin/july/july-2012_472.pdf"})
REFS.append({"id": "capmas-ipc-2012", "type": "report",
             "title": "النشرة الشهرية للأرقام القياسية لأسعار المستهلكين (monthly bulletin of the consumer price index), January-June 2012",
             "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[2012]]}, "language": "ar",
             "note": "Six monthly bulletins, PDF p. 7, table \"الرقم العام\", urban Egypt (حضر الجمهورية), "
                     "base January 2010 = 100 (scans).",
             "URL": "https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=32&Year=2012"})
REFS.append({"id": "capmas-ipc-2016-07", "type": "report",
             "title": "النشرة الشهرية للأرقام القياسية لأسعار المستهلكين (monthly bulletin of the consumer price index), July 2016",
             "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[2016, 8]]}, "language": "ar",
             "note": "Annex 4/4, PDF p. 59: index and inflation rate by fiscal year 2011/12-2015/16, urban Egypt "
                     "(حضر الجمهورية ; the English heading wrongly says « Rural »), base January 2010 = 100 "
                     "(scan, read on the image).",
             "URL": "https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=32&Year=2016&Month=7"})
REFS.append({"id": "capmas-ipc-2013-06", "type": "report",
             "title": "النشرة الشهرية للأرقام القياسية لأسعار المستهلكين (monthly bulletin of the consumer price index), June 2013",
             "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[2013, 7]]}, "language": "ar",
             "note": "Annex 4/4, PDF p. 61: index and inflation rate by fiscal year 2008/09-2012/13, urban Egypt, "
                     "base January 2010 = 100 (scan, read on the image).",
             "URL": "https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=32&Year=2013&Month=6"})
REFS.append({"id": "capmas-ipc-2015-06", "type": "report",
             "title": "النشرة الشهرية للأرقام القياسية لأسعار المستهلكين (monthly bulletin of the consumer price index), June 2015",
             "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[2015, 7]]}, "language": "ar",
             "note": "Annex 4/4, PDF p. 61: index by fiscal year 2010/11-2014/15, urban Egypt, base January 2010 = 100; "
                     "annex 1/3, PDF p. 51: monthly index. The 2014/15 column (160.8, 13.4 %) is the average of "
                     "January-June 2015 only; the July 2016 bulletin gives 157.4 and 11.0 %.",
             "URL": "https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=32&Year=2015&Month=6"})
for ex, node, note, url in [
        ("2010-11", "11055", "Economic classification of revenue (PDF p. 55, printed p. 26), with the restated "
         "comparative column 2009/10.", "https://manshurat.org/node/11055"),
        ("2011-12", "11056", "Presidential decree-law No. 99 of 2012 approving the closing account, signed on "
         "6 December 2012; art. 2-4 (expenditure and revenue by chapter, to the pound) (scan).",
         "https://manshurat.org/node/11056"),
        ("2012-13", "11057", "Presidential decree-law No. 108 of 2013 (handwritten number, read on the image) "
         "approving the closing account, signed on 28 November 2013; art. 2-4 (expenditure and revenue by "
         "chapter, to the pound) (scan).", "https://manshurat.org/node/11057"),
        ("2013-14", "11058", "Published in the Official Gazette no. 47 bis (a) of 23 November 2014. Table 1 (PDF p. 7); "
         "economic classification of revenue, grants (PDF p. 49, printed p. 32).", "https://manshurat.org/node/11058")]:
    a = int(ex[:4])
    REFS.append({"id": f"mof-hisab-{ex}", "type": "report",
                 "title": f"الحساب الختامي للموازنة العامة للدولة {a}/{a + 1} (closing account of the state budget {a}/{str(a + 1)[2:]})",
                 "author": [{"literal": "Ministry of Finance (Egypt)"}], "issued": {"date-parts": [[a + 1]]},
                 "language": "ar", "note": note + " Copy hosted by manshurat.org.", "URL": url})
REFS.append({"id": "ahram-2013-14", "type": "article-newspaper",
             "title": "701.5 مليار مصروفات و456.8 إيرادات.. ننشر تفاصيل الحساب الختامي لعام 2013/2014",
             "container-title": "بوابة الأهرام (Ahram Gate)", "language": "ar",
             "note": "Breakdown of the grants of 2013/14 from the closing account. Internet Archive copy (2015).",
             "URL": "https://gate.ahram.org.eg/News/557693.aspx"})
REFS.append({"id": "eta-recueil-2018", "type": "report",
             "title": "قانون الضريبة على الدخل الصادر بالقانون رقم 91 لسنة 2005 ولائحته التنفيذية طبقاً لآخر التعديلات (Income Tax Law No. 91 of 2005 and its executive regulation, as last amended)",
             "author": [{"literal": "Egyptian Tax Authority"}], "issued": {"date-parts": [[2018, 8, 15]]},
             "language": "ar",
             "note": "Second edition, 15 August 2018: the articles of the law up to Law No. 158 of 2018, each with "
                     "a footnote giving the amending text and the former wording. Compilation by the Authority, not "
                     "the Gazette. Internet Archive copy (21 September 2018).",
             "URL": "http://web.archive.org/web/20180921143955/http://www.incometax.gov.eg:80/inst/law91/law91-exts-v2.pdf"})

# Références versées depuis les notes documentaires (blocs ```json, contrôlés par
# ppg-references-merge-check) : un fichier par note dans scripts/references/.
for _f in sorted((Path(__file__).resolve().parent / "references").glob("*.json")):
    REFS += json.loads(_f.read_text(encoding="utf-8"))
_ids = [r["id"] for r in REFS]
assert len(_ids) == len(set(_ids)), sorted({i for i in _ids if _ids.count(i) > 1})

SORTIE.write_text(json.dumps(REFS, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(REFS), "références →", SORTIE.relative_to(SORTIE.parent.parent))
