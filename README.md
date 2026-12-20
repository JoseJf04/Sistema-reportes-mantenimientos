# Título

Sistema de Gestión de Incidencias y Mantenimientos.

## Descripción

Sistema-reportes-mantenimientos es un proyecto de práctica personal que ofrece un sistema para realizar reportes de incidencias y gestionar los mantenimientos de equipos informáticos, con notificaciones para los usuarios. El proyecto ha sido desarrollado en Python, usando Flet, un framework de desarrollo multiplataforma inspirado en Flutter, y Pymysql, un motor de conexiones para bases de datos MySQL y MariaDB.

## Características

Este proyecto destaca por las siguientes características:

*   **Manejo de operaciones CRUD sobre base de datos MySQL y MariaDB.**
*   **UI intuitiva y moderna.**
*   **Gestión de usuarios y roles necesarios para utilizar el sistema.**
*   **Gestión de departamentos y equipos informáticos pertenecientes a estos.**
*   **Registro y monitoreo de incidencias ocurridas en los equipos registrados.**
*   **Agendado de mantenimientos a equipos y seguimiento de los mismos.**
*   **Notificaciones para los usuarios encargados.**
*   **Generación de informes en PDF.**

## Importación de Base de Datos

Antes de proceder con la instalación y ejecución del proyecto, es necesario importar el script `DB_sistema.sql`, disponible en `/basedatos/DB_sistema.sql`, dentro del gestor de base de datos correspondiente.

## Instalación del Proyecto

El proyecto está desarrollado en Python 3.12.16. Para su instalación, ejecuta los siguientes comandos:

1. **Clonar el repositorio**
    
    ```
    git clone https://github.com/JoseJf04/Sistema-reportes-mantenimientos
    ```

2. **Instalar uv (Linux)**

    ```
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

3. **Instalar uv (Windows)**

    ```
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

4. **Instalar Python 3.12 (uv)**

    ```
    uv python install 3.12
    ```

5. **Fijar Versión**

    ```
    uv python pin 3.12
    ```

6. **Crear Entorno Virtual**

    ```
    uv venv --python 3.12
    ```

7. **Activar Entorno Virtual (Linux)**

    ```
    source .venv/bin/activate
    ```

8. **Activar Entorno Virtual (Windows)**

    ```
    .venv\Scripts\activate
    ```

9. **Instalar Dependencias**

    ```
    uv pip install -r requirements.txt
    ```

## Ejecución del Proyecto

Ejecuta el siguiente comando para correr la aplicacion:

    ```
    uv run flet run app.py  
    ```