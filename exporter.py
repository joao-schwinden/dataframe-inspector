import json
import datetime
import core.profiler as profiler
import pandas as pd
from os import makedirs



def recieve_info(dataframe, now): 
    timestamp = now.strftime('%Y-%m-%d %H:%M:%S')
    time_info = str(timestamp)
    null_report = profiler.null_report(dataframe)
    duplicate_report = profiler.duplicate_report(dataframe)
    column_overview = profiler.column_overview(dataframe)
    outlier_report = profiler.outlier_report(dataframe)
    
    return {
        'generated_at' : time_info,
        'null_report' : null_report,
        'duplicate_report' : duplicate_report,
        'column_overview' : column_overview,
        'outlier_report' : outlier_report
    }


def to_json(dataframe):
    now = datetime.datetime.now()
    timestamp = now.strftime('%Y%m%d_%H%M%S')
    filename = f'reports/report_{timestamp}.json'
    report_info = recieve_info(dataframe, now)
    
    makedirs('reports', exist_ok=True)
    with open(filename, 'w', encoding='utf-8') as folder:
        json.dump(report_info, folder, indent=2, ensure_ascii=False) 