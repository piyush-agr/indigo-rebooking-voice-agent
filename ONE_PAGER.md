# One-pager: IndiGo rebooking voice agent

Mesa case study on mock data. Not affiliated with IndiGo.

## Measured on Bolna

| Metric | Value |
|---|---|
| Median delay per turn | 0.80 s |
| Worst delay per turn | 1.58 s |
| Cost per completed call | $0.11 (three calls of 92 to 102 s, average 96 s) |

From seven web calls and 34 agent replies on 23 Dec 2026. Delay runs from the final transcript to the first agent audio, so it leaves out the pause before Bolna decides the caller has finished. These were browser calls in quiet conditions; phone calls may cost and sound different.

## Why it matters

- **9.82 lakh** IndiGo passengers were affected by cancellations in December 2025, when IndiGo cancelled 9.65% of its flights ([ETV Bharat/PTI on DGCA data](https://www.etvbharat.com/en/bharat/indigo-flight-cancellations-impacted-over-9-lakh-passengers-in-december-says-dgca-data-enn26020406427)). In August 2026 the rate was 0.33% ([Construction World](https://www.constructionworld.in/amp/transport-infrastructure/aviation-and-airport-infra/india-domestic-air-passenger-traffic-falls-0.18-per-cent-in-jan-aug/97889)).
- **One cancelled flight is about 140 calls** (estimate): 28.8 million passengers over 92 days at up to 2,244 flights a day ([IndiGo Q2 FY26](https://www.goindigo.in/press-releases/indigo-releases-q2-financial-results-of-fy-2026.html)). It assumes one call per passenger; group bookings would lower it.
- **The passenger chooses** an alternate flight or a refund. Less than 24 hours' notice can also trigger compensation, with exceptions such as extraordinary circumstances, so calling early matters ([DGCA CAR Section 3, Series M, Part IV, Rev. 3, 2019](https://livefromalounge.com/wp-content/uploads/2023/12/D3M-M4-1.pdf), paras 3.3.1 to 3.3.4). Later revisions were not checked.

## Business case (estimate)

| | Human | Voice agent |
|---|---|---|
| Rate | [$8 to $15 per productive hour](https://www.hivedesk.com/blog/outsourcing/bpo-pricing-guide-2026) | [$0.04 to $0.06 per minute](https://www.bolna.ai/docs/get-started/what-it-costs) |
| 96-second call | $0.21 to $0.40 | $0.11 (measured) |
| 9.82 lakh calls, human at the midpoint | about $301,000 | about $108,000 |

It assumes a human would take the same 96 seconds. A longer human call would widen the gap.
