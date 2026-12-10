# Evidence, definitions and normalization

Research assembled October 19, 2026. Decision date: September 1, 2026 regular-session close. No later operating or market facts enter the valuation. Downloaded history pages contain later dates, but the model selects only the September 1 Close column. This is a retrospective historical analysis, not a claim that this final model existed on September 1.

## Primary source map

| ID | Source and availability | Exact locator / use |
|---|---|---|
| K25 | Intel FY2025 10-K; fiscal end December 27, 2025; filed January 23, 2026 | Statements pp. 60-63; Note 3 segments; Note 5 shares; cash-flow financing PP&E line; Note 18 leases/commitments |
| Q26 | Intel Q2 2026 10-Q; June 27, 2026; filed July 24, 2026 | Statements pp. 3-7; Note 3 NCI; Note 4 escrow and dilution; Note 5 other liabilities; Note 11 debt |
| R26 | Intel Q2 release, July 23, 2026, 4:01 pm EDT | Q3 GAAP guidance and independent consolidated balance sheet |
| AMD | AMD FY2025 release February 3, 2026 and 10-K | Annual income statement; balance sheet; actual outstanding share count |
| NVDA | NVIDIA FY2026 release February 25, 2026 and 10-K | Annual GAAP EPS/revenue; balance sheet p. 53 for actual shares |
| PRICE | Stock Analysis historical tables, retrieved October 19, 2026 | September 1, 2026 row; Close, not adjusted close or current quote |
| UST | U.S. Treasury daily nominal yield curve | September 1, 2026 row, 10 Yr column: 4.79% |

Source links:

- K25: https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm
- Q26: https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm
- R26: https://www.intc.com/news-events/press-releases/detail/1776/intel-reports-second-quarter-2026-financial-results
- AMD annual: https://ir.amd.com/news-events/press-releases/detail/1276/amd-reports-fourth-quarter-and-full-year-2025-financial-results
- AMD 10-K: https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000018/amd-20251227.htm
- NVDA annual: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026
- NVDA 10-K: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm
- Prices: https://stockanalysis.com/stocks/intc/history/ ; https://stockanalysis.com/stocks/amd/history/ ; https://stockanalysis.com/stocks/nvda/history/
- Treasury: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202609&type=daily_treasury_yield_curve

SEC was readable through the research browser but returned HTTP 403 to the evidence downloader. Intel's official filing mirror supplied the saved K25/Q26 text. The source retrieval log records URLs, times and hashes. The NVIDIA annual-end share count (24,304 million) was verified in SEC p. 53; its complete 10-K is linked rather than downloaded. Financial statement numbers below are factual data; narrative interpretations are the analyst's.

## Historical fact ledger (USD millions)

| Input | FY2025 K25 | H1 2026 Q26 | Classification / locator |
|---|---:|---:|---|
| Revenue | 52,853 | 29,705 | Fact; income statement |
| Cost of sales | 34,478 | 17,849 | Fact; income statement |
| R&D | 13,774 | 6,743 | Fact; income statement |
| MG&A | 4,624 | 2,213 | Fact; income statement |
| Restructuring and other charges | 2,191 | 4,240 | Fact; income statement; includes different charge categories |
| EBIT | -2,214 | -1,340 | Fact; income statement |
| Consolidated net income | 26 | -15,129 | Fact; not income attributable to common shareholders |
| Cash / short-term investments | 14,265 / 23,151 | 12,874 / 16,853 | Fact; balance sheet |
| Receivables / inventory | 3,839 / 11,618 | 4,033 / 12,492 | Fact; balance sheet |
| Net PP&E | 105,414 | 105,741 | Fact; balance sheet |
| Total assets | 211,429 | 202,439 | Fact; balance sheet |
| Accounts payable | 9,882 | 8,756 | Fact; operating classification is a forecast simplification |
| Debt | 46,585 | 50,537 | Fact; short plus long-term carrying value, not market quote |
| Other liabilities excluding AP and debt | 28,602 | 40,003 | Derived aggregation of filing balances |
| Intel equity / NCI | 114,281 / 12,079 | 87,542 / 15,601 | Fact; balance sheet; NCI book is not fair value |
| CFO / CFI / CFF | 9,697 / -14,821 / 11,587 | 8,102 / -669 / -8,548 | Fact; signed cash-flow totals |
| Total ending cash incl. restricted | 14,712 | 13,597 | Fact; CF definition differs from balance-sheet cash |
| Restricted cash | 447 | 723 | Fact; excluded from available liquidity |
| Investing / financing equipment payments | 14,646 / 3,026 | 6,192 / 1,423 | Fact; both are cash equipment requirements |
| Depreciation | 10,757 | 5,891 | Fact; expense already embedded in operating costs |

