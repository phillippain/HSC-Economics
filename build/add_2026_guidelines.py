#!/usr/bin/env python3
"""Add NESA's 2026 marking guidelines to the Question Finder and the Multiple Choice Drill (run once, 25 Dec 2026).

Adds DATA.key['2026'], DATA.crit['2026|Q...'], opens mg-2026.pdf for 2026, and writes the 20 explanations.
Usage: python3 build/add_2026_guidelines.py mg.json     (mg.json = key and criteria read from the NESA PDF)
"""
import json, sys, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
P = R / 'hsc-question-finder-site' / 'index.html'
h = P.read_text(encoding='utf-8')
i = h.index('const DATA = ') + len('const DATA = ')
D, n = json.JSONDecoder().raw_decode(h[i:])
if '2026' in D['key']:
    sys.exit('The 2026 key is already there; nothing done.')
M = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
D['key']['2026'] = M['key']
labels = {it['l']: it for it in D['items'] if it['y'] == 2026}
for k, c in M['crit'].items():
    it = labels[k.split('|')[1]]
    top = c['c'][0]['m'].split('–')[-1]
    assert int(top) == it['m'], (k, top, it['m'])
    D['crit'][k] = c
assert {k for k in labels if labels[k]['s'] != 'I'} == {k.split('|')[1] for k in M['crit']}
labels['Q23(b)']['c'] = ['2C.2', '2C.5']   # NESA maps it to the RBA's influence on exchange rates
h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[i + n:]
def sub(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a)
    h = h.replace(a, b)
sub("y >= 2009 && y <= 2025) ? local('mg-'", "y >= 2009 && y <= 2026) ? local('mg-'")
sub("NESA marking guidelines for 2009 to 2024.", "NESA marking guidelines for 2009 to 2026.")
sub(" The 2026 marking guidelines had not been published when the 2026 paper was\n  added, so 2026 has no multiple-choice answers and no criteria yet.</p>", "</p>")
P.write_text(h, encoding='utf-8')

