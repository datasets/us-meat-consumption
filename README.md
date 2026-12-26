Americans now get more of their meat from chicken than from beef. In 2025 the US food supply provided 73 lb of chicken per person and 57 lb of beef; in 1976, when beef peaked, it was 89 lb of beef and 28 lb of chicken. This dataset gives pounds per person of beef, veal, pork, lamb, chicken, turkey and fish each year from 1909 to 2025, from the US Department of Agriculture.

## What stands out

- **Measured as boneless meat, chicken overtook beef in 2010** and is now well ahead: 73 lb against 57 lb a person in 2025. (On the retail-weight basis, which counts bone and skin, chicken passed beef in 1992.)
- **Chicken has grown sevenfold since 1909**, from 10 lb a person to 73 lb. Beef in 2025 was only a little above its 1909 level (51 lb); pork has stayed roughly between 35 and 50 lb for a century, apart from a dip to 30 lb in 1935, after the government paid farmers to cut pig numbers in 1933 and the drought of 1934.
- **The amount of meat per person hasn't fallen.** Red meat and poultry together came to 187 lb a person in 2025, the most on record and about the same as in 2000 (182 lb); the mix moved from red meat to poultry.
- **Fish is a small part of it**: about 19 lb a person in 2019, the last year in this USDA series.

## Data

`data/per-person.csv`: one row per year, 1909 to 2025 (117 rows), in pounds per person per year, boneless weight: beef, veal, pork, lamb, chicken, turkey, fish and shellfish, and totals for red meat, poultry and everything.

These are amounts available for people to eat (production plus imports minus exports, animal feed and change in stocks, divided by the population), not amounts eaten: they still include food later wasted in shops and homes, so actual eating is lower. Boneless weight leaves out bone and fat trimmed before eating, so it is lower than the retail-weight figures (such as "100 lb of chicken a year") often quoted. They are the standard measure of US meat consumption over time.

The rows to 2021 come from USDA's Food Availability Data System. From 2022 they come from USDA's Livestock and Meat Domestic Data, which measures the same thing in boneless retail weight; where the two overlap, beef, pork and turkey agree within half a pound and chicken within about half a pound (68.5 against 68.1 lb in 2021). The `source` column says which a row comes from. USDA has published no fish figure since 2019, so fish and the overall total are blank from 2020.

## Source and licence

US Department of Agriculture, Economic Research Service: [Food Availability (Per Capita) Data System](https://www.ers.usda.gov/data-products/food-availability-per-capita-data-system), red meat, poultry and fish table ([CSV](https://www.ers.usda.gov/media/5363/red-meat-poultry-and-fish.csv)); and [Livestock and Meat Domestic Data](https://www.ers.usda.gov/data-products/livestock-and-meat-domestic-data), meat supply and disappearance ([machine-readable files](https://www.ers.usda.gov/media/5539/livestock-domestic-data-machine-readable-files.zip)). Works of the US federal government, in the public domain in the United States. Please credit USDA ERS.

## Upkeep

Frozen snapshot, retrieved on 18 December 2026 (Livestock and Meat Domestic Data file dated 30 November 2026). The source files are kept in `archive/` with their checksums in `datapackage.json`; `python3 scripts/build.py` rebuilds the CSV from them.
