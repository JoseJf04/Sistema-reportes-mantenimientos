"""Formulario de gestion de incidencias en equipos"""

import flet as ft

from basedatos.funciones_manejo_db.querys import (REGISTRAR_INCIDENCIA, OBTENER_INCIDENCIAS,
                                                  BUSCAR_EQUIPO, ACTUALIZAR_DATOS_INCIDENCIA,
                                                  BORRAR_INCIDENCIA, OBTENER_DEP)

from formularios.opciones_desplegables import opciones_estado_equipo, opciones_tipos_equipos

from PDF.generador_reportes_pdf import PDF

from utilidades.validar_fechas import validar_fecha
from utilidades.convertir_fechas import transformar_fecha_DD_MM_AAAA
from utilidades.convertir_fechas import transformar_fecha_AAAA_MM_DD

import estilos.tema as tema


"""Definicion de la clase GestionIncidencias que representa el formulario de gestion de incidencias."""
class GestionIncidencias:
    def __init__(self, page, usuario, mostrar_mensajes, conector):
        self.page = page
        self.usuario = usuario
        self.conn = conector

        # Variable para almacenar el id de la incidencia seleccionada en la tabla.
        self.id_incidencia_seleccionada = None

        # Texto descriptivo del formulario de gestion de incidencias.
        self.text_desc_formulario = ft.Text(
            value="Reporte de incidencias.", weight=ft.FontWeight.BOLD, style="italic", size=tema.H2, color=tema.TEXT
        )

        # Campo de texto para ingresar el identificador del equipo afectado.
        self.id_equipo = ft.TextField(
            label="Identificador del equipo afectado", **tema.estilo_textfield()
        )

        # Campo de texto para ingresar la fecha de reporte de la incidencia.
        self.fecha_reporte = ft.TextField(
            label="Fecha de reporte DD-MM-AAAA",
            input_filter=ft.InputFilter(allow=True, regex_string=r"^[0-9-]*$", replacement_string=""),
            **tema.estilo_textfield(),
        )

        # Menu desplegable para seleccionar el estado actual del equipo.
        self.estado_equipo = ft.Dropdown(
            value="", label="Estado actual del Equipo", **tema.estilo_textfield()
        )
        self.estado_equipo.options = opciones_estado_equipo

        # Campo de texto para ingresar la descripcion de la incidencia.
        self.descripcion_incidencia = ft.TextField(
            label="Descripcion de Incidencia",
            multiline=True,
            **tema.estilo_textfield(),
        )

        # Definicion de botones para registrar incidencias.
        self.boton_guardar = ft.ElevatedButton(
            on_click=self.registrar_incidencia, text="Registrar", width=90, height=40,
            **tema.estilo_boton_primario(),
        )

        # Definicion de botones para actualizar incidencias.
        self.boton_actualizar = ft.ElevatedButton(
            on_click=self.actualizar_datos_incidencia, text="Actualizar", width=90, height=40,
            **tema.estilo_boton_secundario(),
        )
        self.boton_actualizar.disabled = True

        # Definicion de botones para borrar incidencias.
        self.boton_borrar = ft.ElevatedButton(
            on_click=self.borrar_incidencia, text="Borrar", width=90, height=40,
            **tema.estilo_boton_secundario(),
        )
        self.boton_borrar.disabled = True

        # Texto descriptivo de la tabla de incidencias registradas.
        self.texto_desc_tabla = ft.Text(
            value="Incidencias registradas.",
            weight=ft.FontWeight.BOLD,
            style="italic", size=tema.H2, color=tema.TEXT
        )

        # Menu desplegable para filtrar las incidencias por departamento.
        self.filtrado_departamento = ft.Dropdown(
            value="", label="Departamento", width=180, **tema.estilo_textfield()
        )

        # Menu desplegable para filtrar las incidencias por tipo de equipo.
        self.filtrado_tipo_equipo = ft.Dropdown(
            value="", label="Tipo Equipo", width=155, **tema.estilo_textfield()
        )
        self.filtrado_tipo_equipo.options = opciones_tipos_equipos

        # Campo de texto para ingresar la fecha inicial del filtrado de incidencias.
        self.filtrado_fecha_desde = ft.TextField(
            label="Desde:", width=130, multiline=True,
            input_filter=ft.InputFilter(allow=True, regex_string=r"^[0-9-]*$", replacement_string=""),
            **tema.estilo_textfield(),
        )

        # Campo de texto para ingresar la fecha final del filtrado de incidencias.
        self.filtrado_fecha_hasta = ft.TextField(
            label="Hasta:", width=130, multiline=True,
            input_filter=ft.InputFilter(allow=True, regex_string=r"^[0-9-]*$", replacement_string=""),
            **tema.estilo_textfield(),
        )

        # Definicion de boton para filtrar las incidencias registradas.
        self.boton_buscar_incidencia = ft.IconButton(
            on_click=self.filtrar_mostar_incidencias,
            icon="Search",
            icon_color=tema.PRIMARY,
        )

        # Definicion de boton para generar el reporte PDF de las incidencias registradas.
        self.boton_generar_pdf = ft.IconButton(
            on_click=self.guardar_reporte_incidencias,
            icon="PICTURE_AS_PDF_OUTLINED",
            icon_color=tema.ACCENT,
        )

        # Definicion de la tabla para mostrar las incidencias registradas.
        self.tabla_incidencias = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text(value="ID")),
                ft.DataColumn(ft.Text(value="INCIDENCIA")),
                ft.DataColumn(ft.Text(value="EQUIPO")),
                ft.DataColumn(ft.Text(value="TIPO EQUIPO")),
                ft.DataColumn(ft.Text(value="MARCA")),
                ft.DataColumn(ft.Text(value="MODELO")),
                ft.DataColumn(ft.Text(value="DEPARTAMENTO")),
                ft.DataColumn(ft.Text(value="FECHA")),
                ft.DataColumn(ft.Text(value="ESTADO"))
            ],
            bgcolor=tema.SURFACE,
            border_radius=tema.BORDER_RADIUS_SMALL,
            expand=True,
            column_spacing=20,
            data_row_min_height=50,
            data_row_max_height=80,
        )

        # Atributo que almacena la funcion para mostrar mensajes en la aplicacion.
        self.mostrar_mensajes = mostrar_mensajes

        # Definicion de la fila que contiene los botones de accion.
        self.fila_botones = ft.Row(
            controls=[self.boton_guardar, self.boton_actualizar, self.boton_borrar],
            alignment="Center"
        )

        # Definicion de la columna que contiene los elementos del formulario.
        self.columna_elementos_formulario = ft.Column(
            controls=[
                self.text_desc_formulario,
                self.id_equipo,
                self.fecha_reporte,
                self.estado_equipo,
                self.descripcion_incidencia,
                self.fila_botones
            ],
            spacing=20
        )

        # Definicion de la vista de lista que contiene la columna de elementos del formulario.
        self.vista_de_lista_formulario = ft.ListView(controls=[self.columna_elementos_formulario])

        # Definicion del contenedor que contiene el formulario de incidencias con estilo de tarjeta.
        self.formulario_gestion = ft.Container(
            **tema.estilo_tarjeta(),
            content=self.vista_de_lista_formulario,
            col=4,
            padding=15
        )

        # Definicion de la fila que contiene los elementos para filtrar las incidencias registradas.
        self.fila_elementos_filtrado = ft.Row(
            controls=[
                self.filtrado_departamento,
                self.filtrado_tipo_equipo,
                self.filtrado_fecha_desde,
                self.filtrado_fecha_hasta,
                self.boton_buscar_incidencia,
                self.boton_generar_pdf
            ]
        )

        # Definicion de la columna que contiene los elementos de la tabla de incidencias registradas.
        self.columna_tabla_incidencias = ft.Column(
            controls=[
                self.texto_desc_tabla,
                self.fila_elementos_filtrado,
                self.tabla_incidencias,
            ],
            spacing=20,
            expand=True
        )

        # Definicion de la vista de lista que contiene la columna de la tabla de incidencias registradas.
        self.vista_de_lista_tabla = ft.ListView(controls=[self.columna_tabla_incidencias])

        # Definicion del contenedor que contiene la vista de lista de la tabla de incidencias registradas.
        self.tabla_gestion = ft.Container(
            **tema.estilo_tarjeta(),
            content=self.vista_de_lista_tabla,
            col=8,
            padding=15
        )

        # Definicion de la fila que contiene el formulario y la tabla de incidencias registradas.
        self.content = ft.ResponsiveRow(
            controls=[self.formulario_gestion, self.tabla_gestion],
            expand=True
        )

    # Metodo para generar el reporte PDF de las incidencias registradas.
    def guardar_reporte_incidencias(self, e):
        nombre_reporte = ""
        if not(self.verificar_inputs_filtrado()):
            nombre_reporte = "reporte incidencias"
        else:
            nombre_reporte = f"reporte de incidencias {self.filtrado_fecha_desde.value} hasta {self.filtrado_fecha_hasta.value}"

        pdf = PDF()
        pdf.add_page()

        datos = []
        for fila in self.tabla_incidencias.rows:
            datos.append([celda.content for celda in fila.cells])

        ancho_de_columnas = [10, 70, 30, 35, 35, 35, 60, 20, 20]
        encabezamiento = ("ID", "INCIDENCIA", "EQUIPO", "TIPO EQUIPO", "MARCA",
                          "MODELO", "DEPARTAMENTO", "FECHA", "ESTADO")
        pdf.crear_tabla(encabezamiento, datos, ancho_de_columnas)
        pdf.output(f"{nombre_reporte}.pdf")

    # Metodo para obtener los departamentos desde la base de datos.
    def obtener_departamentos_db(self):
        self.filtrado_departamento.options.clear()
        departamentos = self.conn.ejecutar_sql_seleccion_total(OBTENER_DEP)
        for departamento in departamentos:
            self.filtrado_departamento.options.append(ft.dropdown.Option(text=departamento[1], key=departamento[0]))

    # Metodo para verificar si se han ingresado todos los datos de la incidencia.
    def verificar_datos(self):
        return not (self.id_equipo.value == "" or self.fecha_reporte.value == "" or
                    self.estado_equipo.value == "" or self.descripcion_incidencia.value == "")

    # Metodo para verificar si se han ingresado los datos de filtrado.
    def verificar_inputs_filtrado(self):
        return not (self.filtrado_departamento.value == "" or self.filtrado_tipo_equipo.value == ""
                    or self.filtrado_fecha_desde.value == "" or self.filtrado_fecha_hasta.value == "")

    # Metodo para obtener el id de la incidencia seleccionada.
    def obtner_id_incidencia(self):
        return int(self.id_incidencia_seleccionada)

    # Metodo para obtener la fecha de reporte de la incidencia.
    def obtener_fecha_reporte(self):
        return str(self.fecha_reporte.value)

    # Metodo para obtener los datos de la incidencia a registrar.
    def obtener_datos_registro(self):
        id_equipo = str(self.id_equipo.value)
        ci_usuario = int(self.usuario.obtener_ci_usuario())
        fecha_reporte = transformar_fecha_DD_MM_AAAA(self.obtener_fecha_reporte())
        estado_equipo = str(self.estado_equipo.value)
        descripcion_incidendia = str(self.descripcion_incidencia.value)
        return id_equipo, ci_usuario, fecha_reporte, estado_equipo, descripcion_incidendia

    # Metodo para obtener la fecha inicial del filtrado de incidencias.
    def obtener_fecha_desde(self):
        return str(self.filtrado_fecha_desde.value)

    # Metodo para obtener la fecha final del filtrado de incidencias.
    def obtener_fecha_hasta(self):
        return str(self.filtrado_fecha_hasta.value)

    # Metodo para obtener los datos para filtrar las incidencias registradas.
    def obtener_datos_para_filtrado(self):
        departamento = self.filtrado_departamento.value
        tipo_equipo_i = self.filtrado_tipo_equipo.value
        fecha_desde = transformar_fecha_DD_MM_AAAA(self.obtener_fecha_desde())
        fecha_hasta = transformar_fecha_DD_MM_AAAA(self.obtener_fecha_hasta())
        return departamento, tipo_equipo_i, fecha_desde, fecha_hasta

    # Metodo para vaciar el id de la incidencia seleccionada.
    def vaciar_id_incidencia_seleccionada(self):
        self.id_incidencia_seleccionada = None

    # Metodo para vaciar los campos de entrada del formulario.
    def vaciar_datos(self):
        self.id_equipo.value = ""
        self.fecha_reporte.value = ""
        self.estado_equipo.value = ""
        self.estado_equipo.hint_text = ""
        self.descripcion_incidencia.value = ""

    # Metodo para vaciar los campos de entrada del filtrado.
    def vaciar_inputs_filtrado(self):
        self.filtrado_departamento.value = ""
        self.filtrado_departamento.hint_text = ""
        self.filtrado_tipo_equipo.value = ""
        self.filtrado_tipo_equipo.hint_text = ""
        self.filtrado_fecha_desde.value = ""
        self.filtrado_fecha_hasta.value = ""

    # Metodo para vaciar la tabla de incidencias registradas.
    def vaciar_tabla_incidencias(self):
        self.tabla_incidencias.rows.clear()

    # Definicion de metodos para bloquear el boton de registro.
    def bloquear_registro(self):
        self.boton_guardar.disabled = True
        self.boton_guardar.bgcolor = tema.MUTED
        self.boton_guardar.color = tema.DISABLED_TEXT

    # Definicion de metodos para desbloquear el boton de registro.
    def desbloquear_registro(self):
        self.boton_guardar.disabled = False
        self.boton_guardar.bgcolor = tema.PRIMARY
        self.boton_guardar.color = tema.SURFACE

    # Definicion de metodos para bloquear los botones de actualizar y borrar.
    def bloquear_actualizacion_borrar(self):
        self.boton_actualizar.disabled = True
        self.boton_borrar.disabled = True
        self.boton_actualizar.bgcolor = tema.MUTED
        self.boton_borrar.bgcolor = tema.MUTED
        self.boton_actualizar.color = tema.DISABLED_TEXT
        self.boton_borrar.color = tema.DISABLED_TEXT

    # Definicion de metodos para desbloquear los botones de actualizar y borrar.
    def desbloquear_actualizacion_borrar(self):
        self.boton_actualizar.disabled = False
        self.boton_borrar.disabled = False
        self.boton_actualizar.bgcolor = tema.PRIMARY
        self.boton_borrar.bgcolor = tema.DANGER
        self.boton_actualizar.color = tema.SURFACE
        self.boton_borrar.color = tema.SURFACE

    # Metodo para obtener las incidencias registradas desde la base de datos.
    def obtener_incidencias(self):
        sql_obtener_incidencias = OBTENER_INCIDENCIAS + " ORDER BY id_incidencia DESC LIMIT 20"
        incidencias = self.conn.ejecutar_sql_seleccion_total(sql_obtener_incidencias)
        return incidencias

    # Metodo para filtrar las incidencias registradas por departamento, tipo de equipo y fechas.
    def obtener_incidencias_filtradas(self):
        datos_filtrado = self.obtener_datos_para_filtrado()
        sql_filtrado_incidencias = OBTENER_INCIDENCIAS + """ WHERE d.id = %s AND e.tipo_equipo = %s
        AND inc.fecha_reporte BETWEEN %s AND %s"""
        incidencias_filtradas = self.conn.ejecutar_sql(sql_filtrado_incidencias, (*datos_filtrado,))
        return incidencias_filtradas

    # Metodo para mostrar las incidencias registradas en la tabla.
    def mostrar_incidencias_registradas(self, incidencias):
        self.vaciar_tabla_incidencias()
        for incidencia in incidencias:
            self.tabla_incidencias.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(value=incidencia[0])),
                        ft.DataCell(ft.Text(value=incidencia[1])),
                        ft.DataCell(ft.Text(value=incidencia[2])),
                        ft.DataCell(ft.Text(value=incidencia[3])),
                        ft.DataCell(ft.Text(value=incidencia[4])),
                        ft.DataCell(ft.Text(value=incidencia[5])),
                        ft.DataCell(ft.Text(value=incidencia[7])),
                        ft.DataCell(
                            ft.Text(
                                value=transformar_fecha_AAAA_MM_DD(str(incidencia[10]))
                            )
                        ),
                        ft.DataCell(ft.Text(value=incidencia[11])),
                    ],
                    on_select_changed=self.obtener_datos_inidencia_seleccionada
                )
            )
        self.page.update()

    # Metodo para filtrar y mostrar las incidencias registradas en la tabla.
    def filtrar_mostar_incidencias(self, e):
        if not self.verificar_inputs_filtrado():
            self.mostrar_mensajes("Debe establecer cada uno parametros solicitados para realizar el filtrado de incidencias",
                                  tema.DANGER)
        else:
            fecha_desde = self.obtener_fecha_desde()
            fecha_hasta = self.obtener_fecha_hasta()
            if (not validar_fecha(fecha_desde) or not validar_fecha(fecha_hasta)):
                self.mostrar_mensajes("Formatos de fechas para filtrar incorrecto, formato correcto: DD-MM-AAAA",
                                      tema.DANGER)
                return
            incidencias_filtradas = self.obtener_incidencias_filtradas()
            self.mostrar_incidencias_registradas(incidencias_filtradas)

    # Metodo para obtener los datos de la incidencia seleccionada en la tabla y mostrarlos en el formulario para su actualizacion.
    def obtener_datos_inidencia_seleccionada(self, e):
        self.id_incidencia_seleccionada = e.control.cells[0].content.value
        self.id_equipo.value = e.control.cells[2].content.value
        self.fecha_reporte.value = e.control.cells[7].content.value
        self.estado_equipo.value = e.control.cells[8].content.value
        self.estado_equipo.hint_text = e.control.cells[8].content.value
        self.descripcion_incidencia.value = e.control.cells[1].content.value
        self.bloquear_registro()
        self.desbloquear_actualizacion_borrar()
        self.page.update()

    # Metodo para registrar una nueva incidencia en la base de datos.
    def registrar_incidencia(self, e):
        if not self.verificar_datos():
            self.mostrar_mensajes("Debe ingresar todos los datos solicitados para registrar la incidencia",
                                  tema.DANGER)
        else:
            fecha_incidencia = self.obtener_fecha_reporte()
            if not validar_fecha(fecha_incidencia):
                self.mostrar_mensajes("Formato de fecha incorrecto, formato correcto: DD-MM-AAAA",
                                      tema.DANGER)
                return
            id_equipo = str(self.id_equipo.value)
            equipo = self.conn.ejecutar_sql(BUSCAR_EQUIPO, (id_equipo,))
            if len(equipo) > 0:
                datos_incidencia = self.obtener_datos_registro()
                self.conn.ejecutar_sql(REGISTRAR_INCIDENCIA, (*datos_incidencia,))
                self.vaciar_datos()
                self.mostrar_incidencias_registradas(self.obtener_incidencias())
                self.mostrar_mensajes("Incidencia registrada exitosamente", tema.ACCENT)
            else:
                self.mostrar_mensajes("No se encontro equipo registrado con el identificador ingresado",
                                      tema.DANGER)

    # Metodo para actualizar los datos de una incidencia registrada en la base de datos.
    def actualizar_datos_incidencia(self, e):
        if not self.verificar_datos():
            self.mostrar_mensajes("Debe ingresar todos los datos solicitados para actualizar la incidencia",
                                  tema.DANGER)
        else:
            fecha_incidencia = self.obtener_fecha_reporte()
            if not validar_fecha(fecha_incidencia):
                self.mostrar_mensajes("Formato de fecha incorrecto, formato correcto: DD-MM-AAAA",
                                      tema.DANGER)
                return
            id_equipo = str(self.id_equipo.value)
            equipo = self.conn.ejecutar_sql(BUSCAR_EQUIPO, (id_equipo,))
            if len(equipo) > 0:
                id_incidencia = self.obtner_id_incidencia()
                datos_incidencia = self.obtener_datos_registro()
                self.conn.ejecutar_sql(ACTUALIZAR_DATOS_INCIDENCIA, (*datos_incidencia, id_incidencia))
                self.vaciar_id_incidencia_seleccionada()
                self.vaciar_datos()
                self.bloquear_actualizacion_borrar()
                self.desbloquear_registro()
                self.mostrar_incidencias_registradas(self.obtener_incidencias())
                self.mostrar_mensajes("Datos de incidencia actualizados exitosamente", tema.ACCENT)
            else:
                self.mostrar_mensajes("No se encontro equipo registrado con el ID ingresado",
                                      tema.DANGER)

    # Metodo para borrar una incidencia registrada en la base de datos.
    def borrar_incidencia(self, e):
        id_incidencia = self.obtner_id_incidencia()
        self.conn.ejecutar_sql(BORRAR_INCIDENCIA, (id_incidencia,))
        self.vaciar_id_incidencia_seleccionada()
        self.vaciar_datos()
        self.bloquear_actualizacion_borrar()
        self.desbloquear_registro()
        self.mostrar_incidencias_registradas(self.obtener_incidencias())
        self.mostrar_mensajes("Incidencia eliminada exitosamente", tema.ACCENT)

    # Metodo para limpiar los datos del formulario y la tabla de incidencias registradas al cerrar sesion.
    def limpiar_datos_cerrar_sesion(self):
        self.vaciar_id_incidencia_seleccionada()
        self.vaciar_datos()
        self.bloquear_actualizacion_borrar()
        self.desbloquear_registro()
        self.vaciar_inputs_filtrado()
        self.vaciar_tabla_incidencias()
