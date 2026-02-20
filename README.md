# Sistema de Gestión de Inventarios Mejorado
🔹 Descripción General del Sistema

El Sistema de Gestión de Inventarios Mejorado es una aplicación desarrollada en Python que permite administrar productos mediante operaciones de agregar, actualizar, eliminar y visualizar información.

El sistema incorpora almacenamiento persistente en archivos de texto, lo que permite conservar la información incluso después de cerrar el programa. Además, implementa manejo de excepciones para evitar que el programa falle ante errores relacionados con archivos o entradas inválidas del usuario.

🔹 Funcionamiento del Programa

Al iniciar el programa, se ejecuta el método encargado de cargar los datos almacenados en el archivo inventario.txt.

Si el archivo no existe, el sistema lo crea automáticamente.

Si existe, se leen los productos guardados y se reconstruye el inventario en memoria.

Si alguna línea del archivo está dañada o mal formateada, el sistema la ignora y continúa funcionando.

Luego, el programa muestra un menú interactivo en consola con las siguientes opciones:

Mostrar inventario

Agregar producto

Actualizar producto

Eliminar producto

Salir

El usuario selecciona la opción deseada ingresando el número correspondiente.

🔹 Gestión de Productos
✔ Agregar Producto

Cuando el usuario agrega un producto:

Se verifica que no exista previamente.

Se crea el nuevo objeto producto.

Se guarda en memoria.

Se actualiza automáticamente el archivo de inventario.

Se muestra un mensaje de confirmación.

✔ Actualizar Producto

Cuando se actualiza un producto:

Se verifica que exista en el inventario.

Se modifican el precio y la cantidad.

Se actualiza el archivo.

Se notifica al usuario.

✔ Eliminar Producto

Cuando se elimina un producto:

Se verifica que exista.

Se elimina del inventario.

Se reescribe el archivo actualizado.

Se muestra mensaje de éxito.

🔹 Manejo de Excepciones

El sistema implementa control de errores para evitar interrupciones inesperadas:

Si el archivo no existe → se crea automáticamente.

Si no hay permisos de lectura o escritura → se muestra un mensaje de error.

Si el usuario ingresa datos inválidos (por ejemplo letras en vez de números) → el sistema captura el error y solicita nuevamente datos válidos.

Si el archivo contiene datos corruptos → se ignoran esas líneas y el programa continúa ejecutándose.

Esto garantiza mayor estabilidad y confiabilidad del sistema.

🔹 Estructura del Programa

El sistema está organizado en:

Clase Producto → Representa cada producto.

Clase Inventario → Gestiona los productos y el archivo.

Interfaz de usuario en consola → Permite interacción con el usuario.

Manejo de archivos → Permite persistencia de datos.

Manejo de excepciones → Controla posibles errores.

🔹 Conclusión

El Sistema de Gestión de Inventarios Mejorado cumple con todos los requisitos solicitados:

Almacenamiento persistente en archivos.

Recuperación automática de datos.

Manejo adecuado de excepciones.

Interfaz amigable en consola.

Organización clara y estructurada del código.
