import pandas as pd 
from pathlib import Path 

Path('reports').mkdir(exist_ok=True)
files=Path('raw_data').glob('*.data')

for file in files:
    df=pd.read_csv(file,header=None)
    print(df.head())
    print(df.info())

    columns = [
    "age","workclass","fnlwgt","education","education_num",
    "marital_status","occupation","relationship","race","sex",
    "capital_gain","capital_loss","hours_per_week",
    "native_country","income"
    ]

    df.columns = columns

    print(f'File Name:{file.name}')

    print('? symbol in:',df.isin(['?']).sum())

    print('Null values:',df.isna().sum())

    number_df=df.select_dtypes(include='number')
    print('Negative Values: ',(number_df<0).sum())


    print('Duplicates: ',df.duplicated().sum())

    summary={
        'File': file.name,
        '? symbols':int(df.isin(['?']).sum().sum()),
        'Null values': int(df.isna().sum().sum()),
        'Negative values':int((number_df<0).sum().sum()),
        'Duplicates': int(df.duplicated().sum())
    }
    summary_df=pd.DataFrame([summary])
    summary_df.to_csv(
        f'reports/{file.stem}_summary.csv',
        index=False
    )
