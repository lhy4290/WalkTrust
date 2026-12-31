# Data catalogue

The files retain their original names and bytes. A date in a filename identifies the data vintage or the date of a local snapshot. The folders separate inputs to the walking study from contextual layers and later checks. The interactive report reads its own embedded results and does not fetch these files.

| Directory | Contents and attribution |
| --- | --- |
| [01-sidewalks](01-sidewalks/) | Da’an subset of the [National Land Management Agency sidewalk inventory](https://data.gov.tw/dataset/58791), June 2026, WGS84. |
| [02-crashes](02-crashes/) | Pedestrian crash records filtered from [Taipei City injury and fatal crash data](https://data.gov.tw/dataset/130110), 2021–2025. Recorded locations alone cannot establish causality. |
| [03-population](03-population/) | November 2026 [Taipei Department of Civil Affairs counts by age](https://data.gov.tw/dataset/136896), joined to boundaries aggregated from [Taipei neighborhood polygons](https://data.gov.tw/dataset/121424). |
| [04-schools](04-schools/) | [Taipei Department of Education school addresses](https://data.gov.tw/dataset/121225) matched to [OpenAddresses](https://openaddresses.io/) points under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Points represent addresses, not gates. |
| [05-hospitals](05-hospitals/) | [Taipei Department of Health hospital locations](https://data.gov.tw/dataset/133342). Contextual layer. |
| [06-network](06-network/) | Walking links from Overture Maps 2026-12-16.0, © OpenStreetMap contributors, ODbL. |
| [07-transit](07-transit/) | [Taipei Metro entrances](https://data.gov.tw/dataset/128428) and bus stops from Overture Maps 2026-12-16.0, © OpenStreetMap contributors, ODbL. |
| [08-places](08-places/) | Places with confidence of at least 0.5. Credit to Overture Maps Foundation and its data providers, release 2026-12-16.0. See [provider credits and licenses](https://docs.overturemaps.org/attribution/). |
| [09-city-layers](09-city-layers/) | Later downloads used for cross-checks. Taipei City New Construction Office [roads](https://data.gov.tw/dataset/156810), sidewalks (dataset IDs 134905, 134908, 134911–134916 and 134777), and Taipei Traffic Engineering Office [markings](https://data.gov.tw/dataset/145867). These snapshots cannot replace missing historical inputs. |

Taiwan government data are covered by the [Open Government Data License 1.0](https://data.gov.tw/license). The street network and bus stop databases retain the [Open Database License](https://www.openstreetmap.org/copyright). Check individual source terms before combining layers. For metric distances, transform longitude and latitude to EPSG:3826 first.

Run `python tools/report.py check` from the repository root to compare all 16 files against [SHA256SUMS](SHA256SUMS).
