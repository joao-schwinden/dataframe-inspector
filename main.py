import argparse
import pandas as pd
import core.loader as loader
import core.profiler as profiler
import core.exporter as exporter
import os
import json

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def wait_input():
    input('Aperte enter para continuar')

def menu(df, filepath):
    df_lenght = len(df)
    df_columns_count = len(df.columns)

    return f'''=== Dataset Inspector ===

File : {filepath}
Lines  : {df_lenght}
Columns : {df_columns_count}

[1] Column overview    
[2] Null report        
[3] Duplicate report    
[4] Outlier report      
[5] Export JSON report  
[6] Exit
'''

def main():

    parser = argparse.ArgumentParser()
    parser.add_argument('--file', help='Open CSV file from path', required=True)
    args = parser.parse_args()

    filepath = args.file
    df = loader.open_csv(filepath)

    while True:
        clear()
        print(menu(df, filepath))
        opt = str(input('Type the option youu want to use: ').strip())

        match opt:
            case '1':
                clear()
                loader.show_csv(df)
                wait_input()

            case '2':
                clear()
                print(json.dumps(profiler.null_report(df), indent=2))
                wait_input()

            case '3':
                clear()
                print(json.dumps(profiler.duplicate_report(df), indent=2))
                wait_input()

            case '4':
                clear()
                print(json.dumps(profiler.outlier_report(df), indent=2))
                wait_input()

            case '5':
                exporter.to_json(df)
                print('Succesfull exported!')
                wait_input()
            case '6':
                clear()
                print('Stoping the system!')
                break

            case _:
                clear()
                print('This function is not supported')
                wait_input()

if __name__ == '__main__':
    main()
