import pandas as pd
from tabulate import tabulate

def open_csv(filepath):
    try:
        dataframe = pd.read_csv(filepath)
        return dataframe
    except FileNotFoundError:
        raise FileNotFoundError(f'File not found: {filepath}')
        
def show_csv(data):
    
    print(tabulate(data.head(5), headers="keys", tablefmt="rounded_outline", showindex=True))
    print()
    data.info()
    