## Base-year normalization and contamination catalog

Keep the original historical statements unchanged. A normalization changes the earnings interpretation; it does not rewrite reported equity or cash.

| Contamination | Reconciliation / treatment | Consequence and challenge |
|---|---|---|
| FY2025 restructuring | Reported EBIT -2,214 + 2,191 = -23 before the restructuring line | Analytical subtotal, not recurring earnings proven by evidence; future model retains $300m annual recurring reserve |
| H1 2026 restructuring/goodwill | EBIT -1,340 + 4,240 = 2,900 before that line | H1 improvement is visible; no assumption that all cash restructuring disappears |
| Escrow mark-to-market | H1 loss 13,619; Q2 loss 12,529 below EBIT | Not a recurring operating cost; derivative liability 15,600 converted to an equity-settlement convention, and escrow dilution included once |
| FY2025 consolidated income vs parent income | 26 consolidated less 293 NCI = -267 parent | Positive consolidated income cannot rescue Intel's reported P/E; EPS -0.06 remains NM |
| Altera scope change | FY2025 includes pre-sale activity; deconsolidated September 2025 | Do not call reported growth organic; reset near-term revenue using H1 2026 and Q3 guidance |
| Segment transfers | Internal foundry revenue is eliminated on consolidation | Use consolidated sales; never add reported foundry revenue to processor revenue without eliminations |
| Capex field definition | FY2025 cash equipment = 14,646 + 3,026 = 17,672 | A provider investing-only field misses 3,026; future $18bn cash/additions proxy assumes stable vendor financing |
| Asset additions vs cash payments | H1 also reports noncash PP&E acquisitions | Future cash capex = asset additions is a steady-payables assumption, not an identity of historical accounting |
| Restricted cash | FY2025 14,712 - 447 = 14,265; H1 13,597 - 723 = 12,874 | Restricted balances are not added as available bridge cash |
| Ireland SCIP buyout | Already embedded in June actual assets, financing and equity | Do not deduct the purchase price again; exclude Ireland NCI after the buyout |
| SBC / GAAP margins | Forecast expenses retain compensation; no SBC cash add-back | Cash-equivalent replacement-pay assumption avoids free compensation and unmodeled perpetual dilution |
| Tax valuation allowances | Historical effective tax rate is distorted | Forecast 21% on positive income; zero current credit for losses; no separate NOL value |
| Dates and shares | July 17 basic shares 5,044; annual EPS shares 4,530 | Use a separate 5,257m diluted-equivalent valuation proxy; annual EPS denominator is not current capitalization |

## Forecast, timing and statement conventions

Q3 guidance was $15.8-$16.8bn revenue and 41% GAAP gross margin, available July 23. Base H2 revenue of $32.6bn repeats the midpoint for Q4: Q4 is an analyst judgment, not guidance. Full FY2026 base sales are H1 actual $29.705bn plus H2 estimate $32.6bn. R&D and SG&A remain separate; manufacturing margin and fab capex carry the central turnaround risk. The model does not grant external foundry sales beyond consolidated scenario growth.

The starting balance sheet is June 27. A 66-day estimated operating bridge reaches September 1; a 116-day remaining stub reaches December 26. Only the remaining stub is discounted, followed by five complete annual forecasts FY2027-FY2031. Pre-valuation estimates are exposed in results.json and never presented as actual reported balances. No post-June capital transaction is assumed unless disclosed in the included evidence; unverified intervening changes are an initiation-blocking limitation. Subsequent years use annual intervals, a disclosed fiscal-calendar approximation.

