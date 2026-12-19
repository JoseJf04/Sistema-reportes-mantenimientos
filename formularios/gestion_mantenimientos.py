"""Formulario de gestion de mantenimientos a equipos"""

import flet as ft

from basedatos.funciones_manejo_db.querys import (REGISTRAR_MANTENIMIENTO, BUSCAR_EQUIPO,
                                                  OBTENER_MANTENIMIENTOS, ACTUALIZAR_DATOS_MANTENIMIENTO,
                                                  BORRAR_MANTENIMIENTO, OBTENER_DEP)

from formularios.opciones_desplegables import (opciones_estado_mantenimiento,
                                               opciones_tipos_equipos)

from PDF.generador_reportes_pdf import PDF

from utilidades.validar_fechas import validar_fecha
from utilidades.convertir_fechas import transformar_fecha_DD_MM_AAAA
from utilidades.convertir_fechas import transformar_fecha_AAAA_MM_DD

import estilos.tema as tema


"""Definicion de la clase GestionMantenimientos que representa el formulario de gestion de mantenimientos."""
class GestionMantenimientos:
    def __init__(self, page, usuario, mostrar_mensajes, conector):
        self.page = page
        self.usuario = usuario
        self.conn = conector

        # Variable para almacenar el id del mantenimiento seleccionado en la tabla.
        self.mantenimiento_seleccionado = None

        # Texto descriptivo del formulario de gestion de mantenimientos.
        self.text_desc_formulario = ft.Text(
            value="Registro de mantenimientos.", weight=ft.FontWeight.BOLD, style="italic", size=tema.H2, color=tema.TEXT
        )

        # Campo de texto para ingresar el identificador del equipo.
        self.id_equipo = ft.TextField(
            label="Identificador del equipo", **tema.estilo_textfield()
        )

        # Campo de texto para ingresar la fecha agendada del mantenimiento.
        self.fecha_programada = ft.TextField(
            label="Fecha Agendada DD-MM-AAAA",
            input_filter=ft.InputFilter(allow=True, regex_string=r"^[0-9-]*$", replacement_string=""),
            **tema.estilo_textfield(),
        )

        # Menu desplegable para seleccionar el estado del mantenimiento.
        self.estado_mantenimiento = ft.Dropdown(
            value="", label="Estado del mantenimiento", **tema.estilo_textfield()
        )
        self.estado_mantenimiento.options = opciones_estado_mantenimiento

        # Campo de texto para ingresar la descripcion del mantenimiento a realizar.
        self.descripcion_mantenimiento = ft.TextField(
            label="Desc. del mantenimiento a realizar",
            multiline=True,
            **tema.estilo_textfield(),
        )

        # Definicion de botones para registrar mantenimientos.
        self.boton_guardar = ft.ElevatedButton(
            on_click=self.registrar_mantenimiento, text="Registrar", width=90, height=40,
            **tema.estilo_boton_primario(),
        )

        # Definicion de botones para actualizar mantenimientos.
        self.boton_actualizar = ft.ElevatedButton(
            on_click=self.actualizar_datos_mantenimiento, text="Actualizar", width=90, height=40,
            **tema.estilo_boton_secundario(),
        )
        self.boton_actualizar.disabled = True

        # Definicion de botones para borrar mantenimientos.
        self.boton_borrar = ft.ElevatedButton(
            on_click=self.borrar_mantenimiento, text="Borrar", width=90, height=40,
            **tema.estilo_boton_secundario(),
        )
        self.boton_borrar.disabled = True

        # Texto descriptivo de la tabla de mantenimientos registrados.
        self.texto_desc_tabla = ft.Text(
            value="Mantenimientos registrados.",
            weight=ft.FontWeight.BOLD,
            style="italic", size=tema.H2, color=tema.TEXT
        )

        # Menu desplegable para filtrar los mantenimientos por departamento.
        self.filtrado_departamentos = ft.Dropdown(
            value="", label="Departamento", width=180, **tema.estilo_textfield()
        )

        # Menu desplegable para filtrar los mantenimientos por tipo de equipo.
        self.filtrado_tipo_equipo = ft.Dropdown(
            value="", label="Tipo Equipo", width=155, **tema.estilo_textfield()
        )
        self.filtrado_tipo_equipo.options = opciones_tipos_equipos

        # Campo de texto para ingresar la fecha inicial del filtrado de mantenimientos.
        self.filtrado_fecha_desde = ft.TextField(
            label="Desde:", width=130, multiline=True,
            input_filter=ft.InputFilter(allow=True, regex_string=r"^[0-9-]*$", replacement_string=""),
            **tema.estilo_textfield(),
        )

        # Campo de texto para ingresar la fecha final del filtrado de mantenimientos.
        self.filtrado_fecha_hasta = ft.TextField(
            label="Hasta:", width=130, multiline=True,
            input_filter=ft.InputFilter(allow=True, regex_string=r"^[0-9-]*$", replacement_string=""),
            **tema.estilo_textfield(),
        )

        # Definicion de boton para filtrar los mantenimientos registrados.
        self.boton_buscar = ft.IconButton(
            on_click=self.filtrar_mostrar_mantenimientos,
            icon="SEARCH",
            icon_color=tema.PRIMARY,
        )

        # Definicion de boton para generar el reporte PDF de los mantenimientos registrados.
        self.boton_generar_pdf = ft.IconButton(
            on_click=self.guardar_reporte_mantenimientos,
            icon="PICTURE_AS_PDF_OUTLINED",
            icon_color=tema.ACCENT,
        )

        # Definicion de la tabla para mostrar los mantenimientos registrados.
        self.tabla_mantenimientos = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text(value="ID")),
                ft.DataColumn(ft.Text(value="DESCRIPCION")),
                ft.DataColumn(ft.Text(value="EQUIPO")),
                ft.DataColumn(ft.Text(value="TIPO EQUIPO")),
                ft.DataColumn(ft.Text(value="MARCA")),
                ft.DataColumn(ft.Text(value="MODELO")),
                ft.DataColumn(ft.Text(value="DEPARTAMENTO")),
                ft.DataColumn(ft.Text(value="FECHA")),
                ft.DataColumn(ft.Text(value="ESTADO")),
            ],
            bgcolor=tema.SURFACE,
            border_radius=tema.BORDER_RADIUS_SMALL,
            column_spacing=15,
            expand=True,
            data_row_min_height=50,
            data_row_max_height=100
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
                self.fecha_programada,
                self.estado_mantenimiento,
                self.descripcion_mantenimiento,
                self.fila_botones
            ],
            spacing=20
        )

        # Definicion de la vista de lista que contiene la columna de elementos del formulario.
        self.vista_de_lista_formulario = ft.ListView(controls=[self.columna_elementos_formulario])

        # Definicion del contenedor que contiene el formulario de mantenimientos con estilo de tarjeta.
        self.formulario_gestion = ft.Container(
            **tema.estilo_tarjeta(),
            content=self.vista_de_lista_formulario,
            col=4,
            padding=15
        )

        # Definicion de la fila que contiene los elementos para filtrar los mantenimientos registrados.
        self.fila_elementos_filtrado = ft.Row(
            controls=[
                self.filtrado_departamentos,
                self.filtrado_tipo_equipo,
                self.filtrado_fecha_desde,
                self.filtrado_fecha_hasta,
                self.boton_buscar,
                self.boton_generar_pdf
            ]
        )

        # Definicion de la columna que contiene los elementos de la tabla de mantenimientos registrados.
        self.columna_tabla_mantenimientos = ft.Column(
            controls=[
                self.texto_desc_tabla,
                self.fila_elementos_filtrado,
                self.tabla_mantenimientos,
            ],
            spacing=20,
            expand=True
        )

        # Definicion de la vista de lista que contiene la columna de la tabla de mantenimientos registrados.
        self.vista_de_lista_tabla = ft.ListView(controls=[self.columna_tabla_mantenimientos])

        # Definicion del contenedor que contiene la vista de lista de la tabla de mantenimientos registrados.
        self.tabla_gestion = ft.Container(
            **tema.estilo_tarjeta(),
            content=self.vista_de_lista_tabla,
            col=8,
            padding=15
        )

        # Definicion de la fila que contiene el formulario y la tabla de mantenimientos registrados.
        self.content = ft.ResponsiveRow(
            controls=[self.formulario_gestion, self.tabla_gestion],
            expand=True
        )

    # Metodo para generar el reporte PDF de los mantenimientos registrados.
    def guardar_reporte_mantenimientos(self, e):
        nombre_reporte = ""
        if not(self.verificar_inputs_filtrado()):
            nombre_reporte = "reporte de mantenimientos"
        else:
            nombre_reporte = f"reporte de mantenimientos {self.filtrado_fecha_desde.value} hasta {self.filtrado_fecha_hasta.value}"

        pdf = PDF()
        pdf.add_page()

        datos = []
        for fila in self.tabla_mantenimientos.rows:
            datos.append([celda.content for celda in fila.cells])

        ancho_de_columnas = [10, 70, 30, 35, 35, 35, 60, 20, 20]
        encabezamiento = ("ID", "DESCRIPCION", "EQUIPO", "TIPO EQUIPO", "MARCA",
                          "MODELO", "DEPARTAMENTO", "FECHA", "ESTADO")
        pdf.crear_tabla(encabezamiento, datos, ancho_de_columnas)
        pdf.output(f"{nombre_reporte}.pdf")

    # Metodo para obtener los departamentos desde la base de datos.
    def obtener_departamentos_db(self):
        self.filtrado_departamentos.options.clear()
        departamentos = self.conn.ejecutar_sql_seleccion_total(OBTENER_DEP)
        for departamento in departamentos:
            self.filtrado_departamentos.options.append(ft.dropdown.Option(text=departamento[1], key=departamento[0]))

    # Metodo para verificar si se han ingresado todos los datos del mantenimiento.
    def verificar_datos(self):
        return not (self.id_equipo.value == "" or self.fecha_programada.value == ""
                    or self.estado_mantenimiento.value == ""
                    or self.descripcion_mantenimiento.value == "")

    # Metodo para verificar si se han ingresado los datos de filtrado.
    def verificar_inputs_filtrado(self):
        return not (self.filtrado_departamentos.value == "" or self.filtrado_tipo_equipo.value == ""
                    or self.filtrado_fecha_desde.value == "" or self.filtrado_fecha_hasta.value == "")

    # Metodo para obtener el id del mantenimiento seleccionado.
    def obtener_id_mantenimiento(self):
        return int(self.mantenimiento_seleccionado)

    # Metodo para obtener la fecha del mantenimiento.
    def obtener_fecha_mantenimiento(self):
        return str(self.fecha_programada.value)

    # Metodo para obtener los datos del mantenimiento a registrar.
    def obtener_datos(self):
        id_equipo = str(self.id_equipo.value)
        ci_usuario = int(self.usuario.obtener_ci_usuario())
        fecha_mantenimiento = transformar_fecha_DD_MM_AAAA(self.obtener_fecha_mantenimiento())
        estado = str(self.estado_mantenimiento.value)
        descripcion = str(self.descripcion_mantenimiento.value)
        return id_equipo, ci_usuario, fecha_mantenimiento, estado, descripcion

    # Metodo para obtener la fecha inicial del filtrado de mantenimientos.
    def obtener_fecha_desde(self):
        return str(self.filtrado_fecha_desde.value)

    # Metodo para obtener la fecha final del filtrado de mantenimientos.
    def obtener_fecha_hasta(self):
        return str(self.filtrado_fecha_hasta.value)

    # Metodo para obtener los datos para filtrar los mantenimientos registrados.
    def obtener_datos_para_filtrado(self):
        departamento = self.filtrado_departamentos.value
        tipo_equipo = self.filtrado_tipo_equipo.value
        fecha_desde = transformar_fecha_DD_MM_AAAA(self.obtener_fecha_desde())
        fecha_hasta = transformar_fecha_DD_MM_AAAA(self.obtener_fecha_hasta())
        return departamento, tipo_equipo, fecha_desde, fecha_hasta

    # Metodo para vaciar el id del mantenimiento seleccionado.
    def vaciar_mantenimiento_seleccionado(self):
        self.mantenimiento_seleccionado = None

    # Metodo para vaciar los campos de entrada del formulario.
    def vaciar_datos(self):
        self.id_equipo.value = ""
        self.fecha_programada.value = ""
        self.estado_mantenimiento.value = ""
        self.estado_mantenimiento.hint_text = ""
        self.descripcion_mantenimiento.value = ""

    # Metodo para vaciar los campos de entrada del filtrado.
    def vaciar_datos_filtrado(self):
        self.filtrado_departamentos.value = ""
        self.filtrado_departamentos.hint_text = ""
        self.filtrado_tipo_equipo.value = ""
        self.filtrado_tipo_equipo.hint_text = ""
        self.filtrado_fecha_desde.value = ""
        self.filtrado_fecha_hasta.value = ""

    # Metodo para vaciar la tabla de mantenimientos registrados.
    def vaciar_tabla_mantenimientos(self):
        self.tabla_mantenimientos.rows.clear()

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

    # Metodo para obtener el mantenimiento seleccionado en la tabla y mostrarlos en el formulario para su actualizacion.
    def obtener_mantenimiento_seleccionado(self, e):
        self.mantenimiento_seleccionado = e.control.cells[0].content.value
        self.id_equipo.value = e.control.cells[2].content.value
        self.fecha_programada.value = e.control.cells[7].content.value
        self.estado_mantenimiento.value = e.control.cells[8].content.value
        self.estado_mantenimiento.hint_text = e.control.cells[8].content.value
        self.descripcion_mantenimiento.value = e.control.cells[1].content.value
        self.bloquear_registro()
        self.desbloquear_actualizacion_borrar()
        self.page.update()

    # Metodo para obtener los mantenimientos registrados desde la base de datos.
    def obtener_mantenimientos(self):
        sql_obtener_mantenimientos = OBTENER_MANTENIMIENTOS + " ORDER BY id_mantenimiento DESC LIMIT 20"
        mantenimientos = self.conn.ejecutar_sql_seleccion_total(sql_obtener_mantenimientos)
        return mantenimientos

    # Metodo para filtrar los mantenimientos registrados por departamento, tipo de equipo y fechas.
    def obtener_mantenimientos_filtrados(self):
        datos_filtrado = self.obtener_datos_para_filtrado()
        sql_filtrado_mantenimientos = OBTENER_MANTENIMIENTOS + """ WHERE d.id = %s AND e.tipo_equipo = %s
        AND m.fecha_programada BETWEEN %s AND %s"""
        mantenimientos_filtrados = self.conn.ejecutar_sql(sql_filtrado_mantenimientos, (*datos_filtrado,))
        return mantenimientos_filtrados

    # Metodo para mostrar los mantenimientos registrados en la tabla.
    def mostrar_mantenimientos(self, mantenimientos):
        self.vaciar_tabla_mantenimientos()
        for mantenimiento in mantenimientos:
            self.tabla_mantenimientos.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(value=mantenimiento[0])),
                        ft.DataCell(ft.Text(value=mantenimiento[1])),
                        ft.DataCell(ft.Text(value=mantenimiento[2])),
                        ft.DataCell(ft.Text(value=mantenimiento[3])),
                        ft.DataCell(ft.Text(value=mantenimiento[4])),
                        ft.DataCell(ft.Text(value=mantenimiento[5])),
                        ft.DataCell(ft.Text(value=mantenimiento[7])),
                        ft.DataCell(
                            ft.Text(
                                value=transformar_fecha_AAAA_MM_DD(str(mantenimiento[10]))
                            )
                        ),
                        ft.DataCell(ft.Text(value=mantenimiento[11])),
                    ],
                    on_select_changed=self.obtener_mantenimiento_seleccionado
                )
            )
        self.page.update()

    # Metodo para filtrar y mostrar los mantenimientos registrados en la tabla.
    def filtrar_mostrar_mantenimientos(self, e):
        if not self.verificar_inputs_filtrado():
            self.mostrar_mensajes("Debe establecer cada uno parametros solicitados para realizar el filtrado de mantenimientos",
                                  tema.DANGER)
        else:
            fecha_desde = self.obtener_fecha_desde()
            fecha_hasta = self.obtener_fecha_hasta()
            if (not validar_fecha(fecha_desde) or not validar_fecha(fecha_hasta)):
                self.mostrar_mensajes("Formato de fechas para filtrar incorrecto, formato correcto: DD-MM-AAAA",
                                      tema.DANGER)
                return
            mantenimientos_filtrados = self.obtener_mantenimientos_filtrados()
            self.mostrar_mantenimientos(mantenimientos_filtrados)

    # Metodo para registrar un nuevo mantenimiento en la base de datos.
    def registrar_mantenimiento(self, e):
        if not self.verificar_datos():
            self.mostrar_mensajes("Debe ingresar todos los datos solicitados para registrar",
                                  tema.DANGER)
        else:
            fecha_mantenimiento = self.fecha_programada.value
            if not validar_fecha(fecha_mantenimiento):
                self.mostrar_mensajes("Formato de fecha incorrecto, formato correcto: DD-MM-AAAA",
                                      tema.DANGER)
                return
            id_equipo = str(self.id_equipo.value)
            equipo = self.conn.ejecutar_sql(BUSCAR_EQUIPO, (id_equipo,))
            if len(equipo) > 0:
                datos_mantenimiento = self.obtener_datos()
                self.conn.ejecutar_sql(REGISTRAR_MANTENIMIENTO, (*datos_mantenimiento,))
                self.vaciar_datos()
                self.mostrar_mensajes("Mantenimiento registrado exitosamente", tema.ACCENT)
                self.mostrar_mantenimientos(self.obtener_mantenimientos())
            else:
                self.mostrar_mensajes("No se encontro equipo registrado con el identificador ingresado",
                                      tema.DANGER)

    # Metodo para actualizar los datos de un mantenimiento registrado en la base de datos.
    def actualizar_datos_mantenimiento(self, e):
        if not self.verificar_datos():
            self.mostrar_mensajes("Debe ingresar cada uno de los datos solicitados para actualizar",
                                  tema.DANGER)
        else:
            fecha_mantenimiento = self.fecha_programada.value
            if not validar_fecha(fecha_mantenimiento):
                self.mostrar_mensajes("Formato de fecha incorrecto, formato correcto: DD-MM-AAAA",
                                      tema.DANGER)
                return
            id_equipo = str(self.id_equipo.value)
            equipo = self.conn.ejecutar_sql(BUSCAR_EQUIPO, (id_equipo,))
            if len(equipo) > 0:
                mantenimiento_selecionado = self.obtener_id_mantenimiento()
                datos_mantenimiento = self.obtener_datos()
                self.conn.ejecutar_sql(ACTUALIZAR_DATOS_MANTENIMIENTO, (*datos_mantenimiento, mantenimiento_selecionado))
                self.vaciar_mantenimiento_seleccionado()
                self.vaciar_datos()
                self.bloquear_actualizacion_borrar()
                self.desbloquear_registro()
                self.mostrar_mantenimientos(self.obtener_mantenimientos())
                self.mostrar_mensajes("Datos de mantenimiento actualizados exitosamente", tema.ACCENT)
            else:
                self.mostrar_mensajes("No se encontro equipo registrado con el identificador ingresado",
                                      tema.DANGER)

    # Metodo para borrar un mantenimiento registrado en la base de datos.
    def borrar_mantenimiento(self, e):
        mantenimiento_selecionado = self.obtener_id_mantenimiento()
        self.conn.ejecutar_sql(BORRAR_MANTENIMIENTO, (mantenimiento_selecionado,))
        self.vaciar_mantenimiento_seleccionado()
        self.vaciar_datos()
        self.bloquear_actualizacion_borrar()
        self.desbloquear_registro()
        self.mostrar_mantenimientos(self.obtener_mantenimientos())
        self.mostrar_mensajes("Mantenimiento borrado exitosamente", tema.ACCENT)

    # Metodo para limpiar los datos del formulario y la tabla de mantenimientos registrados al cerrar sesion.
    def limpiar_datos_cerrar_session(self):
        self.vaciar_mantenimiento_seleccionado()
        self.vaciar_datos()
        self.bloquear_actualizacion_borrar()
        self.desbloquear_registro()
        self.vaciar_datos_filtrado()
        self.vaciar_tabla_mantenimientos()
