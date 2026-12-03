import pandas as pd

path = "/Users/saroj/Documents/python- excel & rag/sample pdf/Monthly budget.xlsx"
df=pd.read_excel(path)
print(df)

print(dir(pd))

sheets=pd.read_excel(path,sheet_name=None)
print(sheets.keys())