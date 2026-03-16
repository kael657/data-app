import pandas as pd
from sqlalchemy import create_engine, inspect
import os
from dotenv import load_dotenv
#importamos las librerias

load_dotenv()

user = os.getenv('usuario')
password = os.getenv('password')
host = os.getenv('host')
DB = os.getenv('DB')


engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{DB}')
#conectamos la base de datos con el script

"""try:
    with engine.connect() as connection:
        print("¡Conexión establecida con éxito!")
except Exception as e:
        print(f"Error al conectar: {e}")"""
    #esto verifica la conexin con la base de adtos, usarlo solo en produccion. para usarlo solo hay que quitar las commilas triples y poner el codigo en comillas"""

class Limpiador:
    def __init__(self):
        self.tareas = [self.quitar_duplicados, self.unificar_fechas, self.poner_minusculas]
    #la clase es para facilitar la modularidad

    def ejecutar(self, tabla):
        for tarea in self.tareas:
            tabla = tarea(tabla)
        return tabla
    #creamos una funcion que ejecuta toda la clase

    def quitar_duplicados(self, tabla):
        return tabla.drop_duplicates()
    #quitamos las filas duplicadas

    def unificar_fechas(self, tabla):
        if 'fecha' in tabla.columns:
        #especificamos que se requiere una columna fecha
            tabla['fecha'] = pd.to_datetime(tabla['fecha'], errors='coerce', format='mixed')
        return tabla
        #transformamos la columna al formato fecha y normalizamos.

    def poner_minusculas(self, tabla):
        cols_texto = tabla.select_dtypes(include=['object', 'string']).columns
        #identificamos las columnas de tipo texto

        for col in cols_texto:
            tabla[col] = tabla[col].astype('string')
        #transformamos la columna al tipo string
            tabla[col] = tabla[col].str.lower()
        #ponemos en minuscula el texto
        return tabla

limpiador = Limpiador()
inspector = inspect(engine)
#asignamos las funciones a variables para poder usarlas. inspector uas el parametro engine porque engine es el conector hacia la base de datos

for nombre_tabla in inspector.get_table_names():
    if nombre_tabla.endswith('_limpia') : 
        continue
        #hacemos que salte las tablas ya limpiadas

    panel = pd.read_sql(f"SELECT * FROM {nombre_tabla}", engine, index_col='id')
    #leemos la base de datos para traer las tablas 

    panel_limpio = limpiador.ejecutar(panel)
    #ejectamos la clase limpiador

    panel_limpio.to_sql(f"{nombre_tabla}_limpia", engine, if_exists='replace', index=True)
    #llevamos las tablas nuevas a la base de datos