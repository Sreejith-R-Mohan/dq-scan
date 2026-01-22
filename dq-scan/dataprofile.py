import pandas as pd



class DataProfile:
    def __init__(self,df):
        self.df = df
        # print(df)
    


    def dataset_summary(self):
        row_count = len(self.df.index)
        column_count = len(self.df.columns)
        total_cells = column_count*row_count
        total_null_cells = self.df.isnull().sum().sum()
        try:
            total_null_percentage = '{0:.2f}'.format(total_null_cells / total_cells)
        except Exception as e:
            print(e)

        data_summary={"row_count":row_count,"column_count":column_count,"total_cells":total_cells,"total_null_cells":total_null_cells,"total_null_percentage":total_null_percentage}
        # print(data_summary)
        self.column_profile()


    def column_profile(self):
        for i in self.df.columns:
            print(f"{i}'s dtype ==> {self.df[i].dtype}")
