"""Proyecto Reportes y Notificaciones de Incidencias"""

import flet as ft
from basedatos.conector_db import Conector
from usuario import Usuario
from basedatos.funciones_manejo_db.querys import (SELECCIONAR_USUARIO, SELEC_CREDENCIALES_USUARIO)
from formularios.gestion_dep import GestionDepartamentos
from formularios.gestion_usuarios import GestionUsuarios
from formularios.gestion_equipos import GestionEquipos
from formularios.gestion_incidencias import GestionIncidencias
from formularios.gestion_mantenimientos import GestionMantenimientos
from notificaciones.visualizaciones import VisualizacionesNotif
import estilos.tema as tema

"""Definicion de la funcion principal que configura la pagina y los elementos de la aplicacion."""
def main(page: ft.Page):

    # Configuracion de la pagina principal.
    page.title = "Sistema de Reportes y Notificaciones"
    page.bgcolor = tema.BACKGROUND
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.spacing = 0
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    rail_estado = {"colapsado": False}

    # Definicion de la funcion para mostrar mensajes en la barra de notificaciones.
    def mostrar_mensajes(mensaje, color):
        barra_mensajes.content = ft.Text(value=mensaje, color=tema.BACKGROUND, size=16)
        barra_mensajes.bgcolor = color
        barra_mensajes.action_color = tema.PRIMARY
        barra_mensajes.open = True
        page.update()

    # Inicializacion de los objetos de conexion a la base de datos y del usuario del sistema.
    conector = Conector()
    usuario_sistema = Usuario()

    # Inicializacion de los objetos de gestion y visualizacion de la aplicacion.
    vizualizacion_notificaciones = VisualizacionesNotif(page, mostrar_mensajes, conector) # Notificaciones
    gestion_dep = GestionDepartamentos(page, mostrar_mensajes, conector) # Departamentos
    gestion_usuarios = GestionUsuarios(page, mostrar_mensajes, conector) # Usuarios
    gestion_equipos = GestionEquipos(page, mostrar_mensajes, conector) # Equipos
    gestion_incidencias = GestionIncidencias(page, usuario_sistema, mostrar_mensajes, conector) # Incidencias
    gestion_mantenimientos = GestionMantenimientos(page, usuario_sistema, mostrar_mensajes, conector) # Mantenimientos

    # Definicion de la funcion para ordenar la disposicion de los elementos en la interfaz del sistema.
    def ordenar_dispocision_sistema(lista_elementos=[]):
        columna_elementos.controls = lista_elementos

    # Definicion de la funcion para configurar el contenido de la fila superior de formularios.
    def configurar_filasuperior(contenido):
        fila_superior_formularios.controls = [contenido]

    # Definicion de la funcion para limpiar los elementos de la columna principal.
    def limpiar_columna_elementos():
        columna_elementos.controls.clear()

    # Definicion de la funcion para limpiar los elementos de la fila superior de formularios.
    def limpiar_fila_superior_formularios():
        fila_superior_formularios.controls.clear()

    # Definicion de la funcion para mostrar las notificaciones de mantenimiento.
    def mostrar_notificaciones():
        limpiar_fila_superior_formularios()
        configurar_filasuperior(vizualizacion_notificaciones.content)
        mantenimientos_fecha_actual = vizualizacion_notificaciones.filtrar_mantenimientos()
        vizualizacion_notificaciones.mostrar_notificaciones_mantenimientos(mantenimientos_fecha_actual)
        page.update()

    # Definicion de la funcion para mostrar la gestion de departamentos.
    def mostrar_gestion_departamentos():
        limpiar_fila_superior_formularios()
        configurar_filasuperior(gestion_dep.content)
        gestion_dep.mostrar_dep_registrados()
        page.update()

    # Definicion de la funcion para mostrar la gestion de usuarios.
    def mostrar_gestion_usuarios():
        limpiar_fila_superior_formularios()
        configurar_filasuperior(gestion_usuarios.content)
        page.update()

    # Definicion de la funcion para mostrar la gestion de equipos.
    def mostrar_gestion_equipos():
        limpiar_fila_superior_formularios()
        configurar_filasuperior(gestion_equipos.content)
        gestion_equipos.vaciar_inputs_filtrado()
        gestion_equipos.obtener_departamentos_db()
        equipos_registrados = gestion_equipos.obtener_equipos_registrados()
        gestion_equipos.mostrar_equipos_registrados(equipos_registrados)
        page.update()

    # Definicion de la funcion para mostrar la gestion de incidencias.
    def mostrar_gestion_incidencias():
        limpiar_fila_superior_formularios()
        configurar_filasuperior(gestion_incidencias.content)
        gestion_incidencias.vaciar_inputs_filtrado()
        gestion_incidencias.obtener_departamentos_db()
        incidencias_registradas = gestion_incidencias.obtener_incidencias()
        gestion_incidencias.mostrar_incidencias_registradas(incidencias_registradas)
        page.update()

    # Definicion de la funcion para mostrar la gestion de mantenimientos.
    def mostrar_gestion_mantenimientos():
        limpiar_fila_superior_formularios()
        configurar_filasuperior(gestion_mantenimientos.content)
        gestion_mantenimientos.vaciar_datos_filtrado()
        gestion_mantenimientos.obtener_departamentos_db()
        mantenimientos_registrados = gestion_mantenimientos.obtener_mantenimientos()
        gestion_mantenimientos.mostrar_mantenimientos(mantenimientos_registrados)
        page.update()

    # Definicion de la funcion para navegar entre las opciones del menu lateral para el usuario administrador.
    def navegar_opciones_administrador(e):
        indice_seleccionado = e.control.selected_index
        if indice_seleccionado == 0:
            mostrar_notificaciones()
        elif indice_seleccionado == 1:
            mostrar_gestion_departamentos()
        elif indice_seleccionado == 2:
            mostrar_gestion_usuarios()
        elif indice_seleccionado == 3:
            mostrar_gestion_equipos()
        elif indice_seleccionado == 4:
            mostrar_gestion_incidencias()
        elif indice_seleccionado == 5:
            mostrar_gestion_mantenimientos()
        elif indice_seleccionado == 6:
            cerrar_sesion()

    # Definicion de la funcion para navegar entre las opciones del menu lateral para el usuario estandar.
    def navegar_opciones_estandar(e):
        indice_seleccionado = e.control.selected_index
        if indice_seleccionado == 0:
            mostrar_notificaciones()
        elif indice_seleccionado == 1:
            mostrar_gestion_equipos()
        elif indice_seleccionado == 2:
            mostrar_gestion_incidencias()
        elif indice_seleccionado == 3:
            mostrar_gestion_mantenimientos()
        elif indice_seleccionado == 4:
            cerrar_sesion()

    # Definicion de la funcion para verificar si se ha ingresado la cedula de identidad.
    def verificar_ci_ingresada():
        return bool(text_ci_acceso.value)

    # Definicion de la funcion para verificar si se ha ingresado la clave de acceso.
    def verificar_clave_ingresada():
        return bool(text_clave_acceso.value)

    # Definicion de la funcion para obtener la cedula de identidad ingresada.
    def obtener_ci():
        return int(text_ci_acceso.value)

    # Definicion de la funcion para obtener la clave de acceso ingresada.
    def obtener_clave():
        return str(text_clave_acceso.value)

    # Definicion de la funcion para vaciar el campo de cedula de identidad.
    def vaciar_campo_ci():
        text_ci_acceso.value = ""

    # Definicion de la funcion para vaciar el campo de clave de acceso.
    def vaciar_campo_clave():
        text_clave_acceso.value = ""

    # Definicion de la funcion para limpiar la interfaz de usuario.
    def limpiar_interfaz_usuario():
        limpiar_fila_superior_formularios()
        limpiar_columna_elementos()

    # Definicion de la funcion para establecer el fondo blanco en la interfaz de usuario.
    def establecer_fondo_blanco():
        page.bgcolor = tema.BACKGROUND

    # Definicion de la funcion para establecer la imagen de fondo en la interfaz de usuario.
    def establecer_imagen_fondo():
        page.bgcolor = tema.BACKGROUND

    # Definicion de la funcion para iniciar sesion en el sistema.
    def iniciar_sesion(e):
        if not verificar_ci_ingresada() or not verificar_clave_ingresada():
            mostrar_mensajes("Debe ingresar cada una de las credenciales solicitadas", tema.DANGER)
            return
        ci_ingresada = obtener_ci()
        clave_ingresada = obtener_clave()
        usuario = conector.ejecutar_sql(SELECCIONAR_USUARIO, (ci_ingresada,))
        if len(usuario) > 0:
            credenciales_usuario = conector.ejecutar_sql(SELEC_CREDENCIALES_USUARIO, (ci_ingresada,))
            ci, nombre_usuario, clave, tipo_usuario = credenciales_usuario[0]
            if clave_ingresada == clave:
                if tipo_usuario == "Administrador":
                    dar_acceso_adminsitrador()
                elif tipo_usuario == "Estandar":
                    dar_acceso_estandar()
                usuario_sistema.establecer_credenciales(ci, nombre_usuario, tipo_usuario)
                vaciar_campo_ci()
                vaciar_campo_clave()
                configurar_appbar_usuario(nombre_usuario, tipo_usuario)
                mostrar_mensajes("Bienvenido al Sistema", tema.ACCENT)
            else:
                mostrar_mensajes("Clave Incorrecta", tema.DANGER)
        else:
            mostrar_mensajes("Usuario No Registrado", tema.DANGER)

    # Definicion de la funcion para cerrar sesion en el sistema.
    def cerrar_sesion():
        limpiar_interfaz_usuario()
        rail.selected_index = None
        rail.on_change = None
        rail.destinations = []
        page.appbar = None
        texto_usuario_appbar.value = ""
        rail_estado["colapsado"] = False
        rail.extended = True
        btn_menu.icon = "ARROW_BACK"
        btn_menu.tooltip = "Ocultar menu"
        configurar_filasuperior(container_login)
        ordenar_dispocision_sistema([fila_superior_formularios])
        if usuario_sistema.tipo_usuario == "Adminsitrador":
            gestion_usuarios.limpiar_datos_cerrar_sesion()
            gestion_dep.limpiar_datos_cerrar_sesion()
        gestion_equipos.limpiar_datos_cerrar_sesion()
        gestion_incidencias.limpiar_datos_cerrar_sesion()
        gestion_mantenimientos.limpiar_datos_cerrar_session()
        establecer_imagen_fondo()
        usuario_sistema.limpiar_credenciales()
        page.update()

    # Definicion de la funcion para alternar el estado del menu lateral.
    def alternar_rail(e):
        rail_estado["colapsado"] = not rail_estado["colapsado"]
        if rail_estado["colapsado"]:
            rail.extended = False
            btn_menu.icon = "MENU"
            btn_menu.tooltip = "Mostrar menu"
        else:
            rail.extended = True
            btn_menu.icon = "ARROW_BACK"
            btn_menu.tooltip = "Ocultar menu"
        page.update()

    # Definicion del texto que muestra el nombre y tipo de usuario en la barra superior de la aplicacion.
    texto_usuario_appbar = ft.Text(value="", color=tema.TEXT, size=tema.BODY, weight=tema.FONT_WEIGHT_BOLD)

    # Definicion del boton que alterna el estado del menu lateral.
    btn_menu = ft.IconButton(
        icon="MENU",
        icon_color=tema.MUTED,
        tooltip="Menu",
        on_click=alternar_rail,
    )

    # Definicion de la barra superior de la aplicacion.
    appbar = ft.AppBar(
        leading=btn_menu,
        leading_width=40,
        title=ft.Text(
            value="Sistema de Reportes y Notificaciones",
            size=tema.H1,
            weight=tema.FONT_WEIGHT_BOLD,
            color=tema.TEXT,
        ),
        center_title=False,
        bgcolor=tema.SURFACE,
        actions=[
            texto_usuario_appbar,
            ft.Container(width=12),
            ft.IconButton(icon="ACCOUNT_CIRCLE", icon_color=tema.MUTED, tooltip="Perfil"),
        ],
    )

    # Definicion de la funcion para configurar el nombre y tipo de usuario en la barra superior de la aplicacion.
    def configurar_appbar_usuario(nombre, tipo):
        texto_usuario_appbar.value = f"{nombre} - {tipo}"
        page.appbar = appbar
        page.update()

    # Definicion de los destinos del menu lateral para cada opcion disponible en la aplicacion.
    destino_vizualizacion_notificaciones = ft.NavigationRailDestination(
        icon="CIRCLE_NOTIFICATIONS_ROUNDED",
        selected_icon="CIRCLE_NOTIFICATIONS_ROUNDED",
        label="Notificaciones",
    )
    destino_gestion_departamentos = ft.NavigationRailDestination(
        icon="HOME_WORK_ROUNDED",
        selected_icon="HOME_WORK_ROUNDED",
        label="Departamentos",
    )
    destino_gestion_usuarios = ft.NavigationRailDestination(
        icon="PERSON",
        selected_icon="PERSON",
        label="Usuarios",
    )
    destino_gestion_equipos = ft.NavigationRailDestination(
        icon="COMPUTER",
        selected_icon="COMPUTER",
        label="Equipos",
    )
    destino_gestion_incidencias = ft.NavigationRailDestination(
        icon="WARNING_ROUNDED",
        selected_icon="WARNING_ROUNDED",
        label="Incidencias",
    )
    destino_gestion_mantenimientos = ft.NavigationRailDestination(
        icon="BUILD_ROUNDED",
        selected_icon="BUILD_ROUNDED",
        label="Mantenimientos",
    )
    destino_cerrar_sesion = ft.NavigationRailDestination(
        icon="EXIT_TO_APP",
        selected_icon="EXIT_TO_APP",
        label="Salir",
    )

    # Definicion de la funcion para establecer las opciones del menu lateral para el usuario administrador.
    def establecer_opciones_administrador():
        rail.destinations = [
            destino_vizualizacion_notificaciones,
            destino_gestion_departamentos,
            destino_gestion_usuarios,
            destino_gestion_equipos,
            destino_gestion_incidencias,
            destino_gestion_mantenimientos,
            destino_cerrar_sesion,
        ]
        rail.on_change = navegar_opciones_administrador

    # Definicion de la funcion para establecer las opciones del menu lateral para el usuario estandar.
    def establecer_opciones_estandar():
        rail.destinations = [
            destino_vizualizacion_notificaciones,
            destino_gestion_equipos,
            destino_gestion_incidencias,
            destino_gestion_mantenimientos,
            destino_cerrar_sesion,
        ]
        rail.on_change = navegar_opciones_estandar

    # Definicion de la funcion para dar acceso al usuario administrador.
    def dar_acceso_adminsitrador():
        limpiar_interfaz_usuario()
        establecer_opciones_administrador()
        configurar_filasuperior(vizualizacion_notificaciones.content)
        ordenar_dispocision_sistema([fila_superior_formularios])
        establecer_fondo_blanco()
        page.update()

    # Definicion de la funcion para dar acceso al usuario estandar.
    def dar_acceso_estandar():
        limpiar_interfaz_usuario()
        establecer_opciones_estandar()
        configurar_filasuperior(vizualizacion_notificaciones.content)
        ordenar_dispocision_sistema([fila_superior_formularios])
        establecer_fondo_blanco()
        page.update()

    # Definicion del texto de descripcion del sistema en la interfaz de login.
    text_descripcion_login = ft.Text(
        value="Iniciar Sesion En El Sistema",
        color=tema.TEXT,
        size=tema.H1,
        font_family="Sans-Serif",
        weight=tema.FONT_WEIGHT_BOLD,
    )

    # Definicion de la imagen de login.
    img_login = ft.Image(src="logo.png", width=220, border_radius=10)

    # Definicion del campo de texto para ingresar la cedula de identidad.
    text_ci_acceso = ft.TextField(
        label="Cedula:",
        width=320,
        input_filter=ft.NumbersOnlyInputFilter(),
        **tema.estilo_textfield(),
    )

    # Definicion del campo de texto para ingresar la clave de acceso.
    text_clave_acceso = ft.TextField(
        label="Contraseña:",
        width=320,
        password=True,
        **tema.estilo_textfield(),
    )

    # Definicion del boton para iniciar sesion en el sistema.
    boton_inicio_sesion = ft.ElevatedButton(
        on_click=iniciar_sesion,
        text="INICIAR SESION",
        width=200,
        height=45,
        **tema.estilo_boton_primario(),
    )

    # Definicion de la columna que contiene los elementos del formulario de login.
    columna_datos_login = ft.Column(
        controls=[text_descripcion_login, img_login, text_ci_acceso, text_clave_acceso, boton_inicio_sesion]
    )
    columna_datos_login.horizontal_alignment = "Center"
    columna_datos_login.alignment = "Center"
    columna_datos_login.spacing = 20

    # Definicion del contenedor que contiene la columna de elementos del formulario de login.
    container_login = ft.Container(
        **tema.estilo_tarjeta(),
        width=520,
        padding=tema.SPACING_LARGE,
        alignment=ft.alignment.center,
        content=columna_datos_login,
        shadow=ft.BoxShadow(spread_radius=0, blur_radius=14, color="#B9C2CF"),
    )

    # Definicion de la fila superior que contiene el contenedor del formulario de login.
    fila_superior_formularios = ft.Row(controls=[container_login], alignment="Center")

    # Definicion de la barra de mensajes.
    barra_mensajes = ft.SnackBar(content=ft.Text(value=""), action="Aceptar")
    page.overlay.append(barra_mensajes)
    page.snack_bar = barra_mensajes

    # Definicion del menu lateral de navegacion.
    rail = ft.NavigationRail(
        selected_index=None,
        on_change=None,
        destinations=[],
        bgcolor=tema.SURFACE,
        indicator_color=tema.PRIMARY,
        extended=True,
        min_width=72,
        min_extended_width=200,
    )

    # Definicion de la funcion para ajustar la visibilidad del menu lateral al cambiar el tamaño de la ventana.
    def on_resized(e):
        try:
            ancho = page.width
        except Exception:
            ancho = None
        if ancho is None:
            ancho = getattr(e, "width", None)
        rail.visible = ancho is None or ancho >= 640
        page.update()

    page.on_resized = on_resized

    # Definicion de la columna que contiene los elementos principales de la aplicacion.
    columna_elementos = ft.Column(controls=[fila_superior_formularios], expand=True)
    columna_elementos.alignment = ft.MainAxisAlignment.CENTER
    columna_elementos.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Definicion del contenedor principal que contiene la fila de menu lateral y la columna de elementos principales.
    contenido_principal = ft.Container(
        content=ft.Row(
            controls=[rail, columna_elementos],
            expand=True,
        ),
        padding=20,
        expand=True,
    )

    # Agregar el contenido principal a la pagina.
    page.add(contenido_principal)

# Ejecutar la aplicacion.
ft.app(target=main)
