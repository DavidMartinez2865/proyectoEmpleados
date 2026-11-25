# Gestion de Empleados

El programa ayuda al usuario a gestionar los empleados de cualquier tipo de empresa y modificar sus datos o eliminarlos si es necesario.

## Instalación

No hay instalación de momento. Se debe de ejecutar a traves de VS Code o a traves de una consola.

## Uso

Abriendo el proyecto con  VS Code, se debe de ejecutar (empresa.py).

Al ejecutar el programa aparecerá el siguiente menú:

```bash
========== MENÚ PRINCIPAL ==========

1. Insertar empleado
2. Buscar empleado
3. Modificar empleado
4. Eliminar empleado
5. Mostrar todos los empleados
6. Salir

====================================
```
El usuario deberá introducir el número correspondiente a la operación que desea realizar.

### Insertar empleado

Para insertar un empleado, sera necesario especificar un ID y un nombre. El ID no puede ser repetido, así que es recomendable revisar la lista de empleados.
 
Ejemplo de muestra en pantalla:
```bash
Escriba un nombre: Carlos
Escriba su ID: 101

ID: 101 | Nombre: Carlos
```
### Buscar empleado

Espicificando la ID, se puede buscar el empleado que necesites:

```bash
Escriba el Id del empleado que busca: 101

Id: 101 Nombre: Carlos
```

Si el ID no existe, lo indicara por pantalla

```bash
No existe ningún empleado con ese ID
```

### Modificar empleado

Para modificar un empleado, primero será necesario introducir su ID. Si existe, el programa mostrará su nombre actual y preguntará si deseas cambiarlo.
Ejemplo:
```bash
Escriba el Id del empleado que desea modificar: 101

El nombre del empleado es Carlos, ¿desea cambiarlo?
Si: 1  No: 2
```
Si seleccionamos la opción 1, podremos introducir el nuevo nombre:
```bash
Vamos a modificar el nombre

Escriba un nombre: Antonio

Nombre modificado a Antonio correctamente!!!
```
Si seleccionamos la opción 2, el nombre permanecerá sin cambios:
```bash
No se modificará el nombre
```
### Eliminar empleado

Para eliminar un empleado, será necesario introducir su ID. Si existe, el programa mostrará su nombre y preguntará si deseas eliminarlo.
Ejemplo:
```bash
Escriba el Id del empleado que desea eliminar: 101

El nombre del empleado es Carlos, ¿desea eliminarlo?
Si: 1  No: 2
```
Si seleccionamos la opción 1, el empleado será eliminado del diccionario:
```bash
Vamos a eliminar el nombre

Empleado Carlos eliminado correctamente!!!
```
Si seleccionamos la opción 2, el empleado permanecerá registrado:
```bash
No se eliminara el empleado
```
### Mostrar todos los empleados

Esta opción permite visualizar todos los empleados que se encuentran registrados en el diccionario, mostrando su ID y nombre.

Ejemplo:
```bash
ID: 101 | Nombre: Carlos
ID: 102 | Nombre: Antonio
ID: 103 | Nombre: María
```
Si no hay ningún empleado registrado, aparecerá el siguiente mensaje:
```bash
No hay empleados registrados
```
### Salir
Esta opción permite finalizar la ejecución del programa.
```bash
Saliendo del programa...
```

## Licencia

Python.
