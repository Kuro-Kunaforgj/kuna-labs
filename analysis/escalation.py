"""Reconstruct validation metrics at threshold 0.3446 from aggregate counts."""


def evaluate(tp, fp, fn, tn):
    counts = (tp, fp, fn, tn)
    if any(type(n) is not int or n < 0 for n in counts):
        raise ValueError('Expected nonnegative integer counts')
    if not (tp + fp and tp + fn):
        raise ValueError('Both actual and predicted positives are required')
    return {
        'reviews': tp + fp,
        'automated': tn + fn,
        'precision': tp / (tp + fp),
        'recall': tp / (tp + fn),
        'review_share': (tp + fp) / sum(counts),
    }


if __name__ == '__main__':
    result = evaluate(tp=1224, fp=509, fn=381, tn=5886)
    for label, value in result.items():
        print(label, value if isinstance(value, int) else f'{value:.2%}')
