def fxdep(ed, c):
    d = ed.Diagram("Price of AUD (US\u00a2)", "Quantity of AUD", c)
    d.line("S", (1.0, 1.2), (9.0, 8.8), "grey")
    d.line("D1", (2.8, 8.8), (9.0, 1.6), "grey")
    d.line("D2", (0.4, 8.2), (6.8, 0.8), "red")
    d.shift("D1", "D2", .25)
    d.point("D1", "S", "e1", "Q1", color="grey"); d.point("D2", "S", "e2", "Q2", "red")
    return d.svg()

def make(B):
    c, cd = "#d9822b", "#a85a12"
    ed = B.ed
    m = "&minus;"
    text = (
    "<p><i>Updated 25 December 2026</i></p>"
    "<h3>What external stability means</h3>"
    "<p><b>External stability</b> is the ability of the economy to pay its way in the world over time. It is achieved when the current account deficit (CAD) and the foreign liabilities that build up from it are at levels that foreign lenders and investors regard as sustainable. If they lose confidence, they may stop lending or demand higher interest rates, and the exchange rate and living standards are put under pressure.</p>"
    "<p>External stability does not require a current account balance of zero. Australia has run current account deficits in most years since the 1960s because it invests more than it saves, and the gap is filled by foreign savings. What matters is whether the deficit and the debt it creates are manageable relative to the size of the economy.</p>"
    "<h3>How external stability is measured</h3>"
    "<p>The syllabus names six measures (Figure 3). The first three are ratios to gross domestic product (GDP), which allows for the size of the economy.</p>"
    "<ul><li><b>CAD as a percentage of GDP</b> = current account deficit &divide; GDP &times; 100. A rising ratio means Australia is borrowing more from the world relative to its income.</li>"
    "<li><b>Net foreign debt as a percentage of GDP</b>: the borrowing from overseas (loans and bonds) minus Australian lending abroad, divided by GDP. It must be repaid with interest.</li>"
    "<li><b>Net foreign liabilities as a percentage of GDP</b>: net foreign debt plus net foreign equity. Equity is foreign ownership of Australian shares and businesses less Australian ownership of foreign assets. It is Australia's total net obligation to the rest of the world.</li>"
    "<li><b>Terms of trade</b> = export price index &divide; import price index &times; 100. A rise increases export income and improves the CAD.</li>"
    "<li><b>Exchange rate:</b> a sharp depreciation raises the cost of servicing foreign currency debt and signals low confidence. A moderate fall helps competitiveness.</li>"
    "<li><b>International competitiveness:</b> unit labour costs, productivity and quality compared with other countries. Better competitiveness raises exports and cuts imports.</li></ul>"
    "<p><i>Illustration:</i> if the CAD is $60 billion and GDP is $2,400 billion, the CAD is 60 &divide; 2,400 &times; 100 = 2.5 per cent of GDP.</p>"
    "<h3>Trends</h3>"
    "<p>The CAD has moved between surplus and deficit with the commodity cycle. The surpluses of 2020 to 2022 came from high export prices for iron ore, coal and gas. Since then the terms of trade have fallen from their 2022 peak and the deficit has returned (Figure 2).</p>"
    "<p>In the September quarter 2026 the current account deficit was $37.7 billion, a record in dollars and 5.0 per cent of GDP, the highest share since 2015. The Australian Bureau of Statistics (ABS) said overseas travel and imports of data centre equipment widened the deficit on goods and services to $12.9 billion (Figure 4). For the whole of 2025&ndash;26 the deficit was $109.3 billion, or 3.7 per cent of GDP. Treasury forecasts 4&frac34; per cent in 2026&ndash;27 and 6 per cent in 2027&ndash;28.</p>"
    "<p>The main driver is the <b>net primary income deficit</b> of $24.7 billion in the quarter. This is the interest, dividends and profits paid to foreign owners and lenders, less what Australians earn overseas. It is a cost of past borrowing and foreign investment, and it makes up most of the deficit.</p>"
    "<p>At 30 September 2026 Australia's net international investment liability was $640.0 billion. Net foreign debt was $1,537.1 billion, partly offset by a net foreign equity <i>asset</i> position of $897.1 billion (Figure 5). Australians own more foreign shares than foreigners own of Australia, but the debt is much larger. Net foreign liabilities fell by $22.7 billion in the quarter even though the deficit widened, because the net equity asset rose by more ($67.0 billion) than net foreign debt ($44.2 billion).</p>"
    "<h3>Causes</h3>"
    "<ul><li><b>Savings&ndash;investment gap:</b> national saving is lower than investment, so the shortfall is borrowed from overseas (Figure 6).</li>"
    "<li><b>Low national saving:</b> private household saving and government budget deficits both reduce the pool of domestic savings.</li>"
    "<li><b>Commodity dependence:</b> export income swings with world prices, so the terms of trade and the CAD move with the cycle.</li>"
    "<li><b>Strong domestic demand:</b> when growth is faster than that of trading partners, imports rise.</li>"
    "<li><b>Weak international competitiveness:</b> higher costs than rivals reduce exports of manufactures and services.</li>"
    "<li><b>Foreign investment:</b> the income paid to foreign owners adds to the primary income deficit.</li></ul>"
    "<h3>Effects</h3>"
    "<p><b>Positive effects</b></p>"
    "<ul><li>Foreign savings fund investment above what Australia can fund itself, such as mines, pipelines and infrastructure. This raises productive capacity and growth.</li>"
    "<li>If the borrowing funds investment that earns more than the interest cost, the deficit is sustainable. Under the <b>Pitchford thesis</b>, a deficit caused by private firms borrowing to invest is not a concern because those firms make their own decisions.</li></ul>"
    "<p><b>Negative effects</b></p>"
    "<ul><li><b>Higher primary income deficit:</b> more of Australian income is paid overseas, so national income is lower than GDP.</li>"
    "<li><b>Vulnerability to a loss of confidence:</b> a high ratio of foreign debt to GDP means a change in sentiment can raise interest rates or cause the dollar to depreciate sharply.</li>"
    "<li><b>Exchange rate risk:</b> a depreciation raises the cost of repaying debt in foreign currency. Most Australian foreign debt is hedged, which limits the risk.</li>"
    "<li><b>Policy constraints:</b> a large CAD can limit how far the Reserve Bank of Australia (RBA) and the government can stimulate demand.</li></ul>"
    "<h3>Links to other parts of the course</h3>"
    "<ul><li><b>Balance of payments:</b> the CAD is the current account balance, and the financial account is its mirror image.</li>"
    "<li><b>Exchange rates:</b> a floating dollar adjusts to help restore balance (Figure 7).</li>"
    "<li><b>Growth and inflation:</b> faster growth can raise imports, and imported inflation passes through a lower dollar.</li>"
    "<li><b>Policies:</b> fiscal policy can lift national saving, and microeconomic policy can lift competitiveness.</li></ul>"
    "<p><b>Use it in an exam:</b> quote the CAD in dollars and as a share of GDP, link the deficit to the net primary income balance and net foreign liabilities, and explain why the level matters for sustainability. Always evaluate: a deficit is a problem only when it is persistent and funds consumption rather than productive investment.</p>"
    "<p>Sources: <a href=\"https://www.abs.gov.au/statistics/economy/international-trade/balance-payments-and-international-investment-position-australia/latest-release\">ABS, Balance of Payments and International Investment Position, September 2026</a>; <a href=\"https://www.abs.gov.au/media-centre/media-releases/overseas-travel-and-data-centre-imports-widen-trade-deficit\">ABS media release, 1 December 2026</a>; <a href=\"https://www.rba.gov.au/education/resources/explainers/\">Reserve Bank of Australia explainers</a>; World Bank.</p>")
    tiles, js = B.live([("ca", "Current account balance", "−$37.7b", "Sep qtr 2026"), ("capct", "Current account, % of GDP", "−5.0%", "Sep qtr 2026"),
                        ("tot", "Terms of trade, change in the quarter", "+2.2%", "Sep qtr 2026"), ("nfl", "Net foreign liabilities", "$640.0b", "Sep qtr 2026")])
    figs = [
      B.fig(1, "Latest figures", tiles, "These update by themselves from Economy at a Glance."),
      B.fig(2, "Current account balance, 2018 to 2025 (% of GDP)", B.colchart([("2018", -2.59), ("2019", -0.08), ("2020", 1.64), ("2021", 2.45), ("2022", 0.25), ("2023", -0.43), ("2024", -2.31), ("2025", -2.68)], c, -3.6, 3.2),
            "Calendar years. Surpluses in amber, deficits in red. Source: World Bank."),
      B.fig(3, "The six measures of external stability", B.table(["Measure", "A rise usually means"], [
            ["CAD as % of GDP", "More borrowing from the world"], ["Net foreign debt as % of GDP", "Larger debt to repay with interest"],
            ["Net foreign liabilities as % of GDP", "Larger total obligation to the world"], ["Terms of trade", "Higher export income, smaller CAD"],
            ["Exchange rate", "Appreciation hurts competitiveness; sharp falls signal weak confidence"], ["International competitiveness", "More exports, fewer imports"]]), ""),
      B.fig(4, "The deficit is widening ($ billion a quarter)", B.bars([("Dec qtr 2025", 24.3), ("Mar qtr 2026", 29.9), ("Jun qtr 2026", 32.8), ("Sep qtr 2026", 37.7)], vmax=40, fmt="−%.1f"), "Current account deficit, seasonally adjusted. Source: ABS."),
      B.fig(5, "Net foreign liabilities, 30 September 2026 ($ billion)", B.table(["Item", "Amount"], [["Net foreign debt", "1,537.1"], ["Net foreign equity asset", m + "897.1"], ["<b>Net foreign liabilities</b>", "<b>640.0</b>"]])
            + "<small>Net foreign liabilities = net foreign debt " + m + " net foreign equity asset = 1,537.1 " + m + " 897.1 = 640.0</small>", "Source: ABS."),
      B.fig(6, "From the savings gap to the deficit", B.chain(["National saving is below investment", "Australia borrows from overseas", "Net foreign liabilities rise", "Interest and dividends are paid abroad", "Net primary income deficit widens", "The CAD grows and more borrowing is needed"]), ""),
      B.fig(7, "The exchange rate as a shock absorber", fxdep(ed, c), "A fall in demand for dollars (D<sub>1</sub> to D<sub>2</sub>), for example after a fall in export prices, depreciates the dollar from e<sub>1</sub> to e<sub>2</sub>. Exports become cheaper and imports dearer, which helps to narrow the CAD. Not to scale."),
      B.fig(8, "Terms of trade index (2024–25 = 100)", B.table(["Quarter", "Index"], [["September 2025", "99.3"], ["March 2026", "100.8"], ["June 2026", "99.2"], ["<b>September 2026</b>", "<b>101.4</b>"]]) + "<small>A fall in the index means each unit of exports buys fewer imports, so national income falls and the CAD widens.</small>", "Source: ABS."),
      B.tools([("cadjudge", "Weigh the evidence, write a judgement"), ("calc", "Practise CAD and net foreign liability ratios"), ("glance", "Latest current account and terms of trade"), ("debteq", "See what changes foreign liabilities"),
               ("chain", "Build the chain from saving gap to the CAD"), ("qf", "Past HSC questions on external stability"), ("mcq", "Section I questions with explanations"), ("gloss", "Net foreign liabilities, Pitchford thesis and more")]),
    ]
    B.build("external-stability", c, cd, text, figs, js)
