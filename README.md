# Solar vs grid street lighting over ten years

A road that needs 700 m of new service at CNY 85/m gives solar a present cost advantage of just CNY 940.58. Budget two battery visits in years 4 and 8 instead of one in year 5 and grid comes out CNY 14,095.75 lower. Compare only designs meeting the same maintained light levels, schedule and availability.

[Study and data](https://doi.org/10.5281/zenodo.25549759) · [Calculator](https://huggingface.co/spaces/JieyaoLighting/solar-grid-street-light-cost) · [Buyer guide](https://www.jieyaolighting.com/news/solar-vs-grid-street-lights-which-costs-less-over-10-years-) · [Jieyao Lighting](https://www.jieyaolighting.com)

## Repeat the work

Open index.html offline, or run Python 3.9+ from this directory. No third-party dependencies.

    python -m unittest
    python tco.py
    python -c "from tco import model; print(model(metres=700, years=(4,8))[0])"

The script overwrites scenarios.csv (inputs and totals) and cashflows.csv (annual outlays by case). In the tool set the route, then type 4,8 for visits. Use 0 for no visit. Exported CSV contains the current case only. Input order in CSV can differ. Use column names. A slash separates event years in study tables. The browser accepts commas.

## Basis

Only kit and head in the default case are historical unit prices. Oct 2026, integrated 150 W class solar package including panel, controller and battery, quantity unspecified, CNY 1,945. Dec 2026, modular 150 W class grid luminaire at 2,100 units, CNY 220. Both EXW, no pole or civil works in these figures. Neither price is a current 35-point offer. A 130 W panel and 12 V 100 Ah nominal pack do not establish output or autonomy. No matched photometry. All other defaults are illustrative, including the grid meter load. Replace them before use.

* ns and ng count solar and grid points independently. kit/head and solar_site/grid_site are upfront CNY per point. Site allowances cover all other per-point costs you choose to include. Add delivery, taxes, pole, foundation and labour as needed. Do not double count route or connection.
* metres times rate in CNY/m is the extra paid grid route. connection is a separate one-off total. Existing service is represented by zero route and connection only if usable without extra work.
* solar_om/grid_om are constant annual CNY per point. battery is installed service CNY per solar point in each listed year. wh is metered Wh per grid point per night for 365 nights per year. tariff is CNY/kWh.
* Year 0 is immediate. Discount annual costs at year end using real discount in percent. Ten years, constant CNY, zero residual, no financing, inflation, carbon credit or outage penalty. solar/grid are undiscounted and solar_pv/grid_pv are present costs. route_tie and route_tie_pv are total upfront route charges in CNY that equalize cost, holding connection fixed. Negative means solar already costs less with a free route. No physical distance follows from a zero unit rate.
* No empirical probabilities. The bulk_test case changes head price to a hypothetical CNY 320. No volume discount is inferred. Compare using unrounded inputs. Outputs rounded to six decimals may differ by a few millionths after addition.

## Attribution

Jay · Yangzhou Jieyao Lighting Equipment Co., Ltd. · jay@jieyaolighting.com · 1.0. We supply both options. AI assisted drafting, programming and checks. Code under MIT. Report, documentation and original data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Jay and the DOI, link the license and mark changes. Original quotations, customer information and photographs excluded.
