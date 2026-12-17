"""Compare row and order totals. No customer identifiers appear in the output."""
import sys
from pathlib import Path
import pandas as pd

def audit(data):
    key, amount = 'Order ID', 'Order Amount (INR)'
    if data[[key,amount]].isna().any().any():
        raise ValueError('Resolve missing keys and amounts first')
    groups = data.groupby(key)
    if (groups[amount].nunique() > 1).any():
        raise ValueError('Resolve conflicting amounts before summing')
    raw = data[amount].sum()
    unique = groups[amount].first().sum()
    print('Rows and unique orders', len(data), len(groups))
    print('All-status amounts in INR by row and by order', raw, unique)
    print('Difference in INR', raw - unique)
    for column in ('Order Date','Order Status'):
        print('IDs with conflicting values for', column,
              (groups[column].nunique(dropna=False)>1).sum())

if __name__ == '__main__':
    if len(sys.argv) > 1:
        frame = pd.read_excel(sys.argv[1])
    else:
        print('Synthetic demonstration')
        frame = pd.read_csv(Path(__file__).with_name('sample.csv'))
    audit(frame)
