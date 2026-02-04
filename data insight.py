import pandas as pd 
from pathlib import Path 

# Create output folders if not exists
Path('raw_data').mkdir(exist_ok=True)
Path('reports').mkdir(exist_ok=True)
files=Path('raw_data').glob('*.data')

for file in files:
    df=pd.read_csv(file,header=None)
    print(df.head(20))
    print(df.info())

    # Assign columns
    columns = [
    "age","workclass","fnlwgt","education","education_num",
    "marital_status","occupation","relationship","race","sex",
    "capital_gain","capital_loss","hours_per_week",
    "native_country","income"
    ]
    df.columns = columns
    
    # Trim whitespace from column
    for col in df.select_dtypes(include='object'):
        df[col]=df[col].str.strip()
    
    print(f'File Name:{file.name}')

    # Count ? before replacement
    question_count=int(df.isin(['?']).sum().sum())
    print('? symbol:',question_count)
    
    # Replace ? with NA
    df.replace("?", pd.NA, inplace=True)
    
    # Count nulls
    null_count=int(df.isna().sum().sum())
    print('Null values:',null_count)

    # Check negative numeric values
    number_df=df.select_dtypes(include='number')
    negative_count=int((number_df<0).sum().sum())
    print('Negative Values: ',negative_count)

    # Check duplicates
    duplicated_count=int(df.duplicated().sum())
    print('Duplicates: ',duplicated_count)

    # Generate summary report
    summary={
        'File': file.name,
        '? symbols':question_count,
        'Null values': null_count,
        'Negative values':negative_count,
        'Duplicates': duplicated_count
    }
    summary_df=pd.DataFrame([summary])
    summary_df.to_csv(
        f'reports/{file.stem}_summary.csv',
        index=False
    )
