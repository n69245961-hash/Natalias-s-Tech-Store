import flet as ft

from backend.carrito import (
    agregar_producto,
    obtener_resumen,
    eliminar_producto,
    modificar_cantidad,
)
from backend.filtros import CATEGORIAS, filtrar_productos
from backend.ordenamiento import (
    SORT_DEFAULT,
    SORT_NAME_ASC,
    SORT_PRICE_ASC,
    SORT_PRICE_DESC,
    ordenar_productos,
)
from frontend.catalogo import CATALOGO_PRODUCTOS


COLORS = {
    "background": "#10131C",
    "surface": "#1A2030",
    "surface_light": "#222A3C",
    "text": "#F4F7FC",
    "muted": "#AAB6C8",
    "pink": "#F472B6",
    "blue": "#60A5FA",
    "line": "#30394B",
}

# Frase principal del banner. Puedes cambiar este texto manualmente.
BANNER_TITULO = "Potencia tu\nespacio."


def _account_item(icon: str, label: str, on_click: object = None) -> ft.Container:
    # Ítem del encabezado (Mi cuenta / etc.) con acción clickeable opcional.
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Icon(icon, color=COLORS["pink"], size=20),
                ft.Text(label, color=COLORS["muted"], size=11),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=3,
        ),
        ink=True,
        on_click=on_click,
        border_radius=8,
        padding=ft.Padding.symmetric(horizontal=4, vertical=2),
    )


def _category_chip(
    label: str,
    selected: bool = False,
    on_click: object = None,
) -> ft.Container:
    # Chip de categoría: on_click permite filtrar el catálogo al tocarlo.
    return ft.Container(
        content=ft.Text(
            label,
            color=COLORS["background"] if selected else COLORS["muted"],
            size=12,
            weight=ft.FontWeight.BOLD if selected else ft.FontWeight.NORMAL,
        ),
        bgcolor=COLORS["pink"] if selected else COLORS["surface"],
        border=ft.Border.all(
            1, COLORS["pink"] if selected else COLORS["line"]
        ),
        border_radius=20,
        padding=ft.Padding.symmetric(horizontal=15, vertical=9),
        ink=True,
        on_click=on_click,
    )


