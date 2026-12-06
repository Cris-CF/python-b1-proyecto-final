import pandas as pd
import os

class CSVFileManager:
  def __init__(self,path: str):
    self.path = path
  def read(self) -> pd.DataFrame: #devuelve un DataFrame, no un string
    return pd.read_csv(self.path)  
  def write(self,dataFrame): 
    file_exists = os.path.isfile(self.path)
    dataFrame.to_csv(
      self.path,
      mode="a",
      header=not file_exists,
      index=False,
    )