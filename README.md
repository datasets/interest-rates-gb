<a className="gh-badge" href="https://datahub.io/core/interest-rates-gb"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

The history of the Bank of England's interest rate, also called Bank Rate or the base rate: every change since 1694. It peaked at 17% in 1979 and fell to 0.1% in March 2020, the lowest in the Bank's history of more than 300 years. It climbed to 5.25% in August 2023, came down to 3.75% by December 2025 and was raised to 4% in November 2026. The data comes from the Bank of England.

The data is updated monthly by a scheduled GitHub Actions job.

## Data

Data comes from the Bank of England: its [Official Bank Rate history](https://www.bankofengland.co.uk/boeapps/database/Bank-Rate.asp) for changes since 1975, and its [Bank Rate spreadsheet](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls) for everything back to 1694.

There is one row for each change, in date order; the rate holds until the next row. It is the Bank Rate, minimum lending rate, minimum band 1 dealing rate, repo rate or official Bank Rate depending on the era. For early changes where the source gives only a month, the date is the first of that month.

## Automation
Up-to-date (auto-updates every month) interest-rate-gb dataset could be found on the datahub.io: https://datahub.io/core/interest-rates-gb

## License

Public Domain Dedication and License.