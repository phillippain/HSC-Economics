import html,sys
from icons import ICON,tag,legend
CSS='<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;700;800&display=swap" rel="stylesheet"><style>body{margin:0;font-family:Manrope,Arial,sans-serif;color:#0b1330;background:#fff}h2{font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:%(c)s;margin:22px 4px 10px;border-bottom:2px solid %(c)s;padding-bottom:6px}h2:first-child{margin-top:4px}.g{display:grid;grid-template-columns:1fr 1fr;gap:10px}a{display:block;text-decoration:none;background:#f3f5fa;border:1px solid #c9d2e4;border-left:6px solid %(c)s;border-radius:10px;padding:11px 14px}a.t{border-left-color:#ffd24a}a:hover,a:focus{background:#e3eafb;border-color:#1c3fb0}b{display:block;font-size:15px;font-weight:800;color:#0b1330}i{display:block;font-style:normal;font-size:12px;font-weight:700;color:%(c)s;text-transform:uppercase;letter-spacing:.06em}a.t i{color:#8a6a00}a.x{background:#fff;border:2px solid %(c)s;border-left-width:6px;padding:10px 13px}a.x i{color:%(c)s}a.x:hover,a.x:focus{background:#f1e7f8}a.k{display:flex;align-items:center;gap:9px;padding:9px 10px}a.k i{font-size:10.5px;letter-spacing:.02em;white-space:nowrap}a.k b{font-size:14px;line-height:1.25}.ic{flex:0 0 30px;width:30px;height:30px;border-radius:8px;background:%(c)s;display:flex;align-items:center;justify-content:center;font-style:normal}.ic svg{width:18px;height:18px}.tx{min-width:0}.lg{display:flex;flex-wrap:wrap;gap:6px 18px;margin:2px 4px 14px;font-size:12px;color:#334}.lg span{display:flex;align-items:center;gap:7px}.lg .ic{flex:0 0 26px;width:26px;height:26px;border-radius:7px}.lg .ic svg{width:15px;height:15px}.lg b{color:%(c)s;text-transform:uppercase;letter-spacing:.06em}</style>'
# What to do first in each tool. Shown under the tool's name on the four topic pages. A longer address (with #...) wins.
HOW={
 'hsc-question-finder-site/':'Tick a dot point, answer a past question, then show the marking criteria.',
 'glossary/':'Look up a term, or test yourself with the flashcards.',
 'evidence-finder/':'Choose a dot point and note one dated statistic for your next essay.',
 'economy-at-a-glance/':'Copy the latest figures, with their dates, into your notes.',
 'chain-builder/':'Pick an event and build the cause and effect, one link at a time.',
 'mind-map/':'Click a topic to see what it connects to.',
 'macro-diagram-lab/#d=fx':'Shift demand or supply for the dollar, then copy the sentence that explains it.',
 'macro-diagram-lab/':'Move a curve, read the sentence, then try the scenarios.',
 'diagram-lab/':'Set a tariff, quota or subsidy and predict what changes.',
 'protection-explainer/':'Move the tariff and see who gains and who loses.',
 'policy-simulator/':'Set the cash rate and the budget, then see what happens.',
 'calculation-trainer/#skill=bop':'Do five questions. The working is shown after each one.',
 'calculation-trainer/#skill=nfl':'Do five questions on net foreign liabilities, with the working shown.',
 'calculation-trainer/':'Choose a skill and do five questions, with the working shown.',
 'multiple-choice-drill/':'Do 10 questions, then use Not yet right to repeat your mistakes.',
 'essay-builder/':'Choose a question and plan it step by step.',
 'writing-tools/':'Choose the skill you want to improve. Start with the paragraph tools.',
 'bop-explorer/':'Sort 8 transactions, then trace one shock through the accounts.',
 'exchange-rate-explorer/':'Choose a shock, predict the result, then compare four systems.',
 'trade-then-now/':'Guess the top customer in each year, then compare two years.',
 'debt-or-equity/':'Sort 8 deals, then predict what moves the total.',
 'deficit-judge/':'Weigh at least six cards, then write a judgement.',
 'games/balancing-act/':'Game: keep the balance of payments steady as shocks arrive.',
 'games/float/':'Game: trade the dollar as news breaks. Say why before you trade.',
 'games/rate-call/':'Game: run the Reserve Bank for eight meetings.',
}
def how(url):
    if not url.startswith(G): return ''
    k=url[len(G):]
    k=k if k in HOW else k.split('#')[0]
    return '<small>%s</small>'%html.escape(HOW[k]) if k in HOW else ''
