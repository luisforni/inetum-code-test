## 1. Datos sensibles en Git

Si se expone un dato sensible (como la contraseña de una base de datos) en un repositorio, el secreto debe considerarse comprometido de inmediato. El plan de acción o protocolo a seguir sería el siguiente:

1. ***Rotar la credencial:*** Cambiar la contraseña de la base de datos inmediatamente. Este es el paso más crítico, ya que existen bots que escanean repositorios en tiempo real; borrar el dato de GitHub no garantiza que no haya sido copiado.

2. ***Purgar el historial de Git:*** Utilizar herramientas especializadas como `git filter-repo` (o BFG Repo-Cleaner) para eliminar el archivo o el texto específico de todo el historial de commits, ya que un simple `git rm` mantendría el secreto accesible en commits anteriores.

3. ***Prevenir futuras fugas:*** Añadir el archivo de configuración o de variables de entorno (ej. `.env`) al fichero `.gitignore` para asegurar que el sistema omita estos datos en el futuro.

4. ***Sobreescribir el repositorio remoto:*** Ejecutar un `git push --force` para aplicar el nuevo historial purgado en el servidor de GitHub, reemplazando la línea temporal donde existía el secreto.

5. ***Auditar los accesos:*** Revisar los logs de la base de datos para identificar si se ha producido algún acceso no autorizado o extracción de datos durante la ventana de tiempo en la que la credencial estuvo expuesta.