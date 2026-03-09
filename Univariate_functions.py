import numpy as np

class UnivariateFunctions:

    # selecting quantitative and qualitative columns using traditional method
    def QuanQualInit(dataset):
        quantitative_columns = []
        qualitative_columns = []
        for col in dataset.columns:
            if dataset[col].dtype == 'object' or dataset[col].dtype == 'string':
                qualitative_columns.append(col)
            else:
                quantitative_columns.append(col)
        return quantitative_columns, qualitative_columns
    
    # selecting quantitative and qualitative columns using list comprehension
    def QuanQualList(dataset):
        quantitative_columns = []
        qualitative_columns = []
        quantitative_columns = [col for col in dataset.columns if dataset[col].dtype in ['int64', 'float64']]
        qualitative_columns = [col for col in dataset.columns if dataset[col].dtype == 'object']
        return quantitative_columns, qualitative_columns
    
    # selecting columns with all numeric data types and all non-numeric data types
    def QuanQualList2(dataset):
        quantitative_columns = dataset.select_dtypes(include=np.number).columns
        qualitative_columns = dataset.select_dtypes(include='object').columns
        return quantitative_columns, qualitative_columns