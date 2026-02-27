# 1. Datos sensibles en Github 

> Mientras trabajas en un proyecto, te has dado cuenta de que alguien ha subido por
> error datos sensibles al repositorio de Github que no deberían estar allí (por
> ejemplo, un password de acceso a base de datos).
> ¿Cuál crees que sería la mejor solución?

Si se expone un dato sensible (como la contraseña de una base de datos) en un repositorio, el secreto debe considerarse comprometido de inmediato. El plan de acción o protocolo a seguir sería el siguiente:

1. ***Rotar la credencial:*** Cambiar la contraseña de la base de datos inmediatamente. Este es el paso más crítico, ya que existen bots que escanean repositorios en tiempo real; borrar el dato de GitHub no garantiza que no haya sido copiado.

2. ***Purgar el historial de Git:*** Utilizar herramientas especializadas como `git filter-repo` (o BFG Repo-Cleaner) para eliminar el archivo o el texto específico de todo el historial de commits, ya que un simple `git rm` mantendría el secreto accesible en commits anteriores.

3. ***Prevenir futuras fugas:*** Añadir el archivo de configuración o de variables de entorno (ej. `.env`) al fichero `.gitignore` para asegurar que el sistema omita estos datos en el futuro.

4. ***Sobreescribir el repositorio remoto:*** Ejecutar un `git push --force` para aplicar el nuevo historial purgado en el servidor de GitHub, reemplazando la línea temporal donde existía el secreto.

5. ***Auditar los accesos:*** Revisar los logs de la base de datos para identificar si se ha producido algún acceso no autorizado o extracción de datos durante la ventana de tiempo en la que la credencial estuvo expuesta.

---

# 2. FizzBuzz

> Escribir los números del 1 al 100 por pantalla, pero:
> - Si es múltiplo de 3: escribir "Fizz"
> - Si es múltiplo de 5: escribir "Buzz"
> - Si es múltiplo de 3 y de 5: escribir "FizzBuzz"
> - Si no: escribir el número que toca

Ejemplo:

```bash
>>> 1, 2, Fizz, 4, Buzz, Fizz, 7, 8, Fizz, Buzz, 11, Fizz, 13, 14, Fizz Buzz, 16, 17, Fizz,
19, Buzz, Fizz, 22, 23, Fizz, Buzz, 26, Fizz, 28, 29, Fizz Buzz, 31, 32, Fizz, 34, Buzz,
Fizz, ...
```

Ejecutar:

```bash
python 2_fizz_buzz.py
```

Debe retornar:
```bash
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
...
```

---

# 3. Traductor de cuentas de email

> Las cuentas de correo de gmail tienen algunas particularidades:
> * Los puntos en las cuentas de correo se ignoran. Así, the.a.team@gmail.com es
> equivalente a theateam@gmail.com
> * Si aparece un + en la cuenta, todo lo que está entre el + y la @, se ignora. Así,
> the.a.team+loquesea@gmail.com es equivalente a theateam@gmail.com
> Estas particularidades son específicas de gmail y no aplican (o no tienen por qué
> aplicar) a otros dominios.
>
> Debes hacer una función "cleanemail" que devuelva la dirección de gmail limpia
> pero mantenga el resto intacta. Todas las cuentas de email se deben devolver en
> minúsculas.

Ejemplo:

```bash
>>> cleanemail('the.A.team@hotmail.com')
'the.a.team@hotmail.com'
>>> cleanemail('the.A.team@gmail.com')
'theateam@gmail.com'
>>> cleanemail('the.A.team+anibal.smith@gmail.com')
'theateam@gmail.com'
>>> cleanemail('theateam@yahoo.es')
'theateam@yahoo.es'
```

Ejecutar:

```bash
python 3_clean_email.py
```

Debe retornar:

```bash
the.a.team@hotmail.com
theateam@gmail.com
theateam@gmail.com
theateam@yahoo.es
```

---

# 4. Bingo

> Debes crear un generador de Bingo al que le puedas especificar el número de
> bolas que quieres que contenga.
> Una vez lo creas, cada vez que saques una bola, te debe decir que bola ha salido,
> qué bolas han salido desde el principio del juego, y cuántas bolas quedan en el
> bombo.

Ejemplo:

```bash
>>> bg = bingo(75) # bingo de 75 bolas
>>> next(bg)
>>> (60, [60], 74)
>>> next(bg)
>>> (30, [60, 30], 73)
>>> next(bg)
>>> (65, [60, 30, 65], 72)
>>> next(bg)
>>> (29, [60, 30, 65, 29], 71)
```

Ejecutar:

```bash
python 4_bingo.py
```

Debe retornar, por ejemplo:

```bash
(61, [61], 74)
(50, [61, 50], 73)
(52, [61, 50, 52], 72)
(21, [61, 50, 52, 21], 71)
```

---

# 5. FastAPI

> Debes crear un proyecto desde 0 en Fastapi, que tenga un endpoint "/candidato",
> que debe ser un método POST que reciba el DNI, Nombre y Apellido, que escriba
> esos datos en un sqlite.

El ejercicio 5 se ha desarrollado utilizando una Arquitectura Limpia (Clean Architecture)

## 1. Preparación del entorno

```bash
cd 5_candidato
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 2. Ejecutar los Tests Automáticos

```bash
pytest -v   # python -m pytest -v
```

## 3. Levantar el Servidor

```bash
uvicorn app.main:app --reload
```

## 4. Probar la API (Swagger UI)

Abrir `http://127.0.0.1:8000/docs` y probar el endpoint POST /candidato. Ejemplo de Request Body:

```bash
{
  "dni": "12345678A",
  "nombre": "Luis",
  "apellido": "Forni"
}
```

---
