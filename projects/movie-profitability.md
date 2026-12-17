# Movie profitability

Three-person course project · Python · Regression · Neural networks

**5,438 films before cleaning**

## Can release and budget features explain movie profit?

We engineered release and budget features, then compared linear regression, a tree and a multilayer perceptron.

## Result

We generated estimates for three hypothetical films and compared prediction errors across model families. Our fitted linear model explained 22.3% of profit variance in the analysis sample.

## Building a consistent target

We extracted release year, month, season and day groups, handled missing values, reviewed outliers, encoded categories and checked predictor overlap with variance inflation factors. Our coursework defined a profit proxy as gross receipts less a budget adjusted using a 3.09% annual assumption. Marketing spend and distribution terms fall outside this proxy.

## Using the estimates

We examined regression coefficients and compared a decision tree with a multilayer perceptron. Three hypothetical releases turned those calculations into a planning exercise. A studio could vary budget assumptions and inspect how the estimates change. A chronological holdout would be needed before using them for future release forecasts.

## How much did the extra complexity buy?

The marketing notebook compares two nonlinear fits using root mean squared error in dollars. Squaring each error gives unusually large misses more influence. Select a result to inspect its meaning.

| Measure | Prediction error · RMSE |
| --- | ---: |
| Decision tree | $29,460,200 |
| Neural network | $29,198,321 |

### Decision tree

**$29.46M RMSE**

The tree splits films into groups using the available features. Its reported R² of 0.1501 provides the comparison point for the neural network on this evaluation.

> Tree RMSE · $29,460,200

### Neural network

**$29.20M RMSE**

The selected network used hidden layers of 32 and 16 units with ReLU activations. The notebook reports R² of 0.1651 and a convergence warning, so repeat runs are necessary to assess stability.

> RMSE reduction · $261,879, or about 0.89%

### Release scenarios

**3 hypothetical titles**

The notebook projected losses of $25.29M for Gorga, $8.85M for King Wolf and $5.36M for Hellish Gray. Even the largest projected loss is smaller than the model’s overall RMSE. These figures illustrate uncertainty around a release decision.

> Projected profit = gross receipts − adjusted budget

## Next check

I would use these scenarios to identify assumptions worth revisiting. The reported errors are too large to justify a confident release decision. The linear model’s in-sample fit belongs outside this error comparison.

## Evidence and scope

MKT 568 final notebook outputs. Figures are rounded. Scenario predictions use the course definition of profit.

[All projects](../README.md)