def _format_price(price: object) -> str:
    return f"₡{float(price):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _product_card(
    product: dict[str, object],
    on_select: object,
    on_add_to_cart: object = None,
) -> ft.Container:
    price = _format_price(product["precio"])
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Container(
                    content=ft.Image(
                        # Cambia "imagen" en frontend/catalogo.py para reemplazar el producto.
                        src=str(product["imagen"]),
                        error_content=ft.Icon(
                            ft.Icons.IMAGE_OUTLINED,
                            color=COLORS["muted"],
                            size=38,
                        ),
                        fit=ft.BoxFit.COVER,
                        expand=True,
                        border_radius=12,
                        semantics_label=str(product["nombre"]),
                    ),
                    height=145,
                    bgcolor=COLORS["surface_light"],
                    border_radius=12,
                ),
                ft.Text(
                    str(product["categoria"]).upper(),
                    color=COLORS["blue"],
                    size=10,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    str(product["nombre"]),
                    color=COLORS["text"],
                    size=14,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Row(
                    controls=[
                        ft.Text(
                            price,
                            color=COLORS["text"],
                            size=16,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Container(
                            content=ft.Text(
                                "+",
                                color=COLORS["background"],
                                size=20,
                                weight=ft.FontWeight.BOLD,
                            ),
                            width=30,
                            height=30,
                            alignment=ft.Alignment(0, 0),
                            bgcolor=COLORS["pink"],
                            border_radius=8,
                            ink=True,
                            on_click=on_add_to_cart,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
            spacing=10,
        ),
        bgcolor=COLORS["surface"],
        border=ft.Border.all(1, COLORS["line"]),
        border_radius=14,
        padding=12,
        ink=True,
        on_click=on_select,
    )


def _product_details_dialog(
    page: ft.Page,
    product: dict[str, object],
) -> ft.AlertDialog:
    characteristics = [
        ft.Row(
            controls=[
                ft.Icon(ft.Icons.CHECK_CIRCLE_OUTLINE, color=COLORS["pink"], size=18),
                ft.Text(str(characteristic), color=COLORS["text"], size=13),
            ],
            spacing=8,
        )
        for characteristic in product["caracteristicas"]
    ]

    dialog = ft.AlertDialog(
        modal=True,
        bgcolor=COLORS["surface"],
        title=ft.Text(
            str(product["nombre"]),
            color=COLORS["text"],
            weight=ft.FontWeight.BOLD,
        ),
        content=ft.Column(
            controls=[
                ft.ResponsiveRow(
                    controls=[
                        ft.Container(
                            content=ft.Image(
                                src=str(product["imagen"]),
                                error_content=ft.Icon(
                                    ft.Icons.IMAGE_OUTLINED,
                                    color=COLORS["muted"],
                                    size=38,
                                ),
                                fit=ft.BoxFit.COVER,
                                border_radius=12,
                            ),
                            height=180,
                            bgcolor=COLORS["surface_light"],
                            border_radius=12,
                            col={"xs": 12, "md": 5},
                        ),
                        ft.Column(
                            controls=[
                                ft.Text(
                                    str(product["descripcion"]),
                                    color=COLORS["muted"],
                                    size=14,
                                ),
                                ft.Text(
                                    _format_price(product["precio"]),
                                    color=COLORS["pink"],
                                    size=22,
                                    weight=ft.FontWeight.BOLD,
                                ),
                                ft.Column(
                                    controls=characteristics,
                                    spacing=8,
                                ),
                            ],
                            spacing=12,
                            expand=True,
                        ),
                    ],
                    columns=12,
                    spacing=12,
                    run_spacing=12,
                )
            ],
            width=650,
            spacing=12,
        ),
        actions=[
            ft.TextButton(
                "Cerrar",
                on_click=lambda event: _close_product_dialog(page, dialog),
            )
        ],
    )
    return dialog


def _close_product_dialog(page: ft.Page, dialog: ft.AlertDialog) -> None:
    dialog.open = False
    page.update()


def _show_product_details(
    page: ft.Page,
    product: dict[str, object],
) -> None:
    page.show_dialog(_product_details_dialog(page, product))


def _mostrar_mi_cuenta(page: ft.Page) -> None:
    """Muestra un panel sencillo de cuenta (sin login real ni pagos)."""
    dialog = ft.AlertDialog(
        modal=True,
        bgcolor=COLORS["surface"],
        title=ft.Text(
            "Mi cuenta",
            color=COLORS["text"],
            weight=ft.FontWeight.BOLD,
        ),
        content=ft.Column(
            controls=[
                ft.Icon(ft.Icons.PERSON_OUTLINE, color=COLORS["pink"], size=40),
                ft.Text("Bienvenido/a a Natalia's Tech Store", color=COLORS["text"], size=14),
                ft.Text(
                    "Inicia sesión próximamente para ver tus pedidos y datos.",
                    color=COLORS["muted"],
                    size=12,
                ),
            ],
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            tight=True,
            width=360,
        ),
        actions=[
            ft.TextButton(
                "Cerrar",
                on_click=lambda e: _cerrar_dialogo(page, dialog),
            )
        ],
    )
    page.show_dialog(dialog)


def _cerrar_dialogo(page: ft.Page, dialog: ft.AlertDialog) -> None:
    dialog.open = False
    page.update()


def _session_id(page: ft.Page) -> str:
    return str(id(page))


def _actualizar_contador_carrito(page: ft.Page, badge: ft.Text) -> None:
    resumen = obtener_resumen(_session_id(page))
    badge.value = str(resumen["contador_unidades"])
    page.update()


def _construir_dialogo_carrito(page: ft.Page) -> ft.AlertDialog:
    resumen = obtener_resumen(_session_id(page))
    items = resumen["items"]

    if not items:
        contenido = ft.Column(
            controls=[
                ft.Text(
                    "Tu carrito está vacío.",
                    color=COLORS["muted"],
                    size=14,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    "Agrega productos desde el catálogo.",
                    color=COLORS["muted"],
                    size=12,
                ),
                ft.Row(
                    controls=[
                        ft.Text(
                            "Total: ",
                            color=COLORS["text"],
                            size=16,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Text(
                            _format_price(resumen["total"]),
                            color=COLORS["pink"],
                            size=16,
                            weight=ft.FontWeight.BOLD,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
            ],
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    else:
        filas = []
        for item in items:
            def hacer_incrementar(pid=item["id"]):
                def incrementar(e):
                    resultado = modificar_cantidad(
                        _session_id(page), pid, item["cantidad"] + 1
                    )
                    if resultado["ok"]:
                        _actualizar_contador_carrito(page, badge_contador)
                        dialog_carrito.open = False
                        page.update()
                        page.show_dialog(_construir_dialogo_carrito(page))
                    else:
                        _mostrar_mensaje(page, resultado["mensaje"])

                return incrementar

            def hacer_decrementar(pid=item["id"]):
                def decrementar(e):
                    if item["cantidad"] <= 1:
                        return
                    resultado = modificar_cantidad(
                        _session_id(page), pid, item["cantidad"] - 1
                    )
                    if resultado["ok"]:
                        _actualizar_contador_carrito(page, badge_contador)
                        dialog_carrito.open = False
                        page.update()
                        page.show_dialog(_construir_dialogo_carrito(page))
                    else:
                        _mostrar_mensaje(page, resultado["mensaje"])

                return decrementar

            def hacer_eliminar(pid=item["id"]):
                def eliminar(e):
                    resultado = eliminar_producto(_session_id(page), pid)
                    if resultado["ok"]:
                        _actualizar_contador_carrito(page, badge_contador)
                        dialog_carrito.open = False
                        page.update()
                        page.show_dialog(_construir_dialogo_carrito(page))
                    else:
                        _mostrar_mensaje(page, resultado["mensaje"])

                return eliminar

            filas.append(
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Container(
                                content=ft.Image(
                                    src=str(item["imagen"] or ""),
                                    fit=ft.BoxFit.COVER,
                                    border_radius=8,
                                    error_content=ft.Icon(
                                        ft.Icons.IMAGE_OUTLINED,
                                        color=COLORS["muted"],
                                        size=24,
                                    ),
                                ),
                                width=60,
                                height=60,
                                bgcolor=COLORS["surface_light"],
                                border_radius=8,
                            ),
                            ft.Column(
                                controls=[
                                    ft.Text(
                                        str(item["nombre"]),
                                        color=COLORS["text"],
                                        size=13,
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    ft.Text(
                                        _format_price(item["precio_unitario"]),
                                        color=COLORS["muted"],
                                        size=12,
                                    ),
                                ],
                                spacing=2,
                                expand=True,
                            ),
                            ft.Row(
                                controls=[
                                    ft.IconButton(
                                        icon=ft.Icons.REMOVE,
                                        icon_color=COLORS["muted"],
                                        icon_size=18,
                                        on_click=hacer_decrementar(),
                                    ),
                                    ft.Text(
                                        str(item["cantidad"]),
                                        color=COLORS["text"],
                                        size=13,
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.ADD,
                                        icon_color=COLORS["pink"],
                                        icon_size=18,
                                        on_click=hacer_incrementar(),
                                    ),
                                ],
                                spacing=5,
                            ),
                            ft.Text(
                                _format_price(item["subtotal"]),
                                color=COLORS["text"],
                                size=13,
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE_OUTLINE,
                                icon_color=COLORS["muted"],
                                icon_size=18,
                                on_click=hacer_eliminar(),
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    padding=ft.Padding.symmetric(horizontal=8, vertical=6),
                )
            )

        contenido = ft.Column(
            controls=filas
            + [
                ft.Divider(color=COLORS["line"]),
                ft.Row(
                    controls=[
                        ft.Text(
                            "Total: ",
                            color=COLORS["text"],
                            size=16,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Text(
                            _format_price(resumen["total"]),
                            color=COLORS["pink"],
                            size=18,
                            weight=ft.FontWeight.BOLD,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
            ],
            spacing=10,
            width=520,
        )

    dialog_carrito = ft.AlertDialog(
        modal=True,
        bgcolor=COLORS["surface"],
        title=ft.Text(
            "Carrito de compras",
            color=COLORS["text"],
            weight=ft.FontWeight.BOLD,
        ),
        content=contenido,
        actions=[
            ft.TextButton(
                "Cerrar",
                on_click=lambda e: _cerrar_carrito(page, dialog_carrito),
            )
        ],
    )
    return dialog_carrito


badge_contador = ft.Text("0", color=COLORS["background"], size=12, weight=ft.FontWeight.BOLD)


def _abrir_carrito(page: ft.Page) -> None:
    _actualizar_contador_carrito(page, badge_contador)
    dialog = _construir_dialogo_carrito(page)
    page.show_dialog(dialog)


def _mostrar_mensaje(page: ft.Page, mensaje: str) -> None:
    page.snack_bar = ft.SnackBar(
        content=ft.Text(mensaje),
        bgcolor=COLORS["surface_light"],
    )
    page.snack_bar.open = True
    page.update()


def _cerrar_carrito(page: ft.Page, dialog: ft.AlertDialog) -> None:
    dialog.open = False
    page.update()


def _agregar_al_carrito(page: ft.Page, producto_id: str) -> None:
    resultado = agregar_producto(_session_id(page), producto_id, 1)
    if resultado["ok"]:
        _actualizar_contador_carrito(page, badge_contador)
        _abrir_carrito(page)
    else:
        _mostrar_mensaje(page, resultado["mensaje"])


def _filter_products(query: str, sort_key: str = SORT_DEFAULT) -> list[dict[str, object]]:
    """Filtra productos por nombre, categoría o descripción (sin distinguir mayúsculas)."""
    normalized_query = query.strip().lower()
    if not normalized_query:
        return []
    filtered_products = [
        product
        for product in CATALOGO_PRODUCTOS
        if normalized_query in str(product["nombre"]).lower()
        or normalized_query in str(product["categoria"]).lower()
        or normalized_query in str(product["descripcion"]).lower()
    ]
    # El ordenamiento se delega al backend (regla de negocio, sin Flet).
    return ordenar_productos(filtered_products, sort_key)


def _build_products_grid(
    page: ft.Page,
    products: list[dict[str, object]],
    empty_message: str,
) -> ft.Control:
    """Construye una cuadrícula responsiva de productos o un mensaje vacío."""
    if not products:
        return ft.Text(
            empty_message,
            color=COLORS["muted"],
            size=14,
        )
    return ft.ResponsiveRow(
        controls=[
            ft.Container(
                content=_product_card(
                    product,
                    on_select=lambda event, product=product: _show_product_details(
                        page,
                        product,
                    ),
                    on_add_to_cart=lambda event, product=product: _agregar_al_carrito(
                        page, product["id"]
                    ),
                ),
                col={"xs": 12, "sm": 6, "md": 4, "lg": 3},
            )
            for product in products
        ],
        columns=12,
        spacing=14,
        run_spacing=14,
    )


def main(page: ft.Page) -> None:
    page.title = "Natalia´s Tech Store"
    page.bgcolor = COLORS["background"]
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Texto guía del buscador (puedes cambiarlo manualmente).
    search_placeholder = "Buscar productos"
    # Mensaje cuando no hay coincidencias (puedes cambiarlo manualmente).
    no_results_message = "No se encontraron productos para tu búsqueda."
    # Mensaje cuando un filtro (categoría/ofertas) no devuelve productos.
    no_filter_message = "No hay productos para mostrar en esta selección."

    # Clave de desplazamiento para enfocar la sección de catálogo (Catálogo/Explorar/Ofertas).
    catalog_anchor_key = "catalogo-seccion"

    search_results_container = ft.Container(visible=False)
    # Estado actual del ordenamiento seleccionado en el dropdown.
    current_sort_key = SORT_DEFAULT
    # Estado actual de filtros (categoría seleccionada y modo ofertas).
    # Ajusta estos valores iniciales si quieres otra vista por defecto.
    current_category = "Todos"
    show_offers_only = False

    def refresh_search_results() -> None:
        """Actualiza los resultados de búsqueda según texto y orden actuales."""
        query = (search_field.value or "").strip()
        filtered_products = _filter_products(query, current_sort_key)
        search_results_container.content = (
            ft.Column(
                controls=[
                    ft.Text(
                        "Resultados de búsqueda",
                        color=COLORS["text"],
                        size=20,
                        weight=ft.FontWeight.BOLD,
                    ),
                    _build_products_grid(page, filtered_products, no_results_message),
                ],
                spacing=10,
            )
            if query
            else None
        )
        search_results_container.visible = bool(query)

    def handle_search_change(event: ft.ControlEvent) -> None:
        """Filtra productos mientras el usuario escribe en el buscador."""
        refresh_search_results()
        page.update()

    search_field = ft.TextField(
        hint_text=search_placeholder,
        prefix_icon=ft.Icons.SEARCH,
        height=46,
        text_size=13,
        filled=True,
        fill_color=COLORS["surface"],
        border_color=COLORS["line"],
        border_radius=10,
        color=COLORS["text"],
        on_change=handle_search_change,
    )

    def build_category_sections(products: list[dict[str, object]]) -> list[ft.Control]:
        """Construye las secciones por categoría respetando el orden recibido."""
        sections: list[ft.Control] = []
        for category in ["Computadoras", "Audio", "Monitores", "Accesorios"]:
            category_products = [
                product for product in products if product["categoria"] == category
            ]
            if not category_products:
                continue
            sections.append(
                ft.Text(
                    category,
                    color=COLORS["text"],
                    size=20,
                    weight=ft.FontWeight.BOLD,
                )
            )
            sections.append(
                ft.ResponsiveRow(
                    controls=[
                        ft.Container(
                            content=_product_card(
                                product,
                                on_select=lambda event, product=product: _show_product_details(
                                    page,
                                    product,
                                ),
                                on_add_to_cart=lambda event, product=product: _agregar_al_carrito(
                                    page, product["id"]
                                ),
                            ),
                            col={"xs": 12, "sm": 6, "lg": 3},
                        )
                        for product in category_products
                    ],
                    columns=12,
                    spacing=14,
                    run_spacing=14,
                )
            )
        if not sections:
            # Mensaje vacío cuando el filtro no produce resultados.
            sections.append(
                ft.Text(
                    no_filter_message,
                    color=COLORS["muted"],
                    size=14,
                )
            )
        return sections

    def build_highlighted_controls(
        products: list[dict[str, object]],
    ) -> list[ft.Control]:
        """Tarjetas del carrusel de Destacados respetando el orden recibido."""
        return [
            ft.Container(
                content=_product_card(
                    product,
                    on_select=lambda event, product=product: _show_product_details(
                        page,
                        product,
                    ),
                    on_add_to_cart=lambda event, product=product: _agregar_al_carrito(
                        page, product["id"]
                    ),
                ),
                width=260,
            )
            for product in products
            if product["destacado"]
        ]

    products_sections = ft.Column(
        controls=build_category_sections(list(CATALOGO_PRODUCTOS)),
        spacing=16,
    )

    highlighted_products = ft.Row(
        controls=build_highlighted_controls(list(CATALOGO_PRODUCTOS)),
        scroll=ft.ScrollMode.AUTO,
        spacing=14,
        expand=True,
    )

    # Referencias a controles que se actualizan al filtrar (se asignan más abajo).
    categories_row = ft.ResponsiveRow(columns=12, spacing=8, run_spacing=8)
    catalog_nav_button = ft.Container()
    offers_nav_button = ft.Container()

    def _nav_button_style(active: bool) -> tuple[str, bool]:
        # Color y peso para botones del encabezado (Catálogo / Ofertas).
        return (COLORS["pink"] if active else COLORS["muted"], active)

    def refresh_nav_buttons() -> None:
        """Actualiza el estado visual de Catálogo/Ofertas en el encabezado."""
        catalog_active = (not show_offers_only) and current_category == "Todos"
        offers_active = show_offers_only
        cat_color, cat_bold = _nav_button_style(catalog_active)
        off_color, off_bold = _nav_button_style(offers_active)
        catalog_nav_button.content = ft.Text(
            "Catálogo",
            color=cat_color,
            size=13,
            weight=ft.FontWeight.BOLD if cat_bold else ft.FontWeight.NORMAL,
        )
        offers_nav_button.content = ft.Text(
            "Ofertas",
            color=off_color,
            size=13,
            weight=ft.FontWeight.BOLD if off_bold else ft.FontWeight.NORMAL,
        )

    def refresh_categories() -> None:
        """Reconstruye los chips de categoría marcando la selección activa."""
        categories_row.controls = [
            ft.Container(
                content=_category_chip(
                    label,
                    selected=(label == current_category and not show_offers_only),
                    on_click=lambda e, selected=label: handle_category_click(selected),
                ),
                col={"xs": 4, "sm": 3, "md": 2},
            )
            for label in CATEGORIAS
        ]

    def get_visible_products() -> list[dict[str, object]]:
        """Aplica filtro (categoría/ofertas) + orden actual usando lógica de backend."""
        filtered = filtrar_productos(
            CATALOGO_PRODUCTOS,
            categoria=current_category,
            solo_ofertas=show_offers_only,
        )
        return ordenar_productos(filtered, current_sort_key)

    def refresh_catalog_view() -> None:
        """Refresca destacados, secciones, chips y botones según el estado actual."""
        visible_products = get_visible_products()
        highlighted_products.controls = build_highlighted_controls(visible_products)
        products_sections.controls = build_category_sections(visible_products)
        refresh_categories()
        refresh_nav_buttons()
        refresh_search_results()

    def scroll_to_catalog() -> None:
        """Desplaza la vista a la sección de catálogo."""
        page.scroll_to(scroll_key=catalog_anchor_key, duration=300)

    def handle_category_click(category: str) -> None:
        """Filtra por categoría (desactiva modo ofertas) de forma consistente."""
        nonlocal current_category, show_offers_only
        current_category = category
        show_offers_only = False
        refresh_catalog_view()
        page.update()

    def handle_show_catalog(event: ft.ControlEvent = None) -> None:
        """Muestra el catálogo completo (Todos) y enfoca la sección."""
        nonlocal current_category, show_offers_only
        current_category = "Todos"
        show_offers_only = False
        refresh_catalog_view()
        page.update()
        scroll_to_catalog()

    def handle_show_offers(event: ft.ControlEvent = None) -> None:
        """Activa/desactiva el filtro de ofertas y enfoca la sección."""
        nonlocal current_category, show_offers_only
        # Alterna ofertas; al activar, vuelve a "Todos" para mostrar todas las ofertas.
        show_offers_only = not show_offers_only
        if show_offers_only:
            current_category = "Todos"
        refresh_catalog_view()
        page.update()
        scroll_to_catalog()

    def handle_sort_change(event: ft.ControlEvent) -> None:
        """Ordena destacados, categorías y búsqueda respetando el filtro activo."""
        nonlocal current_sort_key
        # En Flet 1.1.4, on_select ya trae el nuevo valor en event.control.value.
        current_sort_key = event.control.value or SORT_DEFAULT
        refresh_catalog_view()
        page.update()

    # Opciones y colores del control "Ordenar por" (ajusta aquí si necesitas otro contraste).
    sort_option_text_color = COLORS["text"]  # Color del texto de cada opción del menú.
    sort_menu_bgcolor = COLORS["surface"]  # Fondo del menú desplegable en tema oscuro.

    def _sort_option(key: str, label: str) -> ft.dropdown.Option:
        # text: lo que muestra el control cerrado al quedar seleccionado.
        # content/style: cómo se ve la opción dentro del menú oscuro.
        return ft.dropdown.Option(
            key=key,
            text=label,
            content=ft.Text(label, color=sort_option_text_color, size=13),
            style=ft.ButtonStyle(color=sort_option_text_color),
        )

    sort_dropdown = ft.Dropdown(
        label="Ordenar por",
        value=SORT_DEFAULT,
        width=230,
        dense=True,
        text_size=13,
        bgcolor=COLORS["surface"],
        border_color=COLORS["line"],
        focused_border_color=COLORS["pink"],
        color=COLORS["text"],
        label_style=ft.TextStyle(color=COLORS["muted"]),
        text_style=ft.TextStyle(color=COLORS["text"]),
        # Estilo del menú desplegable: fondo oscuro para mantener contraste con el texto.
        menu_style=ft.MenuStyle(bgcolor=sort_menu_bgcolor),
        # Clave (backend) -> texto visible: cambia el texto para renombrar la opción.
        options=[
            _sort_option(SORT_DEFAULT, "Recomendados"),
            _sort_option(SORT_NAME_ASC, "Artículo (A-Z)"),
            _sort_option(SORT_PRICE_ASC, "Precio (menor a mayor)"),
            _sort_option(SORT_PRICE_DESC, "Precio (mayor a menor)"),
        ],
        on_select=handle_sort_change,
    )

    # Botones de navegación del encabezado (clickeables).
    catalog_nav_button = ft.Container(
        content=ft.Text("Catálogo", color=COLORS["muted"], size=13),
        ink=True,
        border_radius=6,
        padding=ft.Padding.symmetric(horizontal=6, vertical=4),
        on_click=handle_show_catalog,
    )
    offers_nav_button = ft.Container(
        content=ft.Text("Ofertas", color=COLORS["muted"], size=13),
        ink=True,
        border_radius=6,
        padding=ft.Padding.symmetric(horizontal=6, vertical=4),
        on_click=handle_show_offers,
    )

    header = ft.ResponsiveRow(
        controls=[
            ft.Container(
                content=ft.Text(
                    # Personaliza el logotipo modificando este texto y sus estilos.
                    spans=[
                        ft.TextSpan(
                            "Natalia´s",
                            ft.TextStyle(color=COLORS["text"]),
                        ),
                        ft.TextSpan(
                            " Tech Store",
                            ft.TextStyle(color=COLORS["pink"]),
                        ),
                    ],
                    size=24,
                    weight=ft.FontWeight.BOLD,
                ),
                col={"xs": 6, "md": 2},
            ),
            ft.Container(
                content=ft.Row(
                    controls=[
                        catalog_nav_button,
                        offers_nav_button,
                    ],
                    spacing=8,
                ),
                col={"xs": 6, "md": 2},
            ),
            ft.Container(
                content=search_field,
                col={"xs": 12, "md": 5},
            ),
            ft.Container(
                content=ft.Row(
                    controls=[
                        _account_item(
                            ft.Icons.PERSON_OUTLINE,
                            "Mi cuenta",
                            on_click=lambda e: _mostrar_mi_cuenta(page),
                        ),
                        ft.Container(
                            content=ft.Stack(
                                controls=[
                                    ft.Column(
                                        controls=[
                                            ft.Icon(
                                                ft.Icons.SHOPPING_CART_OUTLINED,
                                                color=COLORS["pink"],
                                                size=20,
                                            ),
                                            ft.Text(
                                                "Carrito",
                                                color=COLORS["muted"],
                                                size=11,
                                            ),
                                        ],
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        spacing=3,
                                    ),
                                    ft.Container(
                                        content=badge_contador,
                                        bgcolor=COLORS["pink"],
                                        border_radius=10,
                                        padding=ft.Padding.all(2),
                                        alignment=ft.Alignment(0.85, 0.15),
                                    ),
                                ],
                            ),
                            on_click=lambda e: _abrir_carrito(page),
                            ink=True,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.END,
                    spacing=20,
                ),
                col={"xs": 12, "md": 3},
            ),
        ],
        columns=12,
        spacing=12,
        run_spacing=12,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    hero = ft.ResponsiveRow(
        controls=[
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "TECNOLOGÍA PARA TI",
                            color=COLORS["pink"],
                            size=11,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Text(
                            BANNER_TITULO,
                            color=COLORS["text"],
                            size=40,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Text(
                            "Tecnología para trabajar, jugar y crear.",
                            color=COLORS["muted"],
                            size=14,
                        ),
                        ft.Container(
                            content=ft.Text(
                                "Explorar catálogo",
                                color=COLORS["background"],
                                size=13,
                                weight=ft.FontWeight.BOLD,
                            ),
                            bgcolor=COLORS["pink"],
                            border_radius=9,
                            padding=ft.Padding.symmetric(
                                horizontal=18, vertical=12
                            ),
                            # Botón principal: muestra catálogo completo y enfoca la sección.
                            ink=True,
                            on_click=handle_show_catalog,
                        ),
                    ],
                    spacing=12,
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                bgcolor=COLORS["surface"],
                border_radius=16,
                padding=28,
                height=280,
                col={"xs": 12, "md": 5},
            ),
            ft.Container(
                content=ft.Image(
                    # Personaliza el banner principal reemplazando esta imagen.
                    src="images/laptop.jpg",
                    fit=ft.BoxFit.COVER,
                    expand=True,
                    border_radius=16,
                    semantics_label="Laptop para el banner de Tech Store",
                ),
                border_radius=16,
                height=280,
                col={"xs": 12, "md": 7},
            ),
        ],
        columns=12,
        spacing=12,
        run_spacing=12,
    )

    catalog_header = ft.Row(
        key=catalog_anchor_key,
        controls=[
            ft.Text(
                "Catálogo",
                color=COLORS["text"],
                size=25,
                weight=ft.FontWeight.BOLD,
            ),
            sort_dropdown,
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    # Inicializa chips de categoría y estado visual de navegación.
    refresh_categories()
    refresh_nav_buttons()

    # highlighted_products se crea antes para poder reordenarlo/filtrarlo.
    # Flechas de navegacion del carrusel (modifica iconos/tamanio aqui).
    carousel = ft.Row(
        controls=[
            ft.IconButton(
                icon=ft.Icons.CHEVRON_LEFT,
                icon_color=COLORS["text"],
                on_click=lambda e: highlighted_products.scroll_to(delta=-260, duration=300),
            ),
            highlighted_products,
            ft.IconButton(
                icon=ft.Icons.CHEVRON_RIGHT,
                icon_color=COLORS["text"],
                on_click=lambda e: highlighted_products.scroll_to(delta=260, duration=300),
            ),
        ],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=8,
    )

    products = products_sections

    content = ft.Column(
        controls=[
            header,
            hero,
            search_results_container,
            catalog_header,
            categories_row,
            ft.Text(
                "Destacados",
                color=COLORS["text"],
                size=20,
                weight=ft.FontWeight.BOLD,
            ),
            carousel,
            products,
            ft.Text(
                "Seleccione un producto para ver su descripción y características.",
                color=COLORS["muted"],
                size=11,
            ),
        ],
        spacing=20,
        width=None,
        expand=True,
    )

    page.add(content)
