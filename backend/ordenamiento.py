# Lógica de ordenamiento del catálogo (sin dependencias de Flet/UI).
# Estos valores se comparten con la interfaz para identificar la opción elegida.
import unicodedata

# Claves de ordenamiento (cámbielas aquí y en las opciones del frontend si renombra una):
# "default": recomendados (orden original). "name_asc": artículo A-Z.
# "price_asc": precio menor a mayor. "price_desc": precio mayor a menor.
SORT_DEFAULT = "default"
SORT_NAME_ASC = "name_asc"
SORT_PRICE_ASC = "price_asc"
SORT_PRICE_DESC = "price_desc"


def _clave_nombre(product: dict[str, object]) -> str:
    """Clave A-Z del artículo: sin distinguir mayúsculas ni acentos del español."""
    nombre = str(product.get("nombre") or "").strip().casefold()
    # NFD separa la letra de su acento (Á -> A + acento); se descartan las marcas.
    sin_acentos = "".join(
        caracter
        for caracter in unicodedata.normalize("NFD", nombre)
        if unicodedata.category(caracter) != "Mn"
    )
    return sin_acentos


def _precio(product: dict[str, object]) -> float:
    """Precio numérico del artículo; 0 si falta o no es un número válido."""
    try:
        return float(product.get("precio") or 0)
    except (TypeError, ValueError):
        return 0.0


def ordenar_productos(
    products: list[dict[str, object]],
    sort_key: str = SORT_DEFAULT,
) -> list[dict[str, object]]:
    """Devuelve una nueva lista de productos ordenada por artículo o precio."""
    sorted_products = list(products)

    if sort_key == SORT_NAME_ASC:
        # Por artículo (A-Z), ignorando mayúsculas y acentos.
        return sorted(sorted_products, key=_clave_nombre)

    if sort_key == SORT_PRICE_ASC:
        # Por precio, de menor a mayor.
        return sorted(sorted_products, key=_precio)

    if sort_key == SORT_PRICE_DESC:
        # Por precio, de mayor a menor.
        return sorted(sorted_products, key=_precio, reverse=True)

    # "Recomendados" / valor desconocido: conserva el orden recibido.
    return sorted_products