def page(colour,sections,icons=False,key=False):
    o=[CSS%{'c':colour}+'<style>small{display:block;font-size:12.5px;font-weight:500;line-height:1.3;color:#3b4663;margin-top:2px}.g{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}@media(max-width:520px){a{padding:6px 7px!important}a.k{gap:7px!important}.ic{flex:0 0 20px!important;width:20px!important;height:20px!important}.ic svg{width:13px!important}.g{gap:7px}h2{margin:15px 2px 8px}i{display:none!important}b{font-size:13px;line-height:1.2}small{font-size:11.5px;line-height:1.25}}@media(max-width:335px){small{display:none}}</style>']
    if key: o.append(legend())
    for title,cards in sections:
        o.append('<h2>%s</h2><div class="g">'%html.escape(title))
        for kind,label,url,*_ in cards:
            cls=' class="t"' if kind=='Tool' else (' class="x"' if kind in ('Explainer','Topic page') else '')
            if not url.startswith('http'): url='https://drive.google.com/file/d/%s/view'%url
            if icons and kind in ICON:
                cls=(cls[:-1]+' k"') if cls else ' class="k"'
                if kind in ('Explainer','Topic page'): cls=' class="x k"'
                o.append('<a%s target="_blank" href="%s"><span class="ic">%s</span><span class="tx"><i>%s</i><b>%s</b>%s</span></a>'%(cls,url,ICON[kind],tag(kind),html.escape(label),how(url)))
            else:
                o.append('<a%s target="_blank" href="%s"><i>%s</i><b>%s</b></a>'%(cls,url,kind,html.escape(label)))
        o.append('</div>')
    return ''.join(o)
