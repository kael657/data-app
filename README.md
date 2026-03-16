# Data-Cleaner ETL : Automatizacion de Limpieza SQL

esta aplicacion esta diseñada para automatizar el proceso de limpieza de bases de datos SQL, usando el patron ETL : **E**xtract, **L**oad, **T**ransform.

## 🚀 Como funciona?

la aplicacion utiliza un sistema basado en clases para dividir los procesos, y funciones que funcionan como filtros.  
esta herramienta recorre de forma automatica la base de datos y trae tabla por tabla para pasarla por los filtros echos.

### caracteristicas principales

- Deteccion automatica :  
  detecta automaticamente las tablas y las recore una por una, optimizando el proceso.
- Transformacion modular :  
  permite agregar o quitar filtros facilmente desde el constructor
- Prevencion de duplicados :  
  incluye una logica que evita limpiar tablas ya limpiadas.  
  (evita un bucle de \_limpia)

## 📦 Como usarla

el uso de esta aplicacion es bastante simple, pero antes de nada hay que tener las tecnologias necesarias.

### Tecnologias usadas

1. Python 3.14
2. Pandas 3.0.1 : la libreria para la limpieza
3. SQLalchemy : para la conexion entre la base de datos y la aplicacion
4. Python-dotenv : para la gestion de informacion sensible

### Como instalarla

1. clonar el repositorio : `git clone https://github.com/kael657/limpieza.git`
2. instalar dependencias : `pip install -r requirements.txt`
3. crear un archivo .env en la misma carpeta que el archivo de la aplicacion
   nota : el archivo debe de llamarse **.env**
4. estructurarlo de esta forma:

```
user = usuario de la base de datos
password = contraseña
host = nombre del host
database = nombre de la base de datos
```

notas utiles :

- evita el uso de caracteres especiales como la ñ
- si la base de datos esta almacenada en tu ordenador, puedes escribir localhost en el host

6. ejecutar : `python aplicacion.py`

## 📖 Guia del codigo

1. ### gestion de la conexion

el bloque try except se encarga de verificar si la conexion con la base de datos se efectuo o no.
una vez exitosa, se debe de comentar para evitar errores.

2. ### Clase limpiador

- la clase encargada de limpiar la base de datos, usa un constructor que guarda una lista con las funciones de la clase
- La funcion ejecutar usa un bucle for para iterar el constructor, con el fin de hacer que una tabla pase por una funcion a la vez.

3.  ## El ETL

- lee la base de datos ` pd.read_sql...`
- aplica la clase limpiador a la tabla `panel_limpio = ...`
- devuelve la tabla a la base de datos junto la extension \_limpia `panel_limpio.to_sql(...)`

## 🛠️ como crear nuevas funciones?

a continuacion explicare el proceso de agregar nuevos filtros a la aplicacion por si los que hice no sirvieron (dudo que pase eso :b)

1. ### identificar el problema

   antes de resolver un problema hay que saber que problema queremos resolver, este proceso lo suelo hacer de forma manual. por ende no habra tuto.

2. ### crear una nueva funcion
   una vez el problema identificado, tocara crear una nueva funcion. sigue los siguientes pasos :

- crear una funcion dentro de la clase **limpiador**
- poner el nombre de la funcion dentro del constructor
- la funcion debe de recibir los parametros self y panel. **obligatorio**
- la funcion debe de terminar con un `return table`, esto se hace para que la tabla sea exportada y pasada a la siguiente funcion con el filtro de la anterior.

3.  ### probar
    testes si la tabla pasa por el filtro. :b
