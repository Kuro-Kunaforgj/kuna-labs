# Surgical scheduling

Course exercises · pandas · SQLite · Regression

**44,286 rows**

## How can a scheduling file be analyzed in batches?

I processed CSV data in 2,000-row chunks, filtered surgical specialties and examined setup-time outliers using the interquartile range.

## Result

I compared regression errors, visualized operating-room timing patterns and explored how TF-IDF and n-grams could classify procedure descriptions.

## Working with operational records

I read 44,286 rows in chunks of 2,000, selected a surgical area and specialty, then wrote the relevant fields to a new CSV. I wrote the header once and appended later batches. This kept the extract consistent without loading all rows at once.

## Two ways to examine timing

I compared mean and median preparation times and used boxplots before and after an interquartile-range filter. Unusually long setup times merit review because they can represent genuine complex cases. Separate exercises compared linear and nearest-neighbor regression using absolute and squared errors.

## How a large file becomes a scheduling extract

The Python exercise read 44,286 rows in batches. The charted preparation-time analysis and the regression exercises answer separate questions about variability and prediction error.

### Read the CSV

**23 batches at 2,000 rows**

Twenty-two full batches account for 44,000 rows. The last 286 rows still pass through the specialty filter. Writing the header once prevents a column name from appearing as an observation in the combined file.

> 44,286 = 22 × 2,000 + 286

### Review setup times

**Median and spread**

A small number of long preparations can move the mean. Comparing the median and the middle half of the distribution before and after filtering makes that sensitivity visible.

> Interquartile range = 75th percentile − 25th percentile

### Compare estimates

**Absolute and squared error**

For illustrative misses of 5 and 25 minutes, mean absolute error is 15 minutes. Root mean squared error is about 18 minutes because the long miss receives more weight. The choice matters for a schedule with limited slack.

> RMSE = √((5² + 25²) ÷ 2) ≈ 18.03 minutes

### Procedure text

**Single words and phrases**

TF-IDF weights terms by how distinctive they are across records. Two-word phrases can preserve context that disappears when every term is treated independently. A fair comparison would fit the vocabulary on training records only.

> Procedure description → terms → weighted features

## Next check

I would preserve unusual cases in a separate review file and compare results with and without them. Removing genuine long procedures could leave a schedule with too little preparation time.

## Evidence and scope

MIS 502 CSV processing, visualization, regression and text exercises. Batch counts below are calculated from the source row count.

[All projects](../README.md)