G='https://phillippain.github.io/HSC-Economics/'
SITE='https://sites.google.com/education.nsw.gov.au/hsceconomics-at-sscbwb/'
def EX(label,path): return ('Explainer',label,SITE+path)
def CD(key,wb): return ('Live chart','Charts and data (Workbook %s)'%wb,SITE+key+'/charts-and-data')
def XT(key,wb): return ('Extension','Extension activities (Workbook %s)'%wb,SITE+key+'/extension')
BK=('Notes','Year 12 course booklet 2027','11oIW8P_w3M4OaSkbQranNN04T2t5EAK1','page') # the booklet PDF, shared drive > Course Booklet; replace the file in place so the link stays
T2=[
 ('Whole topic',[BK,('Slides','Topic 2 slides 2027','1PbN0OrqqpeHtc2rLSsMew1D2pikbYypu'),('Workbook','Topic 2 student workbook 2027','10JzQoUjAlWBHPfJo4zzZqOSzV5QzHRuF'),('Practice','Past HSC questions: Topic 2 booklet','14hfU1CKiN-r0X0OYx9iznaBwDD_5KeDd'),('Tool','Question Finder',G+'hsc-question-finder-site/'),('Tool','Glossary',G+'glossary/'),('Tool','Multiple Choice Drill',G+'multiple-choice-drill/#top=T2','page'),('Tool','Chain Builder',G+'chain-builder/','page'),('Tool','Extended Response Builder',G+'essay-builder/','page'),('Tool','Writing tools',G+'writing-tools/','page')]),
 ('Trade and financial flows',[EX('Trade and financial flows explainer','topic-2/trade-financial-flows/vcd'),CD('topic-2/trade-financial-flows/vcd','2.1'),XT('topic-2/trade-financial-flows/vcd','2.1'),('Worksheet','Trade and financial flows worksheet','1-0PILlyynTVNmiJjfQR2csZTRNbyY1dD'),('Tool','Economy at a Glance',G+'economy-at-a-glance/'),('Tool','Trade Then and Now',G+'trade-then-now/','page'),('Tool','Debt or Equity?',G+'debt-or-equity/','page')]),
 ('Balance of payments',[EX('Balance of payments explainer','topic-2/trade-financial-flows/balance-of-payments'),CD('topic-2/trade-financial-flows/balance-of-payments','2.2'),XT('topic-2/trade-financial-flows/balance-of-payments','2.2'),('Exam question','Two sample essays: 2012 HSC Q25 balance of payments','1ObcxU_EyEOijwNg5PuaKYuEzK01Qmv9g'),('Tool','Balance of Payments Explorer',G+'bop-explorer/'),('Tool','Calculation Trainer: balance of payments',G+'calculation-trainer/#skill=bop','page'),('Tool','Balancing act',G+'games/balancing-act/','page'),('Notes','Balance of payments class summary','1aek6aiT8QglOBDf51nWKKOPvj5oD-pW0'),('Notes','Structure of the BOP and its transactions','1WBGuI5SH2b0XieK10iBQpfhVYWhogaF9'),('Activity','BOP classification activity','1I8XJht3zAR0WlE30qlEav2SASD2AYO_O'),('Diagram','Trends in the balance of payments','1E3ZB9s6r_TglS3u-ZwTePeH_1wH22pn7'),('Diagram','The CAD continuum','1eXzWhszzq0OAU5ASN1Q_vS5KsTa3gPGt'),('Diagram','The BOP and the exchange rate','1Zubc1iE-j7pxDq2PYZEo-oerUsXK_vF6')]),
 ('Exchange rates',[EX('Exchange rates explainer','topic-2/exchange-rates'),CD('topic-2/exchange-rates','2.3'),XT('topic-2/exchange-rates','2.3'),('Tool','Exchange Rate Explorer',G+'exchange-rate-explorer/'),('Tool','Macro Diagram Lab',G+'macro-diagram-lab/#d=fx'),('Tool','Float',G+'games/float/','page'),('Slides','Exchange rates slides 2026','1qiJKH61hJITXafmMgsg58QJDXo7G8A66'),('Diagram','Floating exchange rate','14Te1Bz7jTxwxo0LtwoANlvL0xj-4ud7t'),('Diagram','Fixed exchange rate','1V-8JEnAPPlCuqoGjD-Q9mS3ZYr8aE8HB'),('Diagram','RBA dirty float','1xa4qc4_6FFkSOX1duaFiKPY-ILhR4AeO'),('Diagram','RBA intervention: appreciation','1dl396zTdJlAvouNDUVDRkDit0hy3Svux'),('Diagram','Currency appreciation','1QlsoetGjh0uCcq_8TG6IDPwAgk6aYOE5'),('Diagram','Currency depreciation','1Uq48izCLo8ijMIfa3-JIPd3QusSt9BZf')]),
 ('Free trade and protection',[EX('Protection explainer','topic-2/free-trade-protection/protection-overview'),('Tool','Protection Diagram Lab',G+'diagram-lab/'),('Tool','Who Wins from Protection',G+'protection-explainer/'),('Slides','Protection slides 2026','1CiEDHfYCdcAHhylErzne_gMzfE1SUubR'),('Worksheet','Free trade and protection worksheet','1dbxoDfuHhY-a87hdnXBO58oMQFc-9Az_'),('Practice','Protection: past HSC questions','1AHS60m7bPJGTELwI1Kaq4bHXOewZXMNz'),('Diagram','Effect of a tariff reduction','1MDRNC0GIB_p0MvW0oYWdiL_CzAj2CeVt')]),
]
t2=page('#0e8a8a',T2,icons=True,key=True)
open('topic-2.html','w').write(t2)
QF=('Tool','Question Finder',G+'hsc-question-finder-site/'); GL=('Tool','Glossary',G+'glossary/'); EF=('Tool','Evidence Finder',G+'evidence-finder/'); MD=('Tool','Macro Diagram Lab',G+'macro-diagram-lab/'); CH=('Tool','Chain Builder',G+'chain-builder/'); CT=('Tool','Calculation Trainer',G+'calculation-trainer/'); PS=('Tool','Policy Simulator',G+'policy-simulator/'); EG=('Tool','Economy at a Glance',G+'economy-at-a-glance/')
T1=[
 ('Whole topic',[BK,('Slides','Topic 1 slides 2027','1uRh4vYEgJJ9VBx3dept6wnSKJJM1L-FN'),('Workbook','Topic 1 student workbook 2027','1xbE-JsIcnLGCGrjw_HvrsnLbv1oAe690'),('Workbook','Plain English workbook 2027','1BEuwPpEqwrHVaVEYqOm8JPkn3cJd-anY'),('Notes','Paff booklet: The Global Economy','1mTSMPPiEow13-j__JpF3FLybFvmXc7zz'),('Practice','Topic 1 check-in multiple choice quiz','1tD-Jxb7pLLJXIPgYQm8Hq0hjrZiDcBAp'),QF,GL,('Tool','Topic Map',G+'mind-map/'),('Tool','Multiple Choice Drill',G+'multiple-choice-drill/#top=T1','page'),('Tool','Extended Response Builder',G+'essay-builder/','page'),('Tool','Writing tools',G+'writing-tools/','page')]),
 ('International economic integration',[EX('International economic integration explainer','topic-1/international-economic-integration'),('Notes','International economic integration booklet','1R43oVdZ0gvAIVY4Kh47N9SYzExC9cz6o'),('Chart','The world economy in 2025','1rwFFhF4qU9fNbaSKq53pwVAVJ8Uq07hA'),('Chart','IMF real GDP growth projections 2025','1fVjQrD03Gk2zat0SiJEfNOgtrLFPP9NP'),('Chart','World financial markets','1RF3AftbTLxH_xF4Ym9CH7ROvEXgYqpXj'),('Chart','Biggest stock exchanges','1QAM9VlnAlyGYWkJpeAIvPEBMllW-2ORq'),('Chart','Top financial centres','1Ec7kZJfbNj6x60H6Od6bqMvz5CrbKV9y'),('Chart','Billion dollar companies','1jyX48M2dpMaLVGMR37uOY4fVurv6ngi5'),('Chart','Stock market participation','1SE6kL8vbTHKOe3iOTPuCbtf6pPdPUhrl')]),
 ('Trade, financial flows and foreign investment',[('Activity','Opportunity cost activity: the basis of free trade','1wOTxN4ft2dSqpMN046rP5QJtsidq5exo'),('Notes','Trade agreements','1E724QumKrhMbo7wRc-8U4LD_YRSZcJBp'),EF]),
 ('Protection',[EX('Protection explainer','topic-1/protection'),EX('Methods of protection','topic-1/protection/methods'),EX('Tariffs','topic-1/protection/methods/tariffs'),EX('Quotas','topic-1/protection/methods/quotas'),EX('Subsidies','topic-1/protection/methods/subsidies'),EX('Local content rules','topic-1/protection/methods/local-content-rules'),EX('Export incentives','topic-1/protection/methods/export-incentives'),('Tool','Protection Diagram Lab',G+'diagram-lab/'),('Tool','Who Wins from Protection',G+'protection-explainer/'),('Notes','Trade, tariffs and the global economy','1ltULLjW6ty_nkuw3V2_GHXTPU_yY-MtQ'),('Diagram','Imposition of a tariff','14M0YuJ9VXPTBr5NBkfL3arH8La07WIKz'),('Diagram','Imposition of a subsidy','1kvy8OSTvd51yA2B5157iqauhJewBB_12'),('Diagram','Imposition of a quota','14wrgRl4ll-CBJ3NnrGaJGbz2VRTDk-Vr'),('Diagram','Tariff, subsidy and quota combined','1cMdrVZ-cTzeNXE6bwYLQTkjqa8Z6Kgch'),('Diagram','Blank protection curves to practise on','13d0nEedhFlbrztQXyz4MLl7K8m6Ne0UY'),('Notes','Local content quotas','1yuwam8GTgvJ9jU4xk9IvpmZu2FMM-y1m'),('Practice','Protection practice questions','1rE4fu8aU2eqw893T6SKnwIIR3BlxRUC7'),('Practice','Protection questions from trial exams','1DNgCMwuNHIhuWd4bFy6M7OuNc4eGqXcn')]),
 ('Globalisation, development and case studies',[EX('Globalisation and development explainer','topic-1/globalisation-and-economic-development'),EX('China case study explainer','topic-1/country-case-studies'),('Case study','China case study update','1uMoxqxoqoXaNOGF0PqHsc7U3gWAdOyyA'),('Chart','The size of China\'s economy','12Yg0ZrN28H4j8pAP-NCXhiH8RqehRisn'),CH,EF,QF]),
]
t1=page('#2447d6',T1,icons=True,key=True)
T3=[
 ('Whole topic',[BK,('Notes','Paff booklet: Economic Issues','1MKbOyKwWomh1Y9B4HqLiTMcBIlkZcDr6'),('Practice','Section III practice question','1oXXOwzrAR6eQZxOuV1cOY1TFQTmMWa1-'),QF,GL,EF,EG,('Tool','Multiple Choice Drill',G+'multiple-choice-drill/#top=T3','page'),CH+('page',),('Tool','Extended Response Builder',G+'essay-builder/','page'),('Tool','Writing tools',G+'writing-tools/','page')]),
 ('Economic growth',[EX('Economic growth explainer','topic-3/economic-growth'),MD,CT,('Slides','Economic growth slides','1l22nlEbb1P3YLrRlOuy-Oy3op8Y4Kbgt'),('Activity','Sources of economic growth','1xxpE53y8McFYUwsqhvkAi511miTrlMZ1'),('Activity','Circular flow of income: AD, k and the change in Y','1FYVraJqjZwHBPwo8P9ot5FS_kj82RBmO'),('Worksheet','The multiplier worksheet','1pFIyGD7UdYhINqEHnQqCWl-T1qOQlLYm'),('Notes','Calculating the simple multiplier','1BKbb4Pxkxrl1MjmDAvtQ9evsiYKq3i3G'),('Notes','Solving for income: worked example','1Jhv8TmSlcsYsZVj4OWbdG1HdXB2x9rq_'),('Diagram','Aggregate supply and economic growth','1xLHChPgj4ZyKRaMf_UobIMHYDGTn9JoW'),('Practice','Economic growth practice questions','1FlSVISqi9gFieJgAN9bZI3GMSryr-AUX')]),
 ('Unemployment',[('Slides','Unemployment slides','1iizFjMtvHQ9kI1VMBUKXuvIZwGXAv_yz'),('Worksheet','Economic and social impacts of unemployment','1ixt5g42IfeQ407ZkXpvsyuKPqhCNfMDN'),('Practice','Unemployment, labour markets and growth: multiple choice','1aMo4tXfenXcszwUp9LZXlKHg4qe42Wpn'),('Practice','Full employment and external stability practice question','18CMBcFznUpYN9qP0VxxXN_UeLu61dR3G')]),
 ('Inflation',[EX('Inflation explainer','topic-3/inflation'),('Slides','Inflation slides 2026','1rOmb1GhvhfSQZO2cwWtFriMz0I45-jNs'),('Diagram','Demand-pull inflation','17ymTEyCzJRUYpQZwlZN_JuGLh3lL-dQm'),('Diagram','Cost-push inflation','1z3-1Zw8xLQQ01sriFe6WnGLfNgBcpolQ'),('Practice','Inflation multiple choice and short answer','13ST4cIIfc-H20XRcr3RHF2Sl6qXeqWP3')]),
 ('External stability',[EX('External stability explainer','topic-3/external-stability'),CD('topic-3/external-stability','2.4'),XT('topic-3/external-stability','2.4'),('Workbook','Topic 2 workbook 2027: section 2.4, pages 34 to 44','10JzQoUjAlWBHPfJo4zzZqOSzV5QzHRuF'),('Slides','Topic 2 slides 2027: slides 52 to 66','1PbN0OrqqpeHtc2rLSsMew1D2pikbYypu'),('Notes','External stability: notes and activities','1bNFPjWgRYSrytXEqHeqWX7jZK07dftXj'),('Worksheet','External stability worksheet','1cfP8pLj11AjHTFvVSiX0v2nt2forCT1x'),('Tool','Is the Deficit a Problem?',G+'deficit-judge/','page'),('Tool','Debt or Equity?',G+'debt-or-equity/','page'),('Tool','Calculation Trainer: net foreign liabilities',G+'calculation-trainer/#skill=nfl','page'),('Tool','Balance of Payments Explorer',G+'bop-explorer/'),('Tool','Exchange Rate Explorer',G+'exchange-rate-explorer/')]),
 ('Distribution of income and wealth',[EX('Income and wealth distribution explainer','topic-3/distribution-of-income-wealth'),('Slides','Income and wealth distribution slides 2026','1jynBvZcA4QNXlhhM-CsaxGmJPHtfgLsS'),('Worksheet','Income and wealth distribution worksheet','1Ph_Z6aCAlb11nwtxRlsX0zIAoph0-lmT'),('Notes','Distribution of income and wealth notes','1jh5haurf5VFqBA_80WoxPXTgzw39f3Rb'),('Chart','Australian income and wealth distribution 2023','1u56hLGRusc8iEW8G9fIGtwIV1G_J4lv5')]),
 ('Environmental sustainability',[EX('Environmental sustainability explainer','topic-3/environmental-sustainability'),('Slides','Environmental management slides','1lHR-bimX2HcX7GKvwxRKSu98yGNXC7g9'),('Worksheet','Environmental management worksheet 2026','1vktbiI-7vKNzzRcMXbhIRtj06wyx4Jir'),('Practice','Environment practice short answer','1tbwhU8uzjH3-uRZQjGZ2P5L3wmg0hZbh')]),
]
t3=page('#d9822b',T3,icons=True,key=True)
M4='topic-4/macroeconomic-policies/'; N4='topic-4/microeconomic-policies/'
T4=[
 ('Whole topic',[BK,EX('Macroeconomic policies explainer',M4+'macro-policies-overview'),EX('Microeconomic policies explainer',N4+'micro-policies-overview'),('Workbook','Macroeconomic policies student booklet','1AhZNQBMvwkoU68WPK1iJ0KLNJAEeqSA8'),PS,CH,QF,GL,EF,('Tool','Multiple Choice Drill',G+'multiple-choice-drill/#top=T4','page'),('Tool','Extended Response Builder',G+'essay-builder/','page'),('Tool','Writing tools',G+'writing-tools/','page')]),
 ('Fiscal policy',[EX('Fiscal policy explainer',M4+'fiscal-policy'),EX('2026 Budget explainer',M4+'fiscal-policy/2026-budget'),EX('Tax Models explainer',M4+'tax-models'),('Workbook','Macroeconomic policies booklet: part 1','1fG6-WIDgUQPH2S_pSv8FyVQK0Ops4xX6'),('Notes','Ken Henry tax reform article','1WVPxNhrokJyRjxxWY6jbtFUSdd-M-dWr'),('Chart','Government debt around the world','1beeeAHDydzC-Vw6RuaAUOME6OoRoyncY'),('Practice','2025 Federal Budget multiple choice','1dDZCNvuwDf8OJu5mFPIaz6z2uezb6hMJ'),('Practice','2025 Federal Budget short answers','1QXvwoc_DI3TQbdpj-o7Yi3ndOIqK-Gpj')]),
 ('Monetary policy',[EX('Monetary policy explainer',M4+'monetary-policy'),('Tool','Rate call',G+'games/rate-call/','page'),('Slides','Monetary policy slides','1I-Rk31dk3F_2DNmhkKfeN_nMKoRD0eid'),('Workbook','Monetary policy student booklet','1rPg-a5hb1oG8i0BcjYlkz1MJBYruHURx'),('Notes','The cash rate and ample reserves explainer','1xhg9BhFYeIdCSFz0vi8EmoV2SkRVPyCb'),('Notes','Unconventional monetary policy explainer','1kbM9slAqMcgf565SLgRn_jgbMO1YpZGN'),('Notes','Uncertainty about the stars: RBA article, student edition','15hdosrRRhmkvOcEy_SkronzL7JR4Zv3T'),('Practice','Monetary policy multiple choice and short answer','1HFxdW4Qqi1VA2j7J4FnTTJG8aK5hApfY')]),
 ('Microeconomic policies',[EX('Microeconomic policies explainer',N4+'micro-policies-overview'),EX('Micro reform timeline',N4+'micro-reform-timeline'),('Slides','Microeconomic policies slides 2026','1EGwxOptNayJgljuehA_mwuuoTmz-AqSt'),('Workbook','Microeconomic policies booklet 2026','12osGus3c4i3G_qGltQtmGLXT8i4JvASZ'),('Notes','Recent microeconomic policies','1Il48sJ7LE-usVuH5Va4VtDpsnN3VkaeR'),('Notes','Reform aftershocks','1UZNtqIBuRM63_tLeC-QuMiqgq2k1fdH0'),('Notes','Division 296 as microeconomic reform','1et6u7l8CmB9SWIhEMI_RVydQB8iQEr0n'),('Practice','Practice microeconomic reform questions','1ucLYqbbnIjGTDkeGT8DK_OYtF7DJGDpB'),('Practice','Microeconomic reform quiz','1hVYNeFJsck5IfOv4-Pp1AeB_CQc-1DMN'),('Practice','Micro practice short answer','1uZZY47sGS_177YkeHwTThNAYs4QjGVz5'),('Practice','Marking criteria and exemplars','1MPVXTYKmRjzvl_jlW1Dox9wBMWB4I8T0')]),
 ('Labour market policies',[EX('Labour market policies explainer',N4+'labour-market-policies'),('Notes','Labour market policies: notes and activities','1AplYwDm0JBMPfiB7XJbFv4Q_Cn77m69j'),('Workbook','Workbook chapter 17: labour market','1H3bGsIp1VaUiyUF0WYho9IsDcQ8CrjWw'),MD]),
 ('Environmental management',[EX('National and global context explainer',N4+'national-global-context-for-environmental-management'),('Slides','Environmental management slides','1lHR-bimX2HcX7GKvwxRKSu98yGNXC7g9'),('Worksheet','Environmental management worksheet 2026','1vktbiI-7vKNzzRcMXbhIRtj06wyx4Jir'),('Practice','Environment practice short answer','1tbwhU8uzjH3-uRZQjGZ2P5L3wmg0hZbh')]),
 ('Effectiveness and limitations of policy',[EX('Limitations of economic policies explainer',N4+'limitations-of-economic-policies'),('Notes','Uncertainty about the stars: RBA article, student edition','15hdosrRRhmkvOcEy_SkronzL7JR4Zv3T'),('Notes','Limitations of economic policies: notes and activities','1j9DmQNDUSfhoyyAehxqenoZ-eJpRnYP8'),('Workbook','Workbook chapter 18: effectiveness and limitations','1461dJ3Ks_kj0f-Oa2ePaCYmLk_FeAwDk')]),
]
t4=page('#8a3fb0',T4,icons=True,key=True)
for n,t in (('1',t1),('3',t3),('4',t4)): open('topic-%s.html'%n,'w').write(t); print(n,len(t))

