import pandas as pd

def normalize_name(value: str) -> str:
    value = " ".join(value.lower().split())
    return value 


def find_student_in_excel(excel_path: str, entered_name: str):
    df = pd.read_excel(excel_path, header=1)
    df["name_normalized"] = df["ФИО"].astype(str).apply(normalize_name)
    target = normalize_name(entered_name)
    matches = df[df["name_normalized"] == target]
    
    if len(matches) == 0:
        raise ValueError("no student was found")

    elif len(matches) > 1:
        raise ValueError("more than one student") 

    else: 
        row = matches.iloc[0]
        return {"name": row["ФИО"], "view_id": str(row["ID"])} 