# SMS classification

Course exercise · NLTK · TF-IDF · scikit-learn

**3 model families**

## How can messages be categorized from text?

I explored tokenization, stemming, word counts and TF-IDF with logistic regression, random forests and gradient boosting.

## Result

I compared three classifier families and used confusion matrices to distinguish unwanted messages that get through from legitimate messages that get blocked.

## Comparing text representations

I explored a simple keyword-based classifier and then prepared messages with tokenization, stop-word filtering and Porter stemming. I compared term counts with TF-IDF, which reduces the influence of terms found throughout the collection.

## Choosing an evaluation method

I compared logistic regression, random forest and gradient boosting. A false positive hides a legitimate message and a false negative lets unwanted text through. Looking at those errors separately helps decide whether messages should be quarantined or only flagged for review.

## How a message becomes a set of features

Consider the illustrative texts “Claim your prize”, “Claim your ticket” and “Confirm your ticket”. Switch between representations to see which information survives preprocessing.

### Keyword rule

**One term can mislead**

A rule that flags the word “claim” would catch both the prize offer and a possible ticket notification. It is easy to explain but cannot distinguish these two contexts by itself.

> 2 of 3 examples contain “claim”

### Word counts

**One column per token**

After lowercasing and removing “your”, the first two messages share one term. Stemming can bring related word forms together. A count vector records how often a term occurs but loses word order.

> First message · claim 1, prize 1, ticket 0

### TF-IDF

**Rare words gain weight**

“Prize” occurs in one message and “ticket” occurs in two. Under a simple unsmoothed inverse-document-frequency formula, “prize” has a larger weight. That makes it distinctive in this tiny collection without proving that it indicates spam.

> ln(3 ÷ 1) ≈ 1.10 versus ln(3 ÷ 2) ≈ 0.41

### Classifier review

**Two kinds of error**

I compared logistic regression, random forest and gradient boosting through their confusion matrices. The most consequential cell for a blocking policy is often the legitimate messages classified as spam.

> Precision = correctly flagged spam ÷ all flagged messages

## Next check

Before allowing automated blocking, I would inspect misclassified legitimate messages and choose a threshold on validation data. A review folder gives a user a way to recover an incorrectly flagged message.

## Evidence and scope

Text mining coursework and classifier comparisons. The three short messages are newly written examples, with no private messages reproduced.

[All projects](../README.md)
