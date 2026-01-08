import pandas as pd
from flask import session
def save_result():
    marks=session.get("total_marks")
    mental_status=""
    if marks>=0 and marks<=10:
        mental_status="Mentally fit"
    elif marks>=11 and marks<=25:
        mental_status="Initial"
    elif marks>=26 and marks<=40:
        mental_status="Moderate"
    else:
        mental_status="Critical"
    fpath="static/knowledge_base"
    result_df=pd.read_excel(fpath+"/MH_Resultknowledge.xlsx")
    new_row={"Name":session.get("uname"),"Email":session.get("uemail"),
             "Gender":session.get("ugender"),"Age":session.get("uage"),
             "Score":session.get("total_marks"),"Status":mental_status} #new dict
    new_row_df=pd.DataFrame([new_row]) #new df
    # concatenating old new dataframe
    new_result_df=pd.concat([result_df,new_row_df],ignore_index=True)
    #writing new dataframe into excel
    new_result_df.to_excel(fpath+"/MH_Resultknowledge.xlsx",index=False)
    session.pop("uname",None)
    session.pop("uemail",None)
    session.pop("ugender",None)
    session.pop("uage",None)
    #session.pop("total_marks",None)