# Funciones de filtrado del catálogo (lógica de negocio, sin dependencias de Flet/UI).
# Estas funciones son puras y se pueden reutilizar desde FastAPI u otra capa.

# Categorías visibles en la tienda (ajusta el orden o nombres si cambias el catálogo).
CATEGORIAS = ["Todos", "Computadoras", "Audio", "Monitores", "Accesorios"]


def filtrar_por_categoria(productos, categoria):
    """Devuelve los productos de la categoría indicada.

    Si la categoría es "Todos" (o vacía/None), devuelve una copia de la lista completa.
    La comparación ignora mayúsculas/minúsculas para ser tolerante.
    """
    if not categoria or str(categoria).strip().lower() == "todos":
        return list(productos)
    categoria_normalizada = str(categoria).strip().lower()
    return [
        producto
        for producto in productos
        if str(producto.get("categoria", "")).strip().lower() == categoria_normalizada
    ]


def es_oferta(producto):
    """Indica si un producto tiene oferta/descuento activo.

    Regla simple: hay oferta si tiene descuento numérico > 0 o un precio_anterior.
    """
    descuento = producto.get("descuento")
    precio_anterior = producto.get("precio_anterior")
    if isinstance(descuento, (int, float)) and descuento > 0:
        return True
    if isinstance(precio_anterior, (int, float)) and precio_anterior > 0:
        return True
    return False


def filtrar_ofertas(productos):
    """Devuelve solo los productos que están en oferta/descuento."""
    return [producto for producto in productos if es_oferta(producto)]


def filtrar_productos(productos, categoria="Todos", solo_ofertas=False):
    """Aplica los filtros principales del catálogo (categoría y/u ofertas).

    - categoria: nombre de categoría o "Todos".
    - solo_ofertas: si es True, limita el resultado a productos con oferta.
    Devuelve una nueva lista (no modifica la original).
    """
    resultado = filtrar_por_categoria(productos, categoria)
    if solo_ofertas:
        resultado = filtrar_ofertas(resultado)
    return resultado