# ---- related-resources strips for the explainer pages (Topic 4) ----
RCSS='<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;700;800&display=swap" rel="stylesheet">'
def related(colour,title,cards,n='4'):
    """Compact strip matching the 'Practise with the tools' buttons: 2 tiles per row, 56px tall, drawn at 400px and scaled to the embed width."""
    cs=[c for c in cards if c[0]!='Explainer']+[('Topic page','All Topic %s resources'%n,SITE+'topic-'+n)]
    css=('<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;700;800&display=swap" rel="stylesheet"><style>'
     'html,body{margin:0}body{width:400px;font-family:Manrope,Arial,sans-serif;background:#fff;color:#0b1330}'
     'h4{margin:0 0 8px;font-size:14px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:%(c)s;border-bottom:2px solid %(c)s;padding-bottom:5px}'
     '.g{display:grid;grid-template-columns:1fr 1fr;gap:8px}'
     'a{display:flex;align-items:center;gap:8px;text-decoration:none;background:#f3f5fa;border:1px solid #c9d2e4;border-left:5px solid %(c)s;border-radius:10px;padding:8px 9px;min-height:56px;box-sizing:border-box}'
     'a.x{background:#fff;border:2px solid %(c)s;border-left-width:5px}a.t{border-left-color:#ffd24a}a:hover,a:focus{background:#e3eafb}'
     '.ic{flex:0 0 26px;width:26px;height:26px;border-radius:7px;background:%(c)s;display:flex;align-items:center;justify-content:center}.ic svg{width:16px;height:16px}'
     '.tx{min-width:0}i{display:block;font-style:normal;font-size:9.5px;font-weight:700;letter-spacing:.02em;text-transform:uppercase;color:%(c)s;white-space:nowrap}a.t i{color:#8a6a00}'
     'b{display:block;font-size:12.5px;font-weight:800;line-height:1.2}</style>')%{'c':colour}
    o=[css,'<h4>%s</h4><div class="g">'%html.escape(title)]
    for kind,label,url in cs:
        if not url.startswith('http'): url='https://drive.google.com/file/d/%s/view'%url
        cls=' class="t"' if kind=='Tool' else (' class="x"' if kind=='Topic page' else '')
        o.append('<a%s target="_blank" rel="noopener" href="%s"><span class="ic">%s</span><span class="tx"><i>%s</i><b>%s</b></span></a>'%(cls,url,ICON.get(kind,''),tag(kind),html.escape(label)))
    o.append('</div><script>function z(){document.body.style.zoom=innerWidth/400}addEventListener("resize",z);z()</script>')
    return ''.join(o)
