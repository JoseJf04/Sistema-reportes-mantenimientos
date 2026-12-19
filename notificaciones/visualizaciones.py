"""Pantalla de visualizacion de notificaciones"""

import flet as ft

from datetime import datetime

from basedatos.funciones_manejo_db.querys import(OBTENER_MANTENIMIENTOS, ACTUALIZAR_ESTADO_MANTENIMIENTO)

from utilidades.validar_fechas import validar_fecha
from utilidades.convertir_fechas import transformar_fecha_DD_MM_AAAA

import estilos.tema as tema


class VisualizacionesNotif:
    def __init__(self, page, mostrar_mensajes, conector):
        self.conn = conector
        self.page = page

        self.texto_descripcion = ft.Text(
            value="Notificaciones de Mantenimientos por Realizar",
            size=tema.H1,
            color=tema.TEXT,
        )

        self.filtrado_fecha = ft.TextField(
            label="Fecha de notificaciones a consultar DD-MM-AAAA:",
            width=450,
            input_filter=ft.InputFilter(allow=True, regex_string=r"^[0-9-]*$", replacement_string=""),
            **tema.estilo_textfield(),
        )

        self.boton_filtrar = ft.IconButton(
            on_click=self.filtrar_mostrar_mantenimientos,
            icon="SEARCH",
            icon_color=tema.PRIMARY,
        )

        self.mostrar_mensajes = mostrar_mensajes

        self.fila_texto_desc = ft.Row(controls=[self.texto_descripcion], alignment="Center")

        self.fila_elementos_filtrado = ft.Row(
            controls=[self.filtrado_fecha, self.boton_filtrar],
            alignment=ft.MainAxisAlignment.CENTER
        )

        self.panel_lista_notificaciones = ft.ExpansionPanelList(
            expand_icon_color=tema.MUTED,
            elevation=8,
            divider_color=tema.MUTED,
        )

        self.columna_elementos = ft.Column(
            controls=[self.fila_texto_desc, self.fila_elementos_filtrado, self.panel_lista_notificaciones],
            spacing=30
        )

        self.vista_lista = ft.ListView(controls=[self.columna_elementos])

        self.container_elementos = ft.Container(
            **tema.estilo_tarjeta(),
            content=self.vista_lista,
            padding=25,
        )

        self.content = ft.ResponsiveRow(controls=[self.container_elementos], expand=True)

        self.mostrar_notificaciones_mantenimientos(self.filtrar_mantenimientos())

    def obtener_fecha_desde(self):
        return str(self.filtrado_fecha.value)

    def completar_mantenimiento(self, e: ft.ControlEvent):
        panel = e.control.data
        indice_notificacion = panel.header.value
        self.conn.ejecutar_sql(ACTUALIZAR_ESTADO_MANTENIMIENTO, ("Completado", indice_notificacion))
        print(f"Se completo el mantenimiento: {indice_notificacion}")
        self.mostrar_notificaciones_mantenimientos(self.filtrar_mantenimientos())

    def filtrar_mantenimientos(self, fecha_desde=None):
        sql_filtrado_mantenimiento = OBTENER_MANTENIMIENTOS + """ WHERE m.fecha_programada = %s
        AND (m.estado_mantenimiento = 'Pendiente por realizar'
        OR m.estado_mantenimiento = 'En proceso'
        OR m.estado_mantenimiento = 'Reprogramado')
        ORDER BY m.id_mantenimiento DESC"""

        mantenimientos = None
        if not fecha_desde:
            fecha = datetime.now()
            fecha_actual = f"{fecha.year}-{fecha.month}-{fecha.day}"
            mantenimientos = self.conn.ejecutar_sql(sql_filtrado_mantenimiento, (fecha_actual,))
        else:
            fecha_desde = transformar_fecha_DD_MM_AAAA(fecha_desde)
            mantenimientos = self.conn.ejecutar_sql(sql_filtrado_mantenimiento, (fecha_desde,))
        return mantenimientos

    def mostrar_notificaciones_mantenimientos(self, mantenimientos):
        self.panel_lista_notificaciones.controls.clear()
        if mantenimientos:
            for mantenimiento in mantenimientos:
                identificador = mantenimiento[0]
                descripcion = mantenimiento[1]
                equipo = mantenimiento[2]
                tipo_equipo = mantenimiento[3]
                marca_equipo = mantenimiento[4]
                modelo_equipo = mantenimiento[5]
                departamento = mantenimiento[7]
                usuario = mantenimiento[9]
                estado = mantenimiento[11]

                exp_n = ft.ExpansionPanel(
                    bgcolor=tema.SURFACE,
                    header=ft.Text(identificador, size=16, color=tema.TEXT),
                    expanded=True,
                )

                exp_n.content = ft.ListTile(
                    title=ft.Text(
                        f"Tarea a realizar: {descripcion} al equipo {equipo} {tipo_equipo} {marca_equipo} {modelo_equipo}",
                        color=tema.TEXT, size=18,
                    ),
                    subtitle=ft.Text(f"\nUsuario encargado de la tarea: {usuario} en el departamento de {departamento} ({estado})"),
                    bgcolor=tema.SURFACE,
                    trailing=ft.IconButton(
                        icon="CHECK_ROUNDED",
                        bgcolor=tema.PRIMARY,
                        icon_color=tema.SURFACE,
                        on_click=self.completar_mantenimiento,
                        data=exp_n
                    )
                )
                self.panel_lista_notificaciones.controls.append(exp_n)
        self.page.update()

    def filtrar_mostrar_mantenimientos(self, e):
        fecha_desde = self.obtener_fecha_desde()
        if not validar_fecha(fecha_desde):
            self.mostrar_mensajes("Formato de fecha incorrecto, formato correcto: DD-MM-AAAA", tema.DANGER)
        else:
            mantenimientos = self.filtrar_mantenimientos(fecha_desde)
            self.mostrar_notificaciones_mantenimientos(mantenimientos)
