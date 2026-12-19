"""Formulario para la gestion de Usuarios"""

import flet as ft
from basedatos.funciones_manejo_db.querys import (REGISTRAR_USAURIO, SELECCIONAR_USUARIO,
                                                  ACTUALIZAR_DATOS_USUARIO, BORRAR_USUARIO)

import estilos.tema as tema

"""Clase para la gestion de usuarios en la aplicacion."""
class GestionUsuarios:
    def __init__(self, page, mostrar_mensaje, conector):
        self.page = page
        self.conn = conector

        # Variable para almacenar el ci del usuario seleccionado en el formulario.
        self.ci_usuario_seleccionado = None

        # Texto descriptivo del formulario de gestion de usuarios.
        self.texto_descripcion = ft.Text("Gestion de usuarios del sistema.", weight=ft.FontWeight.BOLD, style="italic", size=tema.H2, color=tema.TEXT)

        # Campo de texto para ingresar la cedula del usuario.
        self.ci = ft.TextField(
            label="Cedula", width=250, input_filter=ft.NumbersOnlyInputFilter(),
            **tema.estilo_textfield(),
        )

        # Campo de texto para ingresar los nombres del usuario.
        self.nombres = ft.TextField(label="Nombres", width=400, expand=True, **tema.estilo_textfield())

        # Campo de texto para ingresar el nombre de usuario.
        self.nombre_usuario = ft.TextField(label="Nombre de usuario", width=600, expand=True, **tema.estilo_textfield())

        # Campo de texto para ingresar la clave de acceso del usuario.
        self.clave = ft.TextField(label="Clave de acceso", width=400, expand=True, password=True, **tema.estilo_textfield())

        # Menu desplegable para seleccionar el tipo de usuario.
        self.tipo_usuario = ft.Dropdown(
            value="", label="Tipo de Usuario", width=250, **tema.estilo_textfield(),
        )
        self.tipo_usuario.options = [
            ft.dropdown.Option("Administrador"),
            ft.dropdown.Option("Estandar")
        ]

        # Definicion de botones para registrar usuarios.
        self.boton_regisrar = ft.ElevatedButton(
            text="Registar Usuario", width=135, height=40,
            on_click=self.registrar_usuario,
            **tema.estilo_boton_primario(),
        )

        # Definicion de botones para consultar usuarios.
        self.boton_buscar = ft.ElevatedButton(
            text="Buscar Usuario", width=135, height=40,
            on_click=self.consultar_datos_usuario,
            **tema.estilo_boton_primario(),
        )

        # Definicion de botones para actualizar usuarios.
        self.boton_actualizar = ft.ElevatedButton(
            "Actualizar Usuario", width=145, height=40,
            on_click=self.actualizar_datos_usuario,
            **tema.estilo_boton_secundario(),
        )
        self.boton_actualizar.disabled = True

        # Definicion de botones para borrar usuarios.
        self.boton_borrar = ft.ElevatedButton(
            "Borrar Usuario", width=135, height=40,
            on_click=self.borrar_usuario,
            **tema.estilo_boton_secundario(),
        )
        self.boton_borrar.disabled = True

        # Atributo que almacena la funcion para mostrar mensajes en la aplicacion.
        self.mostrar_mensaje = mostrar_mensaje

        # Definicion de la fila que contiene los campos de cedula y nombres.
        self.fila_datos_usuario_uno = ft.Row(controls=[self.ci, self.nombres])

        # Definicion de la fila que contiene el campo de nombre de usuario.
        self.fila_datos_usuario_dos = ft.Row(controls=[self.nombre_usuario])

        # Definicion de la fila que contiene los campos de clave y tipo de usuario.
        self.fila_datos_usuario_tres = ft.Row(controls=[self.clave, self.tipo_usuario])

        # Definicion de la fila que contiene los botones de accion.
        self.fila_botones = ft.Row(controls=[self.boton_regisrar, self.boton_buscar, self.boton_actualizar, self.boton_borrar])
        self.fila_botones.spacing = 15

        # Definicion de la columna que contiene los elementos del formulario.
        self.columna_elementos = ft.Column(
            controls=[
                self.texto_descripcion,
                self.fila_datos_usuario_uno,
                self.fila_datos_usuario_dos,
                self.fila_datos_usuario_tres,
                self.fila_botones
            ],
            spacing=20
        )

        # Definicion del contenedor que contiene la columna de elementos del formulario.
        self.form = ft.Container(
            **tema.estilo_tarjeta(),
            content=self.columna_elementos,
            padding=50
        )

        # Definicion de la fila que contiene el formulario.
        self.content = ft.ResponsiveRow(controls=[self.form], expand=True)

    # Definicion de metodos para bloquear el boton de registro.
    def bloquear_registro(self):
        self.boton_regisrar.disabled = True
        self.boton_regisrar.bgcolor = tema.MUTED
        self.boton_regisrar.color = tema.DISABLED_TEXT

    # Definicion de metodos para desbloquear el boton de registro.
    def desbloquear_registro(self):
        self.boton_regisrar.disabled = False
        self.boton_regisrar.bgcolor = tema.PRIMARY
        self.boton_regisrar.color = tema.SURFACE

    # Definicion de metodos para bloquear los botones de actualizar y borrar.
    def bloquear_actualizacion_borrar(self):
        self.boton_actualizar.disabled = True
        self.boton_actualizar.bgcolor = tema.MUTED
        self.boton_actualizar.color = tema.DISABLED_TEXT

        self.boton_borrar.disabled = True
        self.boton_borrar.bgcolor = tema.MUTED
        self.boton_borrar.color = tema.DISABLED_TEXT

    # Definicion de metodos para desbloquear los botones de actualizar y borrar.
    def desbloquear_actualizacion_borrar(self):
        self.boton_actualizar.disabled = False
        self.boton_actualizar.bgcolor = tema.PRIMARY
        self.boton_actualizar.color = tema.SURFACE

        self.boton_borrar.disabled = False
        self.boton_borrar.bgcolor = tema.DANGER
        self.boton_borrar.color = tema.SURFACE

    # Metodo para vaciar los campos de entrada del formulario.
    def vaciar_inputs(self):
        self.ci.value = ""
        self.nombres.value = ""
        self.nombre_usuario.value = ""
        self.clave.value = ""
        self.tipo_usuario.value = ""
        self.tipo_usuario.hint_text = ""

    # Metodo para verificar si se ha ingresado una cedula de usuario.
    def verificar_ci(self):
        return bool(self.ci.value)

    # Metodo para verificar si se han ingresado todos los datos del usuario.
    def verificar_datos(self):
        return not (self.nombres.value == "" or self.nombre_usuario.value == ""
                    or self.clave.value == "" or self.tipo_usuario.value == "")

    # Metodo para obtener la cedula del usuario desde el campo de texto.
    def obtener_ci(self):
        ci = int(self.ci.value)
        return ci

    # Metodo para obtener los datos del usuario a registrar.
    def obtener_datos_usuario(self):
        nombres = str(self.nombres.value)
        nombre_usurio = str(self.nombre_usuario.value)
        clave = str(self.clave.value)
        tipo_usuario = str(self.tipo_usuario.value)
        return nombres, nombre_usurio, clave, tipo_usuario

    # Metodo para registrar un nuevo usuario en la base de datos.
    def registrar_usuario(self, e):
        if not self.verificar_ci() or not self.verificar_datos():
            self.mostrar_mensaje("Debe ingresar todos los datos solicitados para registrar", tema.DANGER)
        else:
            ci = self.obtener_ci()
            verificacion_usuario = self.conn.ejecutar_sql(SELECCIONAR_USUARIO, (ci,))
            if len(verificacion_usuario) > 0:
                self.mostrar_mensaje("Registro cancelado: esta intentando registrar un usuario ya existente", tema.DANGER)
            else:
                datos_usuario = self.obtener_datos_usuario()
                self.conn.ejecutar_sql(REGISTRAR_USAURIO, (ci, *datos_usuario))
                self.vaciar_inputs()
                self.page.update()
                self.mostrar_mensaje("Usuario registrado de forma exitosa", tema.ACCENT)

    # Metodo para consultar los datos de un usuario en la base de datos.
    def consultar_datos_usuario(self, e):
        if not self.verificar_ci():
            self.mostrar_mensaje("Debe ingresar la cedula del usuario para consultar sus datos", tema.DANGER)
        else:
            ci = self.obtener_ci()
            usuario = self.conn.ejecutar_sql(SELECCIONAR_USUARIO, (ci,))
            if len(usuario) > 0:
                ci, nombres, nombre_u, clave, tipo_u = usuario[0]
                self.ci_usuario_seleccionado = ci
                self.nombres.value = nombres
                self.nombre_usuario.value = nombre_u
                self.clave.value = clave
                self.tipo_usuario.value = tipo_u
                self.tipo_usuario.hint_text = tipo_u
                self.bloquear_registro()
                self.desbloquear_actualizacion_borrar()
                self.page.update()
            else:
                self.vaciar_inputs()
                self.mostrar_mensaje("No existe usuario registrado con el numero de cedula ingresado", tema.DANGER)
                self.page.update()

    # Metodo para actualizar los datos de un usuario registrado en la base de datos.
    def actualizar_datos_usuario(self, e):
        if not self.verificar_ci() or not self.verificar_datos():
            self.mostrar_mensaje("Debe ingresar cada uno de los datos solicitados para actualizar", tema.DANGER)
        else:
            ci_usuario_actualizar = self.ci_usuario_seleccionado
            nueva_ci = self.obtener_ci()
            datos_usuario = self.obtener_datos_usuario()
            self.conn.ejecutar_sql(ACTUALIZAR_DATOS_USUARIO, (nueva_ci, *datos_usuario, ci_usuario_actualizar))
            self.vaciar_inputs()
            self.ci_usuario_seleccionado = None
            self.bloquear_actualizacion_borrar()
            self.desbloquear_registro()
            self.mostrar_mensaje("Datos actualizados de forma exitosa", tema.ACCENT)

    # Metodo para borrar un usuario registrado en la base de datos.
    def borrar_usuario(self, e):
        if not self.verificar_ci():
            self.mostrar_mensaje("Debe ingresar la cedula del usuario a eliminar", tema.DANGER)
        else:
            ci = self.obtener_ci()
            verificacion_usuario = self.conn.ejecutar_sql(SELECCIONAR_USUARIO, (ci,))
            if len(verificacion_usuario) > 0:
                self.conn.ejecutar_sql(BORRAR_USUARIO, (ci,))
                self.vaciar_inputs()
                self.ci_usuario_seleccionado = None
                self.bloquear_actualizacion_borrar()
                self.desbloquear_registro()
                self.mostrar_mensaje("Usuario eliminado de forma exitosa", tema.ACCENT)
            else:
                self.mostrar_mensaje("No se encontro usuario con el numero de cedula ingresado", tema.DANGER)

    # Metodo para limpiar los datos del formulario al cerrar sesion.
    def limpiar_datos_cerrar_sesion(self):
        self.vaciar_inputs()
