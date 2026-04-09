import numpy as np
import pandas as pd
import os


states = [
    'AC', 
          'AL', 'AP', 'AM', 'BA', 'CE', 'DF', 'ES', 'GO', 'MA', 'MS', 'MT', 'MG', 'PA', 'PB', 'PR', 'PE', 'PI', 'RJ', 'RN', 'RS', 'RO', 'RR', 'SC', 'SP', 'SE', 'TO', 'ac', 'al', 'ap', 'am', 'ba', 'ce', 'df', 'es', 'go', 'ma', 'ms', 'mt', 'mg', 'pa', 'pb', 'pr', 'pe', 'pi', 'rj', 'rn', 'rs', 'ro', 'rr', 'sc', 'sp', 'se', 'to', 'Ac', 'Al', 'Ap', 'Am', 'Ba', 'Ce', 'Df', 'Es', 'Go', 'Ma', 'Ms', 'Mt', 'Mg', 'Pa', 'Pb', 'Pr', 'Pe', 'Pi', 'Rj', 'Rn', 'Rs', 'Ro', 'Rr', 'Sc', 'Sp', 'Se', 'To', 'Acre', 'Alagoas', 'Amapá', 'Amazonas', 'Bahia', 'Ceará', 'Distrito Federal', 'Espirito Santo', 'Goiás', 'Maranhão', 'Mato Grosso do Sul', 'Mato Grosso', 'Minas Gerais', 'Pará', 'Paraíba', 'Paraná', 'Pernambuco', 'Piauí', 'Rio de Janeiro', 'Rio Grande do Norte', 'Rio Grande do Sul', 'Rondônia', 'Roraima', 'Santa Catarina', 'São Paulo', 'Sergipe', 'Tocantins', 'acre', 'alagoas', 'amapá', 'amazonas', 'bahia', 'ceará', 'distrito federal', 'espirito santo', 'goiás', 'maranhão', 'mato grosso do sul', 'mato grosso', 'minas gerais', 'pará', 'paraíba', 'paraná', 'pernambuco', 'piauí', 'rio de janeiro', 'rio grande do norte', 'rio grande do sul', 'rondônia', 'roraima', 'santa catarina', 'são paulo', 'sergipe', 'tocantins']

def dict_generate():
    random_dict = []
    for i in range(500):
        random_dict.append({
            'customer_id' : np.random.randint(low=1, high=500),
            'age' : np.random.randint(low=1, high=130,),
            'salary' : round(np.random.uniform(low=1000, high=100000), 2),
            'region' : np.random.choice(states),
            'purchases' : np.random.randint(low=-1000, high=10000),
            'score' : round(np.random.uniform(low=0, high=100),2),
            'churned' : np.random.choice([True, False])
        })
    return random_dict

def to_dataframe():
    random_dict = dict_generate()
    random_dataframe = pd.DataFrame(random_dict)
    return random_dataframe
    
def nulling_dataframe():
    rand_dataframe = to_dataframe()
    for i in range(95):
        choice = np.random.choice(rand_dataframe.index)
        rand_dataframe.loc[choice, np.random.choice(['age', 'salary'])] = np.nan
    return rand_dataframe

def creating_outliers():
    rand_dataframe = nulling_dataframe()
    for i in range(10):
        choice = np.random.choice(rand_dataframe.index)
        rand_dataframe.loc[choice, np.random.choice(['age', 'salary', 'score'])] = np.random.randint(low=-1000, high=1000)
    return rand_dataframe

def insert_duplicates():
    dataframe = creating_outliers()
    duplicate_rows = dataframe.sample(10)
    return pd.concat([dataframe, duplicate_rows], ignore_index=True)

def data_to_csv():
    dataframe = insert_duplicates()
    os.makedirs('data', exist_ok=True)
    dataframe.to_csv('data/clients.csv', sep=',', index=False)


if __name__ == '__main__':
    data_to_csv()