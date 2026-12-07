import pandas as pd
import os

class CSVFileManager:
  """Gestiona la lectura y escritura de archivos CSV mediante DataFrames.

    Mantiene una alta cohesión (apartado 5a) al encargarse únicamente de la
    entrada y salida de archivos (apartado 4d) apoyándose en pandas (6c).
    """
  
  def __init__(self,path: str):
    # Guardamos la ruta del archivo para utilizarla en la lectura y escritura
    self.path = path

  def read(self) -> pd.DataFrame: #lee el csv y devuelve un DataFrame
    return pd.read_csv(self.path)  
  
  def write(self,dataFrame): 
    """Guarda o añade registros al archivo CSV en modo append ('a').

        Comprueba con os.path.isfile (apartado 6c) si el fichero ya existe
        para escribir la cabecera solo la primera vez y no duplicarla.
        """
    file_exists = os.path.isfile(self.path) 
    dataFrame.to_csv(
      self.path,
      mode="a",
      header=not file_exists,
      index=False,
    )