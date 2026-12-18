"""Formulario para la gestion de Departamentos"""

import flet as ft
from basedatos.funciones_manejo_db.querys import (
    REGISTER_DEP, OBTENER_DEP, ACTUALIZAR_DEP, BUSCAR_DEP
)

import estilos.tema as tema

"""Clase para la gestion de departamentos en la aplicacion."""
class GestionDepartamentos:
    def __init__(self, page, mostrar_mensajes, conector):
        self.page = page
        self.conn = conector

        # Establecer el titulo de la pagina y el color de fondo.
        self.texto_descripcion = ft.Text(
            "Departamentos de la empresa.",
            weight=ft.FontWeight.BOLD,
            style="italic",
            size=tema.H2,
            color=tema.TEXT,
        )

        # Variable para almacenar el id del departamento seleccionado en la tabla.
        self.id_dep_seleccionado = None

        # Campo de texto para ingresar el nombre del departamento.
        self.nombre = ft.TextField(
            label="Nombre del departamento",
            max_length=100,
            width=600,
            expand=True,
            **tema.estilo_textfield(),
        )

        # Definicion de botones para registrar departamentos.
        self.boton_registrar = ft.ElevatedButton(
            text="Registrar",
            width=120,
            height=40,
            on_click=self.registrar_dep,
            **tema.estilo_boton_primario(),
        )

        # Definicion de botones para actualizar departamentos.
        self.boton_actualizar = ft.ElevatedButton(
            text="Actualizar",
            width=120,
            height=40,
            on_click=self.actualizar_datos_dep,
            **tema.estilo_boton_secundario(),
        )
        self.boton_actualizar.disabled = True

        # Definicion de la tabla para mostrar los departamentos registrados.
        self.tabla_departamentos = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("ID"), numeric=True),
                ft.DataColumn(ft.Text("Nombre del Departamento"))
            ],
            bgcolor=tema.SURFACE,
            border_radius=tema.BORDER_RADIUS_SMALL,
            expand=True,
        )

        # Atributo que almacena la funcion para mostrar mensajes en la aplicacion.
        self.mostrar_mensajes = mostrar_mensajes

        # Definicion de la fila que contiene los botones de accion.
        self.fila_acciones = ft.Row(
            controls=[
                self.nombre, self.boton_registrar, self.boton_actualizar
            ],
            alignment="Center"
        )

        # Definicion de la fila que contiene la tabla de departamentos.
        self.fila_tabla_departamentos = ft.Row(
            controls=[self.tabla_departamentos],
            alignment="Center"
        )

        # Definicion de la columna que contiene los elementos del formulario.
        self.columna_elementos = ft.Column(
            controls=[
                self.texto_descripcion,
                self.fila_acciones,
                self.fila_tabla_departamentos
            ],
            spacing=25
        )

        # Definicion de la vista de lista que contiene la columna de elementos del formulario.
        self.vista_lista = ft.ListView(controls=[self.columna_elementos])

        # Definicion del contenedor que contiene la vista de lista con estilo de tarjeta.
        self.form = ft.Container(
            **tema.estilo_tarjeta(),
            content=self.vista_lista,
            padding=25
        )

        # Definicion de la fila que contiene el formulario.
        self.content = ft.ResponsiveRow(
            controls=[self.form],
            expand=True
        )

    # Definicion de metodos para bloquear botones de registro.
    def bloquear_registro(self):
        self.boton_registrar.disabled = True
        self.boton_registrar.bgcolor = tema.DISABLED
        self.boton_registrar.color = tema.DISABLED_TEXT

    # Definicion de metodos para desbloquear botones de registro.
    def desbloquear_registro(self):
        self.boton_registrar.disabled = False
        self.boton_registrar.bgcolor = tema.PRIMARY
        self.boton_registrar.color = tema.SURFACE

    # Definicion de metodos para bloquear botones de actualizacion.
    def bloquear_actualizacion(self):
        self.boton_actualizar.disabled = True
        self.boton_actualizar.bgcolor = tema.DISABLED
        self.boton_actualizar.color = tema.DISABLED_TEXT

    # Definicion de metodos para desbloquear botones de actualizacion.
    def desbloquear_actualizacion(self):
        self.boton_actualizar.disabled = False
        self.boton_actualizar.bgcolor = tema.PRIMARY
        self.boton_actualizar.color = tema.SURFACE

    # Definicion de metodos para verificar si el campo de nombre del departamento tiene un valor.
    def verificar_departamento(self):
        return bool(self.nombre.value)

    # Definicion de metodos para vaciar el id del departamento seleccionado.
    def vaciar_id_dep_seleccionado(self):
        self.id_dep_seleccionado = None

    # Definicion de metodos para vaciar el campo de nombre del departamento.
    def vaciar_textfield(self):
        self.nombre.value = ""

    # Definicion de metodos para vaciar la tabla de departamentos.
    def vaciar_tabla_departamentos(self):
        self.tabla_departamentos.rows.clear()

    # Definicion de metodos para obtener el nombre del departamento desde el campo de texto.
    def obt_nombre_dep(self):
        nombre = str(self.nombre.value)
        return nombre

    # Definicion de metodos para registrar un departamento en la base de datos.
    def registrar_dep(self, e):
        if not self.verificar_departamento():
            self.mostrar_mensajes(
                "Debe ingresar el nombre de un departamento para poder registrar",
                tema.DANGER
            )
            return
        nombre = self.obt_nombre_dep()
        deps = self.conn.ejecutar_sql(BUSCAR_DEP, (nombre,))
        if len(deps) > 0:
            self.mostrar_mensajes(
                "Esta intentando registrar un departamento ya existente en la base de datos",
                tema.DANGER
            )
        else:
            self.conn.ejecutar_sql(REGISTER_DEP, (nombre,))
            self.vaciar_textfield()
            self.mostrar_dep_registrados()
            self.mostrar_mensajes("Departamento registrado exitosamente", tema.ACCENT)

    # Definicion de metodos para mostrar los departamentos registrados en la tabla.
    def mostrar_dep_registrados(self):
        self.vaciar_tabla_departamentos()
        departamentos = self.conn.ejecutar_sql_seleccion_total(OBTENER_DEP)

        for departamento in departamentos:
            self.tabla_departamentos.rows.append(
                ft.DataRow(
                    on_select_changed=self.obtner_dato_departamento,
                    cells=[
                        ft.DataCell(ft.Text(departamento[0])),
                        ft.DataCell(ft.Text(departamento[1])),
                    ]
                )
            )

        self.page.update()

    # Definicion de metodos para obtener los datos del departamento seleccionado en la tabla.
    def obtner_dato_departamento(self, e):
        self.id_dep_seleccionado = e.control.cells[0].content.value
        self.nombre.value = e.control.cells[1].content.value
        self.bloquear_registro()
        self.desbloquear_actualizacion()
        self.page.update()

    # Definicion de metodos para actualizar los datos del departamento seleccionado en la base de datos.
    def actualizar_datos_dep(self, e):
        if not self.verificar_departamento():
            self.mostrar_mensajes("Debe ingresar el nuevo nombre del departamento para actualizar",
                                  tema.DANGER)
        else:
            nuevo_nombre = self.obt_nombre_dep()
            self.conn.ejecutar_sql(ACTUALIZAR_DEP, (nuevo_nombre, self.id_dep_seleccionado))
            self.bloquear_actualizacion()
            self.desbloquear_registro()
            self.mostrar_dep_registrados()
            self.vaciar_textfield()
            self.mostrar_mensajes("Departamento actualizado exitosamente", tema.ACCENT)
            self.vaciar_id_dep_seleccionado()

    # Definicion de metodos para limpiar los datos del formulario al cerrar sesion.
    def limpiar_datos_cerrar_sesion(self):
        self.vaciar_id_dep_seleccionado()
        self.vaciar_textfield()
        self.bloquear_actualizacion()
        self.desbloquear_registro()
        self.vaciar_tabla_departamentos()
