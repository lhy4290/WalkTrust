# WalkTrust

[Explore the interactive study](https://lhy4290.github.io/WalkTrust/) · [Download the offline page](https://raw.githubusercontent.com/lhy4290/WalkTrust/main/index.html)

In Taipei’s Da’an District, several routes to school can share a single stretch of sidewalk. Improving that stretch could help several routes at once. What happens if the map has the wrong width, or shows a gap where the sidewalk is continuous?

I tested how those errors affect the choice of segments under a fixed length limit. In the main simulation, an optimized plan outperformed two simple rules on average. Yet it came within 20% of the gain achievable with accurate information in only **229 of 1,000 trials**.

## Study area and route definition

The study covers **64 shortest routes** between 14 metro stations and 30 schools. The district analysis includes 494 road segments totaling 61.55 km. These are modeled routes. Students’ actual trips were not tracked.

I counted the distance along each route where the map indicated a narrow or discontinuous sidewalk. A route met the study criterion if that distance totaled **less than 20 m**. On the original map, 40 routes met the criterion and 24 (37.5%) fell short. This threshold describes mapped continuity and width. It does not certify a route as safe.

## How the comparison works

1. Overlay pedestrian links and sidewalk records. Measure lengths in Taiwan’s TWD97 / TM2 zone 121 coordinate system (EPSG:3826). Exclude alleys without width data from improvement candidates.
2. Use mixed-integer optimization to select whole segments that maximize the number of qualifying routes. Break ties by choosing the shorter plan. Compare this with fixing the longest gaps first, prioritizing routes closest to qualifying, and selecting segments at random.
3. Keep the map-based plans fixed and simulate errors. Each length limit combines three assumed rates of missed gaps and three rates of false alarms (5%, 10%, 20%) with two error patterns. Errors occur independently by segment or together along a named road. Each of the 54 scenarios has 1,000 trials.
4. For each simulated network, solve again with its conditions known. Measure the share of that potential gain lost by using the original plan. If reselecting segments adds no qualifying routes, loss is zero.

## Results

To pass the comparison rule, optimization had to add at least two more qualifying routes on average than the better of the two simple rules and match or beat it in at least 90% of trials.

| Length limit | Length selected by optimization | Scenarios passing both criteria |
| ---: | ---: | ---: |
| 250 m | 237 m | 0 of 18 |
| 500 m | 486 m | 16 of 18 |
| 1,000 m | 906 m | 0 of 18 |

These counts describe a grid of assumptions. They do not estimate the probability of success or establish an ideal budget.

### Main scenario

With a 500 m limit and independent errors of 10% in each direction, the mean numbers of additional qualifying routes were as follows.

| Selection method | Mean gain in routes |
| --- | ---: |
| Optimization | 6.30 |
| Closest to qualifying first | 3.81 |
| Random selection | 1.56 |
| Longest gap first | 0.78 |

Optimization gained **2.49** routes over the stronger simple rule and matched or beat it in **95.9%** of trials. Two sensitivity checks reversed the pass decision. One corrected the distance traversed on each segment. The other ranked near-threshold routes by the length of work required.

Mean improvement loss was **39.08%**. Only **22.9%** of trials kept loss at or below 20%, well short of the prespecified 90% target. A plan can beat a simple rule while still missing much of the potential gain.

The proposed inspection ranking did not consistently outperform random checks. A separate crash analysis found no statistically significant association. The study cannot establish whether construction would reduce crashes.

## Reading the interactive page

The page is in Traditional Chinese. Select a cell under **研究發現** to load that scenario into A. B initially changes only the length limit. Under **互動實驗**, change one assumption at a time and compare the route gains and losses. The controls read precomputed results. The map stays fixed because the page contains no scenario-specific construction locations.

Save `index.html` and open it in a browser to use the page offline. This repository distributes the interactive report and its embedded summaries. Some original inputs are missing, so the entire network cannot be rebuilt from this release. Field calibration and participant testing remain outstanding. The error rates are assumptions.

## Data and research credits

The study uses Taiwan’s National Land Management Agency sidewalk inventory, Taipei City road, facility, school and boundary data, and Taipei Metro entrance records under the [Open Government Data License](https://data.gov.tw/license). The pedestrian network comes from [Overture Maps](https://docs.overturemaps.org/attribution/) (2026-12-16.0). © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). The derived network database remains under ODbL.

I set the decision thresholds and research priorities. AI tools assisted with data preparation, analysis code, interface development and testing.

## Working with the public project

The [data catalogue](data/README.md) lists the 16 public input and reference files, their origins and licensing. Some layers were gathered for context or cross-checks. The report does not load the data folder at runtime.

The site ships as one self-contained source file. Use Python 3.10 or later to check the files, inspect the comparison logic or edit the presentation locally. No package installation is required.

```sh
python tools/report.py check
python tools/report.py unpack work
python tools/report.py build work preview.html
```

Open `preview.html` in a browser. The unpack command creates a new directory with the HTML template, stylesheet, comparison logic and map rendering code. It leaves the research summaries in the template. Both output paths must be new. Without edits the rebuilt page matches the original byte for byte.

The check command verifies file hashes and recomputes the table of passing scenarios from the published outputs. It does not rerun the private research pipeline or reproduce the original simulations.
