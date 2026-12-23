In 1742 about one in 19 people in Norway died. This dataset has Norway's births, deaths and population for every year since 1735, with marriages, divorces, stillbirths, infant deaths and migration added as the records begin.

Updated annually, when Statistics Norway adds a year. The latest full year is 2025, when 55,000 people were born and 45,000 died.

## What stands out

- **1742 had the highest death rate,** 52 deaths per 1,000 people. In 1773 it was 47. In both years about twice as many people died as were born. The rate today is 8.
- **Deaths have outnumbered births in nine years, and never since 1813.** The closest since 1815 was 2022, when there were 5,700 more births than deaths.
- **1918 is the peak of the 20th century,** at 17 per 1,000. Some 44,000 people died, about 9,500 more than the year before. Statistics Norway reports a [study](https://www.ssb.no/a/ukens_statistikk/utg/9910/14.shtml) that puts deaths from the Spanish flu at 13,000 to 15,000, some of them in 1919.
- **Emigration shrank the country in 1881 and 1882.** They are the only years since 1816 when the population fell. In 1882 alone 29,000 people left for other continents, 15 in every 1,000. From 1865 to 1930 about 780,000 did.
- **Arrivals in 2022 beat the peak for emigration overseas.** About 90,000 people moved to Norway, 17 in every 1,000. More than a third were [Ukrainian citizens](https://www.ssb.no/en/statbank/table/05476).
- **Few babies die now.** In 1839 there were 158 deaths of children under one for every 1,000 births. In 2025 there were fewer than two.

## Data

`data/norway-population-changes.csv` has one row per year and one column per measure. A blank means the source has no figure. The 2026 row has only the population on 1 January.

| Measure | Years |
| --- | --- |
| Births, deaths | 1735 to 2025 |
| Births outside marriage | 1770 to 1783, then from 1801 |
| Marriages | 1770 to 2024, with gaps |
| Stillbirths | from 1801 |
| Emigration | 1821, 1825, then from 1836, except 1941 to 1945 |
| Infant deaths | from 1836 |
| Divorces | 1886 to 2020, and 2024 |
| Immigration | from 1951 |

We worked out the rates per 1,000 people from the average population in each year. They differ from Statistics Norway's own by less than 0.1. They aren't adjusted for age.

## Caveats

- **The early figures are less certain.** They come from the clergy's returns, which had no fixed form before 1735 and no standard sheet until 1775. The first full census was in 1769. Up to 1815 the population is an estimate of the year's average. Later figures are for 1 January. Norway's public health institute [calls the 1700s data very uncertain](https://www.fhi.no/he/folkehelserapporten/samfunn/dodelighet/).
- **Emigration changes meaning in 1951.** Until 1950 it counts only people who left for other continents, so moves to Sweden or Denmark are missing. From 1951 it counts moves to any country. Don't read the two as one trend.
- **Emigration is probably too low,** because not everyone who leaves reports it. Figures from 1836 to 1865 are rounded. Statistics Norway [says](https://www.ssb.no/statbank1/table/05869/) its emigration figures for 1960, 1970 and 1980 are too high.
- **Marriages and divorces are blank for 2021 to 2023 and 2025.** The source table shows 0, which can't be right. Statistics Norway has marriages for those years in [table 05713](https://www.ssb.no/en/statbank/table/05713): 16,050 in 2021, 20,769 in 2022, 19,988 in 2023 and 21,574 in 2025.

The data doesn't show why a year was good or bad. The public health institute links the deadly years of the 1700s to poor harvests and epidemics.

## Source and licence

Source: Statistics Norway, [table 05803](https://www.ssb.no/en/statbank/table/05803), updated 15 April 2026 and retrieved 23 December 2026. Statistics Norway took the figures for 1735 to 1815, and 1838, from Michael Drake's *Population and Society in Norway 1735-1865* (1969), as its [older version of the table](https://www.ssb.no/a/histstat/tabeller/3-13.html) says. How the records were collected is described in [Historical Statistics 1994](https://www.ssb.no/a/histstat/tabeller/kap03.html) (in Norwegian).

Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Statistics Norway's licence page](https://www.ssb.no/en/diverse/lisens) says: "We use the licence Creative Commons Attribution 4.0 International (CC BY 4.0)". We blanked the false zeros, and worked out the rates and, from 1816, the average population. Statistics Norway hasn't endorsed this version. DataHub's own work is under the same licence.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/norway-births-and-deaths/blob/main/.github/workflows/update.yml) downloads the table on the 17th of March, May and September. The build stops if a measure changes, a year is missing or the rates don't match. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