W = {
1: ("The IMF lends to countries in a financial crisis that cannot meet their international repayments, usually with conditions attached.",
    {"A": "The World Bank mainly funds long-term development projects and poverty reduction, not emergency help with repayments.",
     "B": "The WTO sets and enforces trade rules. It does not lend.",
     "D": "The OECD researches and advises on policy for its member economies. It does not lend."}),
2: ("Structural unemployment occurs when workers' skills no longer match the jobs available, for example when demand for certain skills falls.",
    {"A": "Underemployed people have a job but want more hours. The question is about people who are unemployed.",
     "B": "The hidden unemployed have stopped looking for work, so they are not counted in the unemployment data.",
     "C": "Frictional unemployment is the short gap while people move between jobs. It is not caused by skills losing demand."}),
3: ("More than two economies agreeing to lower tariffs on each other's goods is a multilateral trade agreement.",
    {"A": "A monetary union shares a currency and a central bank. Only tariffs are mentioned here.",
     "B": "A regional business cycle is the way growth moves together in a region. It is not an agreement.",
     "C": "A bilateral agreement has two parties. Here there are four."}),
4: ("A higher Gini coefficient means income is less equal. Larger gaps between low and high pay give workers a stronger incentive to retrain or move to better-paid jobs, so labour mobility can rise.",
    {"B": "High income earners save a larger share of their income, so more inequality tends to raise national savings.",
     "C": "Greater inequality means more relative poverty, not less.",
     "D": "Lower income earners spend a larger share of their income, so shifting income away from them tends to reduce consumption and total utility."}),
5: ("Aggregate supply shifts to the right, so the economy can produce more. Less regulation can lower firms' costs and raise efficiency, which increases productive capacity.",
    {"A": "Higher labour productivity could cause this shift, but a larger population is not an effect of it.",
     "B": "Lower labour productivity would raise costs and shift aggregate supply to the left.",
     "C": "More regulation tends to raise costs and shift aggregate supply to the left, and a larger population is not an effect of the shift."}),
6: ("Energy rebates are government spending. Cutting them reduces spending, so the budget deficit gets smaller.",
    {"A": "Lower company profits mean less company tax, which makes the deficit larger.",
     "C": "Fewer jobs mean less income tax and more welfare payments, which makes the deficit larger.",
     "D": "Lower tariffs mean less tariff revenue, which makes the deficit larger."}),
7: ("Dividends are income earned by foreign owners. The money leaves Australia, so it is a debit in net primary income, which is part of the current account.",
    {"B": "A credit is money coming in, such as dividends Australians receive from overseas shares.",
     "C": "Portfolio investment records buying and selling the shares themselves (financial account). The income those shares earn goes in the current account.",
     "D": "Portfolio investment records buying and selling shares, not the income they earn, and this money is flowing out."}),
8: ("A good with positive externalities is under-supplied by the market. Taking away tax incentives gives producers less reason to supply it, so the shortfall gets worse.",
    {"A": "Higher demand would encourage more output, which moves the market closer to the socially best quantity.",
     "B": "Lower costs would increase supply, which reduces the shortfall.",
     "D": "Subsidies are a way to correct this market failure, not a cause of it."}),
9: ("Employment stays at 2 million, but the participation rate falls from 60% to 50%, so people have left the labour force. Higher income tax lowers the reward from working and can discourage people from taking part.",
    {"A": "Childcare subsidies make it easier to work, so participation would tend to rise.",
     "B": "More jobs would raise employment and draw people into the labour force. Employment did not change.",
     "C": "Stronger economic activity usually raises employment and participation."}),
10: ("Labour force = 50% of 5 million = 2.5 million. Unemployed = 2.5 − 2 = 0.5 million. Unemployment rate = 0.5 ÷ 2.5 × 100 = 20%.",
    {"A": "10% is 0.5 ÷ 5: the unemployed divided by the working age population. Divide by the labour force instead.",
     "C": "40% is 2 ÷ 5: employed people as a share of the working age population.",
     "D": "60% is the participation rate in Year 1, not an unemployment rate."}),
11: ("Tighter rules reduce foreign investment coming in, so the financial account surplus gets smaller. The two accounts must balance under a floating exchange rate, so the current account balance rises (the deficit gets smaller).",
    {"A": "Restricting foreign investment reduces globalisation, because less finance crosses borders.",
     "B": "Foreign investment is recorded in the financial account, not the capital account.",
     "D": "Less foreign investment means foreigners need less of the country's currency, so demand for it falls."}),
12: ("Capital account + financial account + net errors and omissions = 20 − 20 + 0 = 0, so the current account must also be 0. Goods and services − 15 + 5 = 0, so the balance on goods and services is $10 billion.",
    {"A": "$0 billion is the current account balance, not the balance on goods and services.",
     "C": "$15 billion offsets net primary income but leaves out the +5 in net secondary income.",
     "D": "$35 billion is the value of exports (35 − 25 imports = 10), not the balance."}),
13: ("Selling government securities to domestic investors uses savings that already exist. No new money is created, so there is the least pressure on prices.",
    {"A": "Creating more money adds to spending without adding to output, which is inflationary.",
     "B": "Repaying debt is a use of a budget surplus. It does not finance a deficit.",
     "C": "Borrowing from the central bank is the same as creating new money, which is inflationary."}),
14: ("With a floating rate, demand and supply set the currency's value. Changes in trade and capital flows (the balance of payments) therefore move the exchange rate directly.",
    {"A": "A floating rate moves every day with the market, so it is more volatile than a fixed rate.",
     "B": "A floating rate reacts more to world shocks. It acts as a shock absorber.",
     "C": "A fixed rate needs large foreign reserves to defend it. A floating rate needs fewer."}),
15: ("Higher prices in a trading partner make Australia's imports dearer. The import price index rises, so the terms of trade fall. Dearer imports mean Australians buy fewer of them.",
    {"A": "The terms of trade do fall, but dearer imports lead to a lower volume, not a higher one.",
     "C": "The terms of trade would rise only if export prices rose more than import prices, and dearer imports reduce the volume bought.",
     "D": "The import volume does fall, but higher import prices lower the terms of trade."}),
16: ("MPC = change in consumption ÷ change in income = 40 ÷ 50 = 0.8. Multiplier = 1 ÷ (1 − 0.8) = 5. Income falls by 5 × $2 billion = $10 billion, from $100 billion to $90 billion.",
    {"B": "$98 billion takes off the $2 billion once and forgets the multiplier.",
     "C": "$110 billion is what income would be if spending had increased by $2 billion.",
     "D": "$150 billion repeats the $50 billion rise from Year 1 to Year 2. Lower government spending reduces income."}),
17: ("Net foreign liabilities = net foreign debt + net foreign equity. If equity falls but total liabilities rise, debt must have risen. More debt means more interest paid overseas, so the net primary income balance worsens.",
    {"A": "The terms of trade compare export and import prices. Nothing here shows they changed.",
     "B": "Net foreign debt must have increased, because liabilities rose while equity fell.",
     "D": "Rising foreign liabilities come from financial inflows, so the financial account is unlikely to have stayed the same."}),
18: ("A lower cash rate lifts spending (aggregate demand), which raises prices and nominal GDP. Higher labour costs reduce aggregate supply, which raises prices again but holds back output. Real GDP can stay the same while nominal GDP rises.",
    {"B": "A higher cash rate reduces spending, so it would not raise nominal GDP.",
     "C": "An appreciation reduces net exports and makes imports cheaper. It would offset the extra spending and hold prices down, so nominal GDP is less likely to rise.",
     "D": "Lower government spending reduces aggregate demand, so it would not raise nominal GDP."}),
19: ("In Year 2, A$1 buys only 1 ÷ 1.15 = US$0.87, down from US$1.15, so the Australian dollar has depreciated. Lower commodity demand means fewer Australian dollars are bought, and more investment into the US means more are sold.",
    {"B": "Higher commodity demand and more foreign investment into Australia both increase demand for the Australian dollar, so it would appreciate.",
     "C": "More investment overseas would lower the Australian dollar, but lower US interest rates would attract funds to Australia and raise it.",
     "D": "Higher US interest rates would lower the Australian dollar, but less investment overseas by Australians means fewer are sold, which raises it."}),
20: ("A $10 tariff lifts the price to $50, so local producers supply 30 units. A quota of 10 lifts the price to $55, where the gap between demand (45) and local supply (35) is 10. Local output is 35 under the quota and 30 under the tariff, so the tariff is less effective.",
    {"A": "A $20 tariff lifts the price to $60. Local output is 40 and there are no imports, exactly the same as a quota of 0.",
     "B": "A $20 tariff and a quota of 0 both give a price of $60 and local output of 40, so neither is more effective.",
     "D": "Local output is 30 with the $10 tariff but 35 with the quota of 10, so the tariff is less effective."}),
}
X = R / 'multiple-choice-drill' / 'data' / 'explanations.json'
raw = X.read_text(encoding='utf-8'); E = json.loads(raw)
for q, (why, no) in W.items():
    assert set(no) == set('ABCD') - {M['key'][str(q)]}, q
    E['2026-%d' % q] = {"why": why, "not": no}
ind = 1 if raw.startswith('{\n "') else 2 if raw.startswith('{\n  "') else None
X.write_text(json.dumps(E, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
print('added', len(W), 'explanations and', len(M['crit']), 'sets of criteria; indent', ind)