FCFF = EBIT - modeled unlevered taxes + depreciation/amortization - cash capex - change in operating NWC. Debt repayments, investment sales and NCI distributions are excluded from FCFF. Negative cash flows are retained. In the cash-flow statement, interest and actual modeled tax enter CFO; a cash-equivalent compensation convention is used. PP&E and intangibles roll forward independently. The balance sheet separately carries common and minority equity. NCI income is 10% of positive consolidated profit and distributed in full; this is a placeholder allocation, not subsidiary-specific economics.

Other assets/liabilities are held flat except escrow normalization; receivables, inventories and payables move with activity. Operating leases stay in operating expenses. The $5bn other-claims bridge reserve comprises $3bn deferred compensation and a $2bn judgment allowance for unresolved financing/lease/vendor claims. These reserves do not claim a verified fair-value total. No lease-principal cash flow is double deducted from FCFF. Exact vendor/lease settlement schedules remain a material limitation.

## Enterprise-to-equity definitions

Add estimated September 1 cash above a $5bn operating minimum, remaining short-term investments and $8.410bn equity investments at carrying-value proxy. Subtract modeled outstanding debt, $15.601bn NCI at book-value proxy, and $5bn other claims. Consolidated FCFF includes Mobileye/Arizona/IMS operating economics, so do not add full subsidiary equity values again. No cash beyond the opening bridge is separately added later. Cash spent on forecast losses is captured in signed FCFF; adding opening liquidity is not double counting.

Diluted-equivalent shares = 5,044 basic + 143 escrow + 70 awards = 5,257 million. The 143 is the filing's total unreleased escrow, not the rounded 71 + 71 subtotals. The 70 anti-dilutive share disclosure is used conservatively as an award proxy, with possible overlap/vesting uncertainty; it is not a treasury-stock-method fully diluted certification. No escrow derivative deduction accompanies this share-inclusive approach. Contingent 241m government warrants are excluded absent loss of foundry control; a separate exercise what-if adds shares and $4.82bn strike proceeds, holding operating economics constant only to isolate dilution.

## WACC and terminal convention

Ke = 4.79% Treasury + 1.50 judgment beta x 5% course ERP = 12.29%. Debt cost 6.5% is a marginal borrowing judgment; it is not historical interest/debt. Market equity uses $88.97 x 5,044m basic shares; June debt is a carrying-value proxy for market debt. After-tax Kd uses 21%, giving approximately 11.57% WACC. Low/high cases shift WACC +2/-1 percentage points. Beta, debt fair value and realizable tax shields remain assumptions; sensitivity does not verify them.

End-period discounting; constant-growth terminal value uses FY2031 FCFF x (1+g)/(WACC-g). Base g=2.5%; low 1.5%; high 3%. No terminal step-up is used. This retains final-year net reinvestment rather than assuming capex equals depreciation. The output reports the implied steady-state reinvestment return as a plausibility diagnostic. Final-year consolidated amortization reaches zero as the current intangible balance amortizes; no new acquisitions are assumed. WACC <= g and nonpositive terminal FCFF are refused.

## Comparison definitions and exclusions

P/E uses annual GAAP diluted EPS; Intel's negative EPS makes the target method unusable. EV/sales uses September 1 unadjusted prices and annual-end actual shares/balance-sheet adjustments for all companies; it is explicitly a lagged annual-balance reference. NVIDIA nonmarketable investments and Intel equity investments are subtracted as nonoperating holdings. AMD has no separately material investment adjustment in this simplified reference. Minority and contingent claims follow the disclosed rows in inputs.json. Operating lease costs remain operating; there is no lease-capitalized EBITDA comparison.

Large peer multiples reflect profitable fabless/accelerator growth businesses and differ fundamentally from an integrated manufacturer's cash requirements. A revenue multiple ignores the very capex and margin risks driving Intel's DCF. The diagnostic implied-price interval is shown but rejected as a committee valuation range. No supported transaction multiple is used. No merger premium, liquidation value, tax-asset option, government guarantee, future subsidy receipts or speculative foundry spin-off value is asserted.
