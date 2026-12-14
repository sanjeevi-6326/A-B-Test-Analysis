# A/B Test Analysis: Checkout Button

**Bottom line: roll out button B.** Conversion was 11.46% against 9.54% for A, and the difference is statistically significant (p = 0.0017).

![Chart](ab_chart.png)

## Results
| Group | Users | Conversions | Rate |
|---|---|---|---|
| A (old) | 5,000 | 477 | 9.54% |
| B (new) | 5,000 | 573 | 11.46% |

- Difference: 1.92 percentage points (relative lift 20.1%)
- 95% confidence interval: 0.72 to 3.12 points
- Two-proportion z-test: z = 3.13, p = 0.0017

## Business meaning
At the same traffic, B gives about 192 extra conversions per 10,000 visitors. The plausible range is about 72 to 312.

## Method and choices
Null hypothesis: both buttons convert equally. A two-sided test at 5% significance was used because B could also be worse. The z-test suits a yes/no outcome with a large sample.

## Limitations
The data is simulated. The analysis does not cover order value, device type, test duration or novelty effects.

## Recommendation
Release B gradually, and monitor conversion rate and average order value.

## What I would do differently next time
Calculate the required sample size before starting the test.

## Run
`python make_data.py && python analyse.py`
