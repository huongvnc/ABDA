ABDA Option B | Eurostat regional panel | 15 December 2026

Open ABDA_Option_B.csv in R, Python or Excel using UTF-8 and comma delimiters.
Each of 189 regions in 20 countries contributes 13 rows from 2011 to 2023.
The included regions may represent only part of a country. Croatia contributes
one region, which supplies no information for within-country contrasts.
Germany has no complete matching series. No national bed data were substituted.

Sources and download steps
Open each link and use Download. Keep the codes and flags.
1. https://ec.europa.eu/eurostat/databrowser/view/hlth_cd_asdr2__custom_24775112/default/table?lang=en
Select annual rates for 2011–2023, all geographies, age TOTAL, sex T and both
ICD categories TOTAL and A-R_V-Y. Use Display settings to show codes only.
Download SDMX-CSV 1.0, All selected dimensions, without compression.
hlth_cd_asdr2.csv is the original code export. Eurostat_mortality.csv is the
regional subset with names from the corresponding JSON-stat export. Use
four-character NUTS 2 or equivalent regional codes, excluding EU aggregates.
The two all-cause codes cover different years. Keep one value per region-year.
2. https://ec.europa.eu/eurostat/databrowser/view/hlth_rs_bdsrg2/default/table?lang=en
3. https://ec.europa.eu/eurostat/databrowser/view/demo_r_d2jan/default/table?lang=en
For 2 and 3 choose Tab separated values, Full dataset and gzip compression.
The original .tsv.gz files are included alongside the extracted CSVs.
For a smaller spreadsheet download, select 2011–2023, all regions and number
(NR) for both tables, plus sex T and age TOTAL for population. Use All selected
dimensions. The default table may only display the last ten years.

Reproduction
Extract the archive. Run python rebuild.py with Python 3 and pandas installed.
This reads the named mortality subset and both compressed tables, then rebuilds
the CSV outputs locally. The script replaces generated CSVs in this directory.
coverage_all.csv retains all observed mortality rows with missing matches
left blank. complete_13y identifies the balanced sample. No values were imputed.
The merge uses exact region codes and years. Boundaries were not harmonised
across revisions. Sample selection and breaks can affect comparisons.

Data dictionary
country, country_iso3   Country name and three-letter identifier.
region, region_code     Regional label and geographical identifier.
year, period            Before 2011–19, during 2020–22, early_follow_up 2023.
mortality_per_100k      Age-standardised all-cause death rate per 100,000.
all_cause_code          Original Eurostat category for that observation.
beds                    Available hospital beds, absolute regional number.
population_jan1         Residents on 1 January of the same year.
beds_per_1000           1000 times beds divided by population_jan1. This
                        derived rate can differ from a midyear-based measure.
beds_2017_2019          Mean of three annual regional rates before COVID-19.
country_sample_mean     Unweighted mean of beds_2017_2019 across retained
                        regions in each country. It is a sample statistic.
beds_within_country     Regional baseline minus country_sample_mean.
Columns ending in _flag retain Eurostat flags. Blank means no flag supplied.
b indicates a break, d a differing definition, e an estimate and p provisional.
Check sensitivity to flagged values, particularly the low 2019 estimate for
Åland (FI20). These data support associations. One year of follow-up cannot
establish longer-term recovery.
