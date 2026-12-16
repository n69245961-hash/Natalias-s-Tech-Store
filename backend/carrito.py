from decimal import Decimal, InvalidOperation

from frontend.catalogo import CATALOGO_PRODUCTOS

# Un carrito por sesión de usuario: { session_id: { producto_id: cantidad } }
_carritos = {}


def _obtener_producto(producto_id):
    for producto in CATALOGO_PRODUCTOS:
        if producto["id"] == producto_id:
            return producto
    return None


def _validar_cantidad(cantidad):
    if isinstance(cantidad, bool):
        return False
    if not isinstance(cantidad, int):
        return False
    if cantidad <= 0:
        return False
    return True


def _validar_precio(precio):
    try:
        valor = Decimal(str(precio))
    except (InvalidOperation, ValueError, TypeError):
        return None
    if not valor.is_finite():
        return None
    if valor < 0:
        return None
    return valor


def agregar_producto(session_id, producto_id, cantidad=1):
    """Agrega un producto al carrito de la sesión. Suma cantidad si ya existe."""
    if not _validar_cantidad(cantidad):
        return {"ok": False, "mensaje": "Cantidad inválida."}
    producto = _obtener_producto(producto_id)
    if producto is None:
        return {"ok": False, "mensaje": "Producto no encontrado."}
    precio = _validar_precio(producto["precio"])
    if precio is None:
        return {"ok": False, "mensaje": "Precio inválido."}
    carrito = _carritos.setdefault(session_id, {})
    carrito[producto_id] = carrito.get(producto_id, 0) + cantidad
    return {"ok": True, "mensaje": "Producto agregado al carrito."}


def obtener_carrito(session_id):
    """Devuelve la lista de ítems del carrito con datos del catálogo."""
    carrito = _carritos.get(session_id, {})
    items = []
    for producto_id, cantidad in carrito.items():
        producto = _obtener_producto(producto_id)
        if producto is None:
            continue
        precio = _validar_precio(producto["precio"])
        if precio is None:
            continue
        subtotal = precio * cantidad
        items.append({
            "id": producto_id,
            "nombre": producto["nombre"],
            "precio_unitario": precio,
            "cantidad": cantidad,
            "subtotal": subtotal,
            "imagen": producto.get("imagen"),
        })
    return items


def modificar_cantidad(session_id, producto_id, cantidad):
    """Cambia la cantidad de un ítem existente. Rechaza si no está en el carrito."""
    if not _validar_cantidad(cantidad):
        return {"ok": False, "mensaje": "Cantidad inválida."}
    carrito = _carritos.get(session_id)
    if not carrito or producto_id not in carrito:
        return {"ok": False, "mensaje": "El producto no está en el carrito."}
    producto = _obtener_producto(producto_id)
    if producto is None:
        return {"ok": False, "mensaje": "Producto no encontrado."}
    carrito[producto_id] = cantidad
    return {"ok": True}


def eliminar_producto(session_id, producto_id):
    """Quita completamente un producto del carrito."""
    carrito = _carritos.get(session_id)
    if not carrito or producto_id not in carrito:
        return {"ok": False, "mensaje": "El producto no está en el carrito."}
    del carrito[producto_id]
    return {"ok": True}


def obtener_resumen(session_id):
    """Devuelve ítems, total y contador de unidades derivados del mismo estado."""
    items = obtener_carrito(session_id)
    total = sum((item["subtotal"] for item in items), Decimal("0"))
    contador = sum((item["cantidad"] for item in items), 0)
    return {
        "items": items,
        "total": total,
        "contador_unidades": contador,
        "cantidad_productos": len(items),
    }


def vaciar_carrito(session_id):
    _carritos.pop(session_id, None)
    return {"ok": True}
