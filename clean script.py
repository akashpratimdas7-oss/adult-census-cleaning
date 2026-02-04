import pandas as pd 
from pathlib import Path 

# Create output folders if not exists
Path('raw_data').mkdir(exist_ok=True)
Path('reports').mkdir(exist_ok=True)
Path('clean_data').mkdir(exist_ok=True)

# Load all raw .data files
files=Path('raw_data').glob('*.data')

for file in files:
    print(f'\nFile:{file.name}')
    print('-----------Cleaning operation started---------')
    # Read file (no headers in raw data)
    df=pd.read_csv(file,header=None)
    
    # Count no of rows before
    rows_before=len(df)
    
    # Assign column names
    columns = [
    "age","workclass","fnlwgt","education","education_num",
    "marital_status","occupation","relationship","race","sex",
    "capital_gain","capital_loss","hours_per_week",
    "native_country","income"
    ]

    df.columns = columns
    
    # Trim whitespace from text columns
    for col in df.select_dtypes(include='object'):
        df[col]=df[col].str.strip()
    
    # Replace ? with missing values    
    df.replace('?',pd.NA,inplace=True)
    
    # Convert selected columns to numeric
    num_cols=['age','fnlwgt','education_num','hours_per_week']
    for col in num_cols:
      df[col]=pd.to_numeric(df[col],errors="coerce")
    
    # Drop rows missing critical fields
    imp_col=['age','income']
    df.dropna(subset=imp_col,inplace=True)
    
    # Fill remaining missing value
    df.fillna('Unknown',inplace=True)
    
    # Remove duplicate rows
    df=df.drop_duplicates()
    
    # No of rows after
    rows_after=len(df)
    
    # Save cleaned file
    df.to_csv(f'clean_data/{file.stem}_cleaned.csv',index=False)
    
    # Generate summary report
    summary={
        'File':file.name,
        'Rows Before':rows_before,
        'Rows After':rows_after,
        'Null':df.isna().sum().sum(),
        'Duplicate':df.duplicated().sum()
    }
    summary_df=pd.DataFrame([summary])
    summary_df.to_csv(f'reports/{file.stem}_after_clean_summary.csv',index=False)
    print('-----------File cleaned and saved sucessfullyS-------')