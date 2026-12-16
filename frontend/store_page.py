import flet as ft

from backend.carrito import (
    agregar_producto,
    obtener_resumen,
    eliminar_producto,
    modificar_cantidad,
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


def _account_item(icon: str, label: str) -> ft.Column:
    return ft.Column(
        controls=[
            ft.Icon(icon, color=COLORS["pink"], size=20),
            ft.Text(label, color=COLORS["muted"], size=11),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=3,
    )


def _category_chip(label: str, selected: bool = False) -> ft.Container:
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


def _filter_products(query: str) -> list[dict[str, object]]:
    """Filtra productos por nombre, categoría o descripción (sin distinguir mayúsculas)."""
    normalized_query = query.strip().lower()
    if not normalized_query:
        return []
    return [
        product
        for product in CATALOGO_PRODUCTOS
        if normalized_query in str(product["nombre"]).lower()
        or normalized_query in str(product["categoria"]).lower()
        or normalized_query in str(product["descripcion"]).lower()
    ]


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

    search_results_container = ft.Container(visible=False)

    def handle_search_change(event: ft.ControlEvent) -> None:
        """Filtra productos mientras el usuario escribe en el buscador."""
        query = (event.control.value or "").strip()
        filtered_products = _filter_products(query)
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
                        ft.Text("Catálogo", color=COLORS["muted"], size=13),
                        ft.Text("Ofertas", color=COLORS["muted"], size=13),
                    ],
                    spacing=16,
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
                        _account_item(ft.Icons.PERSON_OUTLINE, "Mi cuenta"),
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
                            "Mejora tu\nsetup.",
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
        controls=[
            ft.Text(
                "Catálogo",
                color=COLORS["text"],
                size=25,
                weight=ft.FontWeight.BOLD,
            ),
            ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Text("Ordenar por", color=COLORS["muted"], size=12),
                        ft.Icon(
                            ft.Icons.EXPAND_MORE,
                            color=COLORS["muted"],
                            size=18,
                        ),
                    ],
                    spacing=6,
                ),
                border=ft.Border.all(1, COLORS["line"]),
                border_radius=9,
                padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    categories = ft.ResponsiveRow(
        controls=[
            ft.Container(
                content=_category_chip(
                    label, selected=(label == "Todos")
                ),
                col={"xs": 4, "sm": 3, "md": 2},
            )
            for label in [
                "Todos",
                "Computadoras",
                "Audio",
                "Monitores",
                "Accesorios",
            ]
        ],
        columns=12,
        spacing=8,
        run_spacing=8,
    )

    highlighted_products = ft.Row(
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
                width=260,
            )
            for product in CATALOGO_PRODUCTOS
            if product["destacado"]
        ],
        scroll=ft.ScrollMode.AUTO,
        spacing=14,
        expand=True,
    )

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

    categories_list = []
    for category in ["Computadoras", "Audio", "Monitores", "Accesorios"]:
        category_products = [
            product
            for product in CATALOGO_PRODUCTOS
            if product["categoria"] == category
        ]
        if not category_products:
            continue
        categories_list.append(
            ft.Text(
                category,
                color=COLORS["text"],
                size=20,
                weight=ft.FontWeight.BOLD,
            )
        )
        categories_list.append(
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

    products = ft.Column(controls=categories_list, spacing=16)

    content = ft.Column(
        controls=[
            header,
            hero,
            search_results_container,
            catalog_header,
            categories,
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