def grp(name,T=None): return [c for t,cs in (T or T4) if t==name for c in cs if len(c)==3]
REL={'macro-policies-overview':'Whole topic','tax-models':'Fiscal policy','fiscal-policy':'Fiscal policy','budget-2026-27':'Fiscal policy','monetary-policy':'Monetary policy','micro-policies-overview':'Microeconomic policies','labour-market-policies':'Labour market policies','limitations-of-economic-policies':'Effectiveness and limitations of policy'}
import os
for slug,g in REL.items():
    cs=grp(g); open('explainers/related-%s.html'%slug,'w').write(related('#8a3fb0','Related resources',cs)); print(slug,len([c for c in cs if c[0]!='Explainer'])+1,'cards')

REL23=[('1','#2447d6',T1,{'international-economic-integration':'International economic integration','protection-global':'Protection','globalisation-and-development':'Globalisation, development and case studies','china-case-study':'Globalisation, development and case studies'}),
 ('2','#0e8a8a',T2,{'vcd':'Trade and financial flows','balance-of-payments':'Balance of payments','exchange-rates':'Exchange rates','protection-overview':'Free trade and protection'}),
 ('3','#d9822b',T3,{'economic-growth':'Economic growth','inflation':'Inflation','external-stability':'External stability','distribution-of-income-wealth':'Distribution of income and wealth','environmental-sustainability':'Environmental sustainability'})]
for n,col,T,m in REL23:
    for slug,g in m.items():
        cs=grp(g,T); open('explainers/related-t%s-%s.html'%(n,slug),'w').write(related(col,'Related resources',cs,n)); print('T'+n,slug,len([c for c in cs if c[0]!='Explainer'])+1,'cards')
