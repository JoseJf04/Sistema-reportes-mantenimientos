"""Modulo de diseno compartido: colores, tipografia y estilos base para el frontend."""

import flet as ft

# Paleta de colores
BACKGROUND = "#F8FAFC"
SURFACE = "#FFFFFF"
PRIMARY = "#4F46E5"
ACCENT = "#10B981"
DANGER = "#EF4444"
WARNING = "#F59E0B"
TEXT = "#1F2937"
MUTED = "#6B7280"
DISABLED = "#E5E7EB"
DISABLED_TEXT = "#9CA3AF"
BORDER = "#E2E8F0"

# Tipografia (tamanos en pixeles)
H1 = 28
H2 = 20
BODY = 16
CAPTION = 14

# Pesos de fuente
FONT_WEIGHT_BOLD = ft.FontWeight.BOLD
FONT_WEIGHT_NORMAL = ft.FontWeight.NORMAL

# Radio de borde
BORDER_RADIUS_SMALL = 8
BORDER_RADIUS_MEDIUM = 10
BORDER_RADIUS_LARGE = 16

# Espaciado
SPACING_SMALL = 10
SPACING_MEDIUM = 20
SPACING_LARGE = 30


def estilo_boton_primario():
    """Estilo para botones de accion principal."""
    return {
        "bgcolor": PRIMARY,
        "color": SURFACE,
        "style": ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=BORDER_RADIUS_SMALL)),
    }


def estilo_boton_secundario():
    """Estilo para botones de accion secundaria."""
    return {
        "bgcolor": MUTED,
        "color": SURFACE,
        "style": ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=BORDER_RADIUS_SMALL)),
    }


def estilo_boton_danger():
    """Estilo para botones de accion destructiva."""
    return {
        "bgcolor": DANGER,
        "color": SURFACE,
        "style": ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=BORDER_RADIUS_SMALL)),
    }


def estilo_textfield():
    """Estilo para campos de texto."""
    return {
        "bgcolor": SURFACE,
        "border_color": MUTED,
        "border_width": 1,
        "border_radius": BORDER_RADIUS_SMALL,
        "color": TEXT,
    }


def estilo_tarjeta():
    """Estilo para contenedores tipo tarjeta."""
    return {
        "bgcolor": SURFACE,
        "border_radius": BORDER_RADIUS_LARGE,
    }


def estilo_boton_deshabilitado():
    """Estilo para botones deshabilitados."""
    return {
        "bgcolor": DISABLED,
        "color": DISABLED_TEXT,
        "style": ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=BORDER_RADIUS_SMALL)),
    }
