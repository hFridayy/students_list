from src.excel_lookup import find_student_in_excel

print(find_student_in_excel("digitalservicecenter.xlsx", "Садик"))

#import pandas as pd
#df = pd.read_excel("digitalservicecenter.xlsx", header=None)
#print(df.head(10))

import pandas as pd
#df = pd.read_excel("digitalservicecenter.xlsx", header=1)
#print(df.columns.tolist())