"""Formulario de gestion de equipos"""

import flet as ft

from basedatos.funciones_manejo_db.querys import(OBTENER_DEP, OBTENER_EQUIPOS, BUSCAR_EQUIPO,
                                                 REGISTRAR_EQUIPO, BORRAR_EQUIPO, ACTUALIZAR_DATOS_EQUIPO)

from formularios.opciones_desplegables import opciones_tipos_equipos

import estilos.tema as tema

"""Definicion de la clase GestionEquipos que representa el formulario de gestion de equipos."""
class GestionEquipos:
    def __init__(self, page, mostrar_mensajes, conector):
        self.page = page
        self.conn = conector

        # Texto descriptivo del formulario de gestion de equipos.
        self.texto_desc_formulario = ft.Text(
            "Informacion de los equipos.", weight=ft.FontWeight.BOLD, style="italic", size=tema.H2, color=tema.TEXT
        )

        # Campo de texto para ingresar el identificador del equipo.
        self.identificador = ft.TextField(
            label="Identificador del equipo", **tema.estilo_textfield()
        )

        # Campo de texto para ingresar la descripcion del equipo.
        self.descripcion = ft.TextField(
            label="Descripcion del equipo", **tema.estilo_textfield()
        )

        # Campo de texto para ingresar la marca del equipo.
        self.marca = ft.TextField(label="Marca", **tema.estilo_textfield())

        # Campo de texto para ingresar el modelo del equipo.
        self.modelo = ft.TextField(label="Modelo", **tema.estilo_textfield())

        # Menu desplegable para seleccionar el tipo de equipo.
        self.tipo_equipo = ft.Dropdown(
            value="", label="Seleccionar Tipo de Equipo", **tema.estilo_textfield()
        )
        self.tipo_equipo.options = opciones_tipos_equipos

        # Menu desplegable para seleccionar el departamento al que pertenece el equipo.
        self.departamento = ft.Dropdown(
            value="", label="Departamento al que pertenece", **tema.estilo_textfield()
        )

        # Definicion de botones para registrar equipos.
        self.boton_guardar = ft.ElevatedButton(
            on_click=self.registrar_equipo, text="Registrar", width=90, height=40,
            **tema.estilo_boton_primario(),
        )

        # Definicion de botones para actualizar equipos.
        self.boton_modificar = ft.ElevatedButton(
            on_click=self.actualizar_datos_equipo, text="Actualizar", width=90, height=40,
            **tema.estilo_boton_secundario(),
        )
        self.boton_modificar.disabled = True

        # Definicion de botones para borrar equipos.
        self.boton_borrar = ft.ElevatedButton(
            on_click=self.borrar_equipo, text="Borrar", width=90, height=40,
            **tema.estilo_boton_secundario(),
        )
        self.boton_borrar.disabled = True

        # Texto descriptivo de la tabla de equipos registrados.
        self.texto_desc_tabla = ft.Text(
            "Equipos registrados.", weight=ft.FontWeight.BOLD, style="italic", size=tema.H2, color=tema.TEXT
        )

        # Menu desplegable para filtrar los equipos por departamento y tipo de equipo.
        self.filtrado_departamento = ft.Dropdown(
            value="", label="Departamento", width=180, **tema.estilo_textfield()
        )

        # Menu desplegable para filtrar los equipos por tipo de equipo.
        self.filtrado_tipo_equipo = ft.Dropdown(
            value="", label="Tipo de Equipo", width=180, **tema.estilo_textfield()
        )
        self.filtrado_tipo_equipo.options = opciones_tipos_equipos

        # Definicion de boton para filtrar los equipos registrados por departamento y tipo de equipo.
        self.boton_buscar = ft.IconButton(
            on_click=self.filtrar_mostrar_equipos,
            icon="SEARCH",
            icon_color=tema.PRIMARY,
        )

        # Definicion de la tabla para mostrar los equipos registrados.
        self.tabla_equipos = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text(value="ID")),
                ft.DataColumn(ft.Text(value="DESCRIPCION")),
                ft.DataColumn(ft.Text(value="MARCA")),
                ft.DataColumn(ft.Text(value="MODELO")),
                ft.DataColumn(ft.Text(value="TIPO")),
                ft.DataColumn(ft.Text(value="DEPARTAMENTO")),
            ],
            bgcolor=tema.SURFACE,
            border_radius=tema.BORDER_RADIUS_SMALL,
            expand=True,
            data_row_min_height=50,
            data_row_max_height=80,
        )

        # Atributo que almacena la funcion para mostrar mensajes en la aplicacion.
        self.mostrar_mensajes = mostrar_mensajes

        # Definicion de la fila que contiene los botones de accion.
        self.fila_botones = ft.Row(
            controls=[self.boton_guardar, self.boton_modificar, self.boton_borrar],
            alignment="Center"
        )

        # Definicion de la columna que contiene los elementos del formulario.
        self.columna_elementos_formulario = ft.Column(
            controls=[
                self.texto_desc_formulario,
                self.identificador,
                self.descripcion,
                self.marca,
                self.modelo,
                self.tipo_equipo,
                self.departamento,
                self.fila_botones,
            ],
            spacing=20
        )

        # Definicion del contenedor que contiene la columna de elementos del formulario.
        self.formulario = ft.Container(
            **tema.estilo_tarjeta(),
            content=self.columna_elementos_formulario,
            col=4,
            padding=15
        )

        # Definicion de la fila que contiene los elementos para filtrar los equipos registrados.
        self.fila_elementos_filtrado = ft.Row(
            controls=[
                self.filtrado_departamento,
                self.filtrado_tipo_equipo,
                self.boton_buscar
            ],
        )

        # Definicion de la fila que contiene la tabla de equipos registrados.
        self.fila_tabla_equipos = ft.Row(controls=[self.tabla_equipos])

        # Definicion de la columna que contiene los elementos de la tabla de equipos registrados.
        self.columna_tabla_equipos = ft.Column(
            controls=[
                self.texto_desc_tabla,
                self.fila_elementos_filtrado,
                self.fila_tabla_equipos
            ],
            spacing=20,
            expand=True,
        )

        # Definicion de la vista de lista que contiene la columna de la tabla de equipos registrados.
        self.vista_de_lista = ft.ListView(controls=[self.columna_tabla_equipos])

        # Definicion del contenedor que contiene la vista de lista de la tabla de equipos registrados.
        self.tabla_gestion = ft.Container(
            **tema.estilo_tarjeta(),
            content=self.vista_de_lista,
            col=8,
            padding=15
        )

        # Definicion de la fila que contiene el formulario y la tabla de equipos registrados.
        self.content = ft.ResponsiveRow(
            controls=[self.formulario, self.tabla_gestion],
            expand=True
        )

    # Metodo para obtener los departamentos desde la base de datos.
    def obtener_departamentos_db(self):
        self.departamento.options.clear()
        self.filtrado_departamento.options.clear()
        departamentos = self.conn.ejecutar_sql_seleccion_total(OBTENER_DEP)
        for departamento in departamentos:
            self.departamento.options.append(ft.dropdown.Option(text=departamento[1], key=departamento[0]))
            self.filtrado_departamento.options.append(ft.dropdown.Option(text=departamento[1], key=departamento[0]))

    # Metodo para bloquear el boton de registrar.
    def bloquear_registro(self):
        self.boton_guardar.disabled = True
        self.boton_guardar.bgcolor = tema.MUTED
        self.boton_guardar.color = tema.DISABLED_TEXT

    # Metodo para desbloquear el boton de registrar.
    def desbloquear_registro(self):
        self.boton_guardar.disabled = False
        self.boton_guardar.bgcolor = tema.PRIMARY
        self.boton_guardar.color = tema.SURFACE

    # Metodos para bloquear los de actualizar y borrar.
    def bloquear_actualizar_borrar(self):
        self.boton_modificar.disabled = True
        self.boton_modificar.bgcolor = tema.MUTED
        self.boton_modificar.color = tema.DISABLED_TEXT

        self.boton_borrar.disabled = True
        self.boton_borrar.bgcolor = tema.MUTED
        self.boton_borrar.color = tema.DISABLED_TEXT

    # Metodos para desbloquear los botones de actualizar y borrar.
    def desbloquear_actualizar_borrar(self):
        self.boton_modificar.disabled = False
        self.boton_modificar.bgcolor = tema.PRIMARY
        self.boton_modificar.color = tema.SURFACE

        self.boton_borrar.disabled = False
        self.boton_borrar.bgcolor = tema.DANGER
        self.boton_borrar.color = tema.SURFACE  

    # Metodo para verificar si se ha ingresado un identificador de equipo.
    def verificar_id_equipo(self):
        return bool(self.identificador.value)

    # Metodo para verificar si se han ingresado todos los datos del equipo.
    def verificar_datos_equipo(self):
        return not (self.descripcion.value == "" or self.marca.value == "" or
                    self.modelo.value == "" or self.departamento.value == "" or
                    self.tipo_equipo.value == "")

    # Metodo para verificar si se han ingresado los datos de filtrado.
    def verificar_datos_filtrado(self):
        return not (self.filtrado_departamento.value == "" or self.filtrado_tipo_equipo.value == "")

    # Metodo para obtener el identificador del equipo.
    def obtener_id_equipo(self):
        return str(self.identificador.value)

    # Metodo para obtener los datos del equipo a registrar.
    def obtener_datos_registro(self):
        descripcion = str(self.descripcion.value)
        marca = str(self.marca.value)
        modelo = str(self.modelo.value)
        tipo_equipo = str(self.tipo_equipo.value)
        departamento = int(self.departamento.value)
        return descripcion, marca, modelo, tipo_equipo, departamento

    # Metodo para obtener los datos de filtrado de equipos.
    def obtener_datos_filtrado_equipos(self):
        departamento = self.filtrado_departamento.value
        tipo_equipo = self.filtrado_tipo_equipo.value
        return departamento, tipo_equipo

    # Metodo para vaciar los campos de entrada del formulario.
    def vaciar_inputs(self):
        self.identificador.value = ""
        self.descripcion.value = ""
        self.marca.value = ""
        self.modelo.value = ""
        self.tipo_equipo.value = ""
        self.tipo_equipo.hint_text = ""
        self.departamento.value = ""
        self.departamento.hint_text = ""

    # Metodo para vaciar los campos de entrada del filtrado.
    def vaciar_inputs_filtrado(self):
        self.filtrado_departamento.value = ""
        self.filtrado_departamento.hint_text = ""
        self.filtrado_tipo_equipo.value = ""
        self.filtrado_tipo_equipo.hint_text = ""

    # Metodo para vaciar la tabla de equipos registrados.
    def vaciar_tabla_equipos(self):
        self.tabla_equipos.rows.clear()

    # Metodo para obtener los equipos registrados desde la base de datos.
    def obtener_equipos_registrados(self):
        sql_obtener_equipos = OBTENER_EQUIPOS + " ORDER BY id_equipo DESC LIMIT 20"
        equipos_registrados = self.conn.ejecutar_sql_seleccion_total(sql_obtener_equipos)
        return equipos_registrados

    # Metodo para filtrar los equipos registrados por departamento y tipo de equipo.
    def filtrar_equipos_registrados(self):
        datos_filtrado = self.obtener_datos_filtrado_equipos()
        sql_filtrar_equipos = OBTENER_EQUIPOS + " WHERE d.id = %s AND e.tipo_equipo = %s"
        equipos_filtrados = self.conn.ejecutar_sql(sql_filtrar_equipos, (*datos_filtrado,))
        return equipos_filtrados

    # Metodo para mostrar los equipos registrados en la tabla.
    def mostrar_equipos_registrados(self, equipos_registrados):
        self.vaciar_tabla_equipos()
        for equipo in equipos_registrados:
            self.tabla_equipos.rows.append(
                ft.DataRow(
                    on_select_changed=self.obtener_datos_actualizacion,
                    cells=[
                        ft.DataCell(ft.Text(equipo[0])),
                        ft.DataCell(ft.Text(equipo[1])),
                        ft.DataCell(ft.Text(equipo[2])),
                        ft.DataCell(ft.Text(equipo[3])),
                        ft.DataCell(ft.Text(equipo[4])),
                        ft.DataCell(ft.Text(equipo[6])),
                    ]
                )
            )
        self.page.update()

    # Metodo para filtrar y mostrar los equipos registrados en la tabla.
    def filtrar_mostrar_equipos(self, e):
        if not self.verificar_datos_filtrado():
            self.mostrar_mensajes("Debe especificar cada uno de los parametros solicitados para filtrar",
                                  tema.DANGER)
        else:
            equipos_filtrados = self.filtrar_equipos_registrados()
            self.mostrar_equipos_registrados(equipos_filtrados)

    # Metodo para obtener los datos del equipo seleccionado en la tabla y mostrarlos en el formulario para su actualizacion.
    def obtener_datos_actualizacion(self, e):
        id_equipo = e.control.cells[0].content.value
        sql_obtener_equipo = OBTENER_EQUIPOS + " WHERE e.id_equipo = %s"
        equipo = self.conn.ejecutar_sql(sql_obtener_equipo, (id_equipo,))
        _, descripcion, marca, modelo, tipo, id_dep, departamento = equipo[0]
        self.identificador.value = id_equipo
        self.descripcion.value = descripcion
        self.marca.value = marca
        self.modelo.value = modelo
        self.tipo_equipo.value = tipo
        self.tipo_equipo.hint_text = tipo
        self.departamento.value = id_dep
        self.departamento.hint_text = departamento
        self.bloquear_registro()
        self.desbloquear_actualizar_borrar()
        self.page.update()

    # Metodo para registrar un nuevo equipo en la base de datos.
    def registrar_equipo(self, e):
        if not self.verificar_id_equipo() or not self.verificar_datos_equipo():
            self.mostrar_mensajes("Debe ingresar todos los datos solicitado para registrar",
                                  tema.DANGER)
        else:
            id_equipo = self.obtener_id_equipo()
            equipo = self.conn.ejecutar_sql(BUSCAR_EQUIPO, (id_equipo,))
            if len(equipo) > 0:
                self.mostrar_mensajes("Cancelado: Esta intentando registrar un equipo que ya se encuentra registrado",
                                      tema.DANGER)
            else:
                datos_equipo = self.obtener_datos_registro()
                self.conn.ejecutar_sql(REGISTRAR_EQUIPO, (id_equipo, *datos_equipo))
                self.vaciar_inputs()
                self.mostrar_equipos_registrados(self.obtener_equipos_registrados())
                self.mostrar_mensajes("El Equipo ha sido registrado exitosamente", tema.ACCENT)

    # Metodo para actualizar los datos de un equipo registrado en la base de datos.
    def actualizar_datos_equipo(self, e):
        if not self.verificar_id_equipo() or not self.verificar_datos_equipo():
            self.mostrar_mensajes("Debe ingresar cada uno de los datos solicitados para registrar",
                                  tema.DANGER)
        else:
            id_equipo = self.obtener_id_equipo()
            equipo = self.conn.ejecutar_sql(BUSCAR_EQUIPO, (id_equipo,))
            if len(equipo) > 0:
                datos_equipo = self.obtener_datos_registro()
                self.conn.ejecutar_sql(ACTUALIZAR_DATOS_EQUIPO, (*datos_equipo, id_equipo))
                self.vaciar_inputs()
                self.mostrar_equipos_registrados(self.obtener_equipos_registrados())
                self.bloquear_actualizar_borrar()
                self.desbloquear_registro()
                self.mostrar_mensajes("Datos del equipo actualizados exitosamente", tema.ACCENT)
            else:
                self.mostrar_mensajes("No se encontro equipo registrado con el id ingresado",
                                      tema.DANGER)

    # Metodo para borrar un equipo registrado en la base de datos.
    def borrar_equipo(self, e):
        if not self.verificar_id_equipo():
            self.mostrar_mensajes("Debe ingresar el identificador del equipo para poder borrarlo",
                                  tema.DANGER)
        else:
            id_equipo = self.obtener_id_equipo()
            equipo = self.conn.ejecutar_sql(BUSCAR_EQUIPO, (id_equipo,))
            if len(equipo) > 0:
                self.conn.ejecutar_sql(BORRAR_EQUIPO, (id_equipo,))
                self.vaciar_inputs()
                self.mostrar_equipos_registrados(self.obtener_equipos_registrados())
                self.bloquear_actualizar_borrar()
                self.desbloquear_registro()
                self.mostrar_mensajes("Equipo borrado Exitosamente", tema.ACCENT)
            else:
                self.mostrar_mensajes("No se encontro equipo registrado con el id ingresado",
                                      tema.DANGER)

    # Metodo para limpiar los datos del formulario y la tabla de equipos registrados al cerrar sesion.
    def limpiar_datos_cerrar_sesion(self):
        self.vaciar_inputs()
        self.vaciar_inputs_filtrado()
        self.bloquear_actualizar_borrar()
        self.desbloquear_registro()
        self.vaciar_tabla_equipos()