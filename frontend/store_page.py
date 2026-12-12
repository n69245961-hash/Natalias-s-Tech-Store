import flet as ft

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


def main(page: ft.Page) -> None:
    page.title = "Natalia´s Tech Store"
    page.bgcolor = COLORS["background"]
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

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
                content=ft.TextField(
                    hint_text="Buscar productos",
                    prefix_icon=ft.Icons.SEARCH,
                    read_only=True,
                    height=46,
                    text_size=13,
                    filled=True,
                    fill_color=COLORS["surface"],
                    border_color=COLORS["line"],
                    border_radius=10,
                ),
                col={"xs": 12, "md": 5},
            ),
            ft.Container(
                content=ft.Row(
                    controls=[
                        _account_item(ft.Icons.PERSON_OUTLINE, "Mi cuenta"),
                        _account_item(
                            ft.Icons.SHOPPING_CART_OUTLINED, "Carrito"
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
