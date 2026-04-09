import pandas as pd

def null_report(dataframe):
    nulls = dataframe.isnull()
    
    df_null = nulls.sum()
    df_percent = ((nulls.mean()) * 100)
    critic_columns = []
    for key, value in df_percent.items():
        if value >= 10:
            critic_columns.append({key : value})
    return {
'nulls_quantity' : {key : value for key, value in df_null.items()},
'null_percentage' : {key : f'{round(value, 2)}%' for key, value in df_percent.items()},
'critic_columns' : critic_columns
}


def duplicate_report(dataframe):
    duplicateds = dataframe.duplicated()
    
    qtd_of_duplicated = int(duplicateds.sum())
    
    percent_of_duplicated = round((qtd_of_duplicated / len(dataframe) * 100), 2)
    
    duplicated_lines = dataframe[duplicateds].head(5).to_dict(orient='records')
    return {
'duplicated_quantity' : qtd_of_duplicated,
'percent_of_duplicated' : f'{percent_of_duplicated}%',
'duplicated_lines' : duplicated_lines
    }
    

def column_overview(dataframe):
    columns_info = {}
    for column in dataframe.columns:
        column_type = dataframe[column].dtype
        unique_values = len(dataframe[column].unique())
        
        if column_type.name == 'int64' or column_type.name == 'float64':
            min_value = float(dataframe[column].min())
            max_value = float(dataframe[column].max())
            mean_of_columns = float(round(dataframe[column].mean(), 2))
        else:
            min_value = None
            max_value = None
            mean_of_columns = None  
        
        
        columns_info.update( {
            column : {
            'dtype' : column_type.name,
            'unique_values' : unique_values,
            'min' : min_value,
            'max' : max_value,
            'mean' : mean_of_columns
            }
        }
                            )
    return columns_info


def outlier_report(dataframe):
    outliers_show = {}
    
    for column in dataframe.columns:
        column_type = dataframe[column].dtype
    
        if column_type.name not in ['int64', 'float64']:
            continue
        
        q1 = dataframe[column].quantile(0.25)
        q3 = dataframe[column].quantile(0.75)
        iqr = q3 - q1
        
        lower_limit = q1 - 1.5 * iqr
        upper_limit = q3 + 1.5 * iqr 
         
        
        condition = (dataframe[column] < lower_limit) | (dataframe[column] > upper_limit)
        outlier_values = [float(v) for v in dataframe[column][condition].tolist()]
        
        outliers_show.update({
            column : {
                'outlier_count' : len(outlier_values),
                'lower_limit' : float(round(lower_limit, 2)),
                'upper_limit' : float(round(upper_limit, 2)),
                'outlier_values' : outlier_values
            }}
        )
    return outliers_show
