# M4 - Kolkata GMV Root Cause Analysis
## 1. Objective
Investigate why Kolkata GMV declined from Week 20 (17-23 Aug 2026) to Week 21 (24-30 Aug 2026).
## 2. Overall Business Impact
| Geography | Week 20 GMV | Week 21 GMV | Change |
|---|---:|---:|---:|
| Kolkata | 1,891,416 | 1,497,802 | -20.8% |
| Other India | 15,357,970 | 15,866,320 | +3.3% |
| All India | 17,249,386 | 17,364,122 | +0.7% |
Kolkata experienced a localized GMV decline while overall India GMV increased slightly.
## 3. Key Metrics - Kolkata
| Metric | Week 20 | Week 21 |
|---|---:|---:|
| GMV | 1,891,416 | 1,497,802 |
| Delivered Orders | 3,339 | 2,701 |
| AOV | 566.46 | 554.54 |
| Sessions | 19,664 | 19,382 |
| Session-to-order proxy | 16.98% | 13.94% |
GMV declined by 393,614 (20.8%). Sessions declined by approximately 1.4%, while delivered orders declined by approximately 19.1%.
This indicates that the decline was more closely associated with lower order generation relative to sessions than with a major traffic decline.
## 4. Platform Analysis
Android:
- GMV declined from 1,162,166 to 840,725.
- Session-to-order proxy declined from 17.06% to 12.30%.
iOS:
- Session-to-order proxy changed from 16.84% to 16.63%.
Web:
- Session-to-order proxy changed from 16.94% to 17.07%.
Android showed the largest deterioration in the session-to-order proxy and is a priority area for further investigation.
## 5. Cuisine Analysis
Pizza GMV declined from 417,514 to 305,921.
Chinese GMV declined from 289,843 to 221,017.
North Indian GMV declined from 242,038 to 189,458.
Several cuisine categories experienced lower GMV and delivered orders in Week 21.
## 6. Restaurant-Level Findings
Largest negative GMV changes among the listed restaurants:
| Restaurant | GMV Change |
|---|---:|
| Kol Pizza Kitchen 55 | -29,952 |
| Kol Pizza Kitchen 76 | -20,987 |
| Kol Pizza Kitchen 73 | -17,961 |
| Kol Pizza Kitchen 37 | -15,162 |
| Kol North Indian Kitchen 70 | -13,975 |
These restaurants are candidates for deeper operational investigation.
## 7. Weather and Festival Context
| Metric | Week 20 | Week 21 |
|---|---:|---:|
| Total rainfall (mm) | 90.8 | 240.7 |
| Average daily rainfall (mm) | 12.97 | 34.39 |
| Festival days | 0 | 0 |
Rainfall was substantially higher in Week 21. This may have contributed to demand changes, but this analysis does not establish a causal relationship.
## 8. Root Cause Assessment
The strongest observed signal is the decline in delivered orders despite relatively stable sessions.
Priority investigation areas:
1. Android platform order funnel and app experience.
2. Restaurant-level order declines, especially the listed Pizza restaurants.
3. Cuisine-level demand changes.
4. Possible relationship between higher rainfall and ordering behaviour.
## 9. Limitations
- Session-to-order percentage is a proxy, not a true user-level conversion rate.
- Weekly comparisons are observational and do not prove causation.
- Weather correlation does not prove rainfall caused the GMV decline.
- Further investigation is needed to identify the exact operational cause.
## 10. Conclusion
Kolkata GMV declined by 20.8% between Week 20 and Week 21, while All India GMV increased by approximately 0.7%.
The decline was primarily associated with fewer delivered orders and a lower session-to-order proxy. Android showed the largest platform-level deterioration. Restaurant, cuisine and weather patterns provide additional investigation leads.
