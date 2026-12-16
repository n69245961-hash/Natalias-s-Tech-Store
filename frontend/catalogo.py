# Modifica los datos manualmente: nombre, categoría, descripción, precio e imagen.
# Los precios se expresan en colones costarricenses (CRC).
# Cómo editar cada campo:
# - "precio": número sin ₡, puntos ni comas (ej.: 24900.00). Si hay oferta, pon el
#   precio anterior en "precio_anterior" y el % en "descuento"; si no, deja ambos en None.
# - "destacado": True muestra el producto en el carrusel de Destacados; False lo oculta ahí.
# - "imagen": ruta relativa dentro de assets/ (ej. "images/laptop.jpg").
#   Acepta archivos .jpg, .png o .jpeg en assets/images/; debe coincidir
#   exactamente con el archivo colocado (nombre y extensión). Si el archivo
#   falta o se renombra sin cambiar esta ruta, se muestra el icono de respaldo.
# Cómo colocar las fotos manualmente:
# - Guarda cada foto como archivo .jpg, .png o .jpeg en assets/images/ con el
#   nombre exacto indicado en "imagen" de cada producto.
# - Para reemplazar una foto, conserva el mismo nombre y extensión, o actualiza
#   también el valor de "imagen" del producto correspondiente.
# - Cada producto tiene una ruta única y descriptiva; no reutilices una misma
#   foto genérica para productos distintos (por ejemplo, los distintos monitores,
#   el soporte para monitor, la silla o la base refrigeradora).
# - Varios archivos actuales de assets/images/ son copias duplicadas de una misma
#   imagen genérica (laptop.jpg, monitor.jpg, hub.jpg, monitor-stand.jpg,
#   headphones.jpg, mouse.jpg, webcam.jpg, speaker.jpg, ssd.jpg, etc.). No deben
#   usarse como foto final: coloca o reemplaza el archivo con el nombre nuevo
#   indicado en cada producto. laptop.jpg se conserva para el banner principal.
CATALOGO_PRODUCTOS = [
    {
        "id": "laptop-nova-14",
        "nombre": "Laptop Nova 14",
        "categoria": "Computadoras",
        "descripcion": "Portátil ligera para trabajar, estudiar y crear.",
        "caracteristicas": ["Procesador Intel Core i5", "16 GB de memoria RAM", "512 GB de almacenamiento SSD", "Pantalla Full HD de 14 pulgadas"],
        "precio": 449900.00,
        "precio_anterior": 499900.00,
        "descuento": 10,
        "etiqueta": "Oferta",
        "destacado": True,
        # Imagen específica: laptop portátil ligera Nova 14 de 14" Full HD (Intel Core i5, 16 GB RAM, SSD de 512 GB). No es la foto del banner.
        "imagen": "images/laptop_nova_14.jpg",
    },
    {
        "id": "audifonos-pulse-pro",
        "nombre": "Audífonos Pulse Pro",
        "categoria": "Audio",
        "descripcion": "Audio envolvente y cancelación de ruido.",
        "caracteristicas": ["Bluetooth inalámbrico", "Cancelación activa de ruido", "Hasta 30 horas de batería", "Micrófono integrado"],
        "precio": 74900.00,
        "precio_anterior": 89900.00,
        "descuento": 17,
        "etiqueta": "Popular",
        "destacado": True,
        # Imagen específica: audífonos inalámbricos Pulse Pro con cancelación activa de ruido, hasta 30 h de batería y micrófono integrado.
        "imagen": "images/audifonos_pulse_pro_anc.jpg",
    },
    {
        "id": "monitor-vision-27",
        "nombre": "Monitor Vision 27",
        "categoria": "Monitores",
        "descripcion": "Pantalla amplia para productividad y entretenimiento.",
        "caracteristicas": ["Pantalla IPS de 27 pulgadas", "Resolución Full HD", "Frecuencia de 75 Hz", "Entradas HDMI y DisplayPort"],
        "precio": 164900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": True,
        # Imagen específica: monitor Vision de 27" con pantalla IPS Full HD de 75 Hz y entradas HDMI/DisplayPort.
        "imagen": "images/monitor_vision_27_ips_75hz.jpg",
    },
    {
        "id": "teclado-studio",
        "nombre": "Teclado Studio",
        "categoria": "Accesorios",
        "descripcion": "Teclado compacto con escritura cómoda.",
        "caracteristicas": ["Diseño compacto", "Teclas silenciosas", "Conexión USB", "Compatible con Windows y macOS"],
        "precio": 44900.00,
        "precio_anterior": 49900.00,
        "descuento": 10,
        "etiqueta": None,
        "destacado": True,
        # Imagen específica: teclado Studio compacto de teclas silenciosas con conexión USB (Windows y macOS).
        "imagen": "images/teclado_studio_compacto_usb.jpg",
    },
    {
        "id": "mouse-precision",
        "nombre": "Mouse Precision",
        "categoria": "Accesorios",
        "descripcion": "Mouse ergonómico con control preciso.",
        "caracteristicas": ["Diseño ergonómico", "Sensor óptico de alta precisión", "6 botones configurables", "Conexión inalámbrica"],
        "precio": 29900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Nuevo",
        "destacado": True,
        # Imagen específica: mouse Precision ergonómico e inalámbrico con sensor óptico de alta precisión y 6 botones configurables.
        "imagen": "images/mouse_precision_inalambrico.jpg",
    },
    {
        "id": "camara-web-hd",
        "nombre": "Cámara Web HD",
        "categoria": "Accesorios",
        "descripcion": "Videollamadas claras con imagen nítida.",
        "caracteristicas": ["Resolución 1080p", "Micrófono incorporado", "Autoenfoque", "Conexión USB Plug & Play"],
        "precio": 39900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": True,
        # Imagen específica: cámara web HD con resolución 1080p, autoenfoque, micrófono incorporado y conexión USB.
        "imagen": "images/camara_web_hd_1080p.jpg",
    },
    {
        "id": "altavoz-mini",
        "nombre": "Altavoz Mini",
        "categoria": "Audio",
        "descripcion": "Altavoz portátil con sonido potente.",
        "caracteristicas": ["Bluetooth 5.0", "Sonido estéreo", "Hasta 12 horas de reproducción", "Diseño portátil"],
        "precio": 34900.00,
        "precio_anterior": 39900.00,
        "descuento": 13,
        "etiqueta": "Oferta",
        "destacado": False,
        # Imagen específica: altavoz Mini portátil con Bluetooth 5.0, sonido estéreo y hasta 12 horas de reproducción.
        "imagen": "images/altavoz_mini_bluetooth.jpg",
    },
    {
        "id": "disco-solido-pro",
        "nombre": "Disco Sólido Pro",
        "categoria": "Computadoras",
        "descripcion": "Almacenamiento rápido de 1 TB.",
        "caracteristicas": ["Capacidad de 1 TB", "Interfaz SATA III", "Lecturas de hasta 550 MB/s", "Formato de 2.5 pulgadas"],
        "precio": 59900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        # Imagen específica: disco sólido Pro SSD de 1 TB, formato 2.5", interfaz SATA III y hasta 550 MB/s.
        "imagen": "images/disco_solido_pro_1tb.jpg",
    },
    {
        "id": "soporte-monitor",
        "nombre": "Soporte para Monitor",
        "categoria": "Monitores",
        "descripcion": "Eleva y organiza el monitor de tu escritorio.",
        "caracteristicas": ["Altura ajustable", "Base estable", "Compatible con VESA", "Organizador integrado de cables"],
        "precio": 24900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        # Imagen específica: soporte para monitor con altura ajustable, base estable, compatibilidad VESA y organizador de cables.
        "imagen": "images/soporte_monitor_ajustable.jpg",
    },
    {
        "id": "hub-usb",
        "nombre": "Hub USB",
        "categoria": "Accesorios",
        "descripcion": "Amplía las conexiones de tu computadora.",
        "caracteristicas": ["4 puertos USB", "Conexión USB-C", "Compatibilidad Plug & Play", "Carcasa compacta"],
        "precio": 19900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        # Imagen específica: hub USB con 4 puertos y conexión USB-C, carcasa compacta y Plug & Play.
        "imagen": "images/hub_usb_c_4_puertos.jpg",
    },
    {
        "id": "computadora-escritorio-pulsar",
        "nombre": "Computadora de Escritorio Pulsar",
        "categoria": "Computadoras",
        "descripcion": "Escritorio potente para trabajar, estudiar y jugar sin esperas.",
        "caracteristicas": ["Procesador Intel Core i5 de última generación", "16 GB de memoria RAM", "Almacenamiento SSD de 512 GB", "Tarjeta gráfica dedicada de 6 GB"],
        "precio": 399900.00,
        "precio_anterior": 449900.00,
        "descuento": 11,
        "etiqueta": "Oferta",
        "destacado": False,
        # Imagen específica: computadora de escritorio Pulsar (torre PC) con Intel Core i5, 16 GB RAM, SSD de 512 GB y tarjeta gráfica dedicada de 6 GB.
        "imagen": "images/computadora_escritorio_pulsar_gamer.jpg",
    },
    {
        "id": "memoria-ram-16gb",
        "nombre": "Memoria RAM 16 GB DDR4",
        "categoria": "Computadoras",
        "descripcion": "Más velocidad para varios programas a la vez y juegos más fluidos.",
        "caracteristicas": ["Capacidad de 16 GB en un solo módulo", "Tecnología DDR4 a 3200 MHz", "Ideal para mejorar una PC actual", "Instalación sencilla en la ranura DIMM"],
        "precio": 24900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        # Imagen específica: módulo de memoria RAM de 16 GB DDR4 a 3200 MHz para ranura DIMM.
        "imagen": "images/memoria_ram_16gb_ddr4.jpg",
    },
    {
        "id": "auriculares-buds-go",
        "nombre": "Auriculares Buds Go",
        "categoria": "Audio",
        "descripcion": "Audífonos pequeños e inalámbricos para música y llamadas todo el día.",
        "caracteristicas": ["Bluetooth con estuche de carga", "Hasta 24 horas con el estuche", "Resistencia al agua IPX4", "Micrófono para llamadas claras"],
        "precio": 29900.00,
        "precio_anterior": 39900.00,
        "descuento": 25,
        "etiqueta": "Oferta",
        "destacado": False,
        # Imagen específica: auriculares inalámbricos Buds Go (tipo earbuds) con estuche de carga, hasta 24 h, IPX4 y micrófono.
        "imagen": "images/auriculares_buds_go_estuche_carga.jpg",
    },
    {
        "id": "barra-sonido-cinema",
        "nombre": "Barra de Sonido Cinema 2.1",
        "categoria": "Audio",
        "descripcion": "Sonido de cine en casa con graves potentes para películas y música.",
        "caracteristicas": ["Barra de sonido con subwoofer inalámbrico", "Potencia total de 120 W", "Entrada HDMI ARC y Bluetooth", "Modos de sonido para cine y música"],
        "precio": 89900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": True,
        # Imagen específica: barra de sonido Cinema 2.1 con subwoofer inalámbrico, 120 W, HDMI ARC/Bluetooth y modos cine/música.
        "imagen": "images/barra_sonido_cinema_2_1.jpg",
    },
    {
        "id": "monitor-gamer-24",
        "nombre": "Monitor Gamer 24 Pulgadas",
        "categoria": "Monitores",
        "descripcion": "Imagen rápida y fluida de 165 Hz para juegos y trabajo diario.",
        "caracteristicas": ["Pantalla de 24 pulgadas Full HD", "Frecuencia de 165 Hz", "Panel VA con respuesta de 1 ms", "Entradas HDMI y DisplayPort"],
        "precio": 119900.00,
        "precio_anterior": 139900.00,
        "descuento": 14,
        "etiqueta": "Oferta",
        "destacado": True,
        # Imagen específica: monitor gamer de 24" Full HD con panel VA de 165 Hz, respuesta de 1 ms y entradas HDMI/DisplayPort.
        "imagen": "images/monitor_gamer_24_165hz.jpg",
    },
    {
        "id": "monitor-ultrawide-29",
        "nombre": "Monitor UltraWide 29 Pulgadas",
        "categoria": "Monitores",
        "descripcion": "Pantalla panorámica ancha para trabajar con varias ventanas a la vez.",
        "caracteristicas": ["Pantalla UltraWide de 29 pulgadas", "Relación de aspecto 21:9", "Resolución Full HD de 2560 × 1080", "Entradas HDMI y USB-C"],
        "precio": 149900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        # Imagen específica: monitor UltraWide de 29" con relación 21:9, resolución 2560 × 1080 y entradas HDMI/USB-C.
        "imagen": "images/monitor_ultrawide_29_21_9.jpg",
    },
    {
        "id": "mouse-pad-xl",
        "nombre": "Mouse Pad XL Gamer",
        "categoria": "Accesorios",
        "descripcion": "Superficie amplia y suave para mover el mouse con precisión y comodidad.",
        "caracteristicas": ["Tamaño XL de 90 × 40 cm", "Superficie de tela de baja fricción", "Base de goma antideslizante", "Bordes cosidos contra desgaste"],
        "precio": 14900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        # Imagen específica: mouse pad XL Gamer de 90 × 40 cm, tela de baja fricción, base antideslizante y bordes cosidos.
        "imagen": "images/mouse_pad_xl_gamer_90x40.jpg",
    },
    {
        "id": "silla-gamer-ergonomica",
        "nombre": "Silla Gamer Ergonómica",
        "categoria": "Accesorios",
        "descripcion": "Silla cómoda y reclinable para largas sesiones de estudio, trabajo y juego.",
        "caracteristicas": ["Respaldo reclinable hasta 180°", "Apoyabrazos ajustables", "Cojines de apoyo lumbar y cervical", "Base con ruedas y cilindro de gas Clase 4"],
        "precio": 129900.00,
        "precio_anterior": 149900.00,
        "descuento": 13,
        "etiqueta": None,
        "destacado": False,
        # Imagen específica: silla gamer ergonómica reclinable hasta 180°, apoyabrazos ajustables, cojines lumbar/cervical y base con ruedas.
        "imagen": "images/silla_gamer_ergonomica_reclinable.jpg",
    },
    # --- Productos agregados (ampliación del catálogo) ---
    # Cómo editar cada campo manualmente:
    # - "precio": número sin ₡, puntos ni comas (ej.: 849900.00). Los precios están en colones costarricenses (CRC).
    # - "precio_anterior" y "descuento": pon valores solo si hay oferta; si no, deja ambos en None.
    # - "etiqueta": texto de la etiqueta (ej. "Oferta", "Nuevo") o None si no aplica.
    # - "destacado": True muestra el producto en el carrusel de Destacados; False lo oculta ahí.
    #   Se recomienda dejar False en los productos nuevos para no sobrecargar el carrusel.
    # - "imagen": ruta relativa dentro de assets/ (ej. "images/laptop_gamer_aether_15.jpg").
    #   Acepta archivos .jpg, .png o .jpeg en assets/images/; si falta el archivo,
    #   se muestra el icono de respaldo.
    {
        "id": "laptop-gamer-aether-15",
        "nombre": "Laptop Gamer Aether 15",
        "categoria": "Computadoras",
        "descripcion": "Portátil para juegos y edición con tarjeta gráfica dedicada y pantalla de alta frecuencia.",
        "caracteristicas": ["Procesador Intel Core i7", "16 GB de memoria RAM", "1 TB de almacenamiento SSD", "Tarjeta gráfica NVIDIA RTX 4050 de 6 GB", "Pantalla Full HD de 15.6 pulgadas con 144 Hz"],
        "precio": 849900.00,
        "precio_anterior": 949900.00,
        "descuento": 10,
        "etiqueta": "Oferta",
        "destacado": False,
        # Imagen específica: laptop gamer Aether 15 de 15.6" Full HD 144 Hz, Intel Core i7, 16 GB RAM, SSD 1 TB y NVIDIA RTX 4050 de 6 GB.
        "imagen": "images/laptop_gamer_aether_15_rtx_4050.jpg",
    },
    {
        "id": "mini-pc-oficina-compacta",
        "nombre": "Mini PC Oficina Compacta",
        "categoria": "Computadoras",
        "descripcion": "Computadora de escritorio pequeña y eficiente para tareas de oficina, estudio y navegación.",
        "caracteristicas": ["Procesador Intel Core i3", "8 GB de memoria RAM", "256 GB de almacenamiento SSD", "Conexión Wi-Fi y Bluetooth", "Puerto HDMI para monitores externos"],
        "precio": 199900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        # Imagen específica: mini PC de oficina compacta con Intel Core i3, 8 GB RAM, SSD de 256 GB, Wi-Fi/Bluetooth y salida HDMI.
        "imagen": "images/mini_pc_oficina_compacta_i3.jpg",
    },
    {
        "id": "audifonos-over-ear-inalambricos",
        "nombre": "Auriculares Over-Ear Inalámbricos",
        "categoria": "Audio",
        "descripcion": "Sonido envolvente con cancelación activa de ruido para música, trabajo y estudio.",
        "caracteristicas": ["Bluetooth 5.3", "Cancelación activa de ruido", "Hasta 40 horas de batería", "Diadema acolchada y plegable", "Micrófono integrado para llamadas"],
        "precio": 64900.00,
        "precio_anterior": 79900.00,
        "descuento": 19,
        "etiqueta": "Oferta",
        "destacado": False,
        # Imagen específica: auriculares over-ear inalámbricos con Bluetooth 5.3, cancelación activa de ruido, hasta 40 h y diadema plegable.
        "imagen": "images/auriculares_over_ear_inalambricos_anc.jpg",
    },
    {
        "id": "microfono-usb-condensador",
        "nombre": "Micrófono USB Condensador",
        "categoria": "Audio",
        "descripcion": "Micrófono de estudio para grabar podcasts, voces y stream con claridad profesional.",
        "caracteristicas": ["Cápsula de condensador de 16 mm", "Conexión USB Plug & Play", "Patrón cardioide para reducir ruido de fondo", "Soporte de escritorio incluido", "Compatible con Windows y macOS"],
        "precio": 44900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Nuevo",
        "destacado": False,
        # Imagen específica: micrófono USB condensador de estudio con cápsula de 16 mm, patrón cardioide y soporte de escritorio.
        "imagen": "images/microfono_usb_condensador_estudio.jpg",
    },
    {
        "id": "monitor-curvo-32",
        "nombre": "Monitor Curvo 32 Pulgadas",
        "categoria": "Monitores",
        "descripcion": "Pantalla curva inmersiva para trabajo, películas y juegos con colores vibrantes y marco delgado.",
        "caracteristicas": ["Pantalla curva de 32 pulgadas", "Resolución Full HD", "Frecuencia de 75 Hz", "Entradas HDMI y DisplayPort", "Marco delgado sin bordes en tres lados"],
        "precio": 189900.00,
        "precio_anterior": 219900.00,
        "descuento": 14,
        "etiqueta": "Oferta",
        "destacado": False,
        # Imagen específica: monitor curvo de 32" Full HD a 75 Hz con marco delgado en tres lados y entradas HDMI/DisplayPort.
        "imagen": "images/monitor_curvo_32_75hz.jpg",
    },
    {
        "id": "monitor-4k-27",
        "nombre": "Monitor 4K 27 Pulgadas",
        "categoria": "Monitores",
        "descripcion": "Pantalla de alta definición para diseño, edición de video y productividad profesional.",
        "caracteristicas": ["Pantalla IPS de 27 pulgadas", "Resolución 4K UHD (3840 × 2160)", "Frecuencia de 60 Hz", "Entradas HDMI y DisplayPort", "Soporte ergonómico ajustable en altura"],
        "precio": 229900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        # Imagen específica: monitor 4K UHD de 27" (3840 × 2160), panel IPS a 60 Hz, soporte ajustable en altura y HDMI/DisplayPort.
        "imagen": "images/monitor_4k_27_uhd.jpg",
    },
    {
        "id": "base-refrigeradora-laptop",
        "nombre": "Base Refrigeradora para Laptop",
        "categoria": "Accesorios",
        "descripcion": "Base con ventiladores que mantiene tu laptop fresca durante sesiones largas de trabajo o juego.",
        "caracteristicas": ["Cuatro ventiladores silenciosos", "Altura ajustable en cinco niveles", "Puertos USB integrados", "Base antideslizante", "Compatible con laptops de hasta 17 pulgadas"],
        "precio": 17900.00,
        "precio_anterior": 22900.00,
        "descuento": 22,
        "etiqueta": "Oferta",
        "destacado": False,
        # Imagen: colocar foto real en assets/images/base_refrigeradora_laptop.jpg
        "imagen": "images/base_refrigeradora_laptop.jpg",
    },
    {
        "id": "cargador-usb-c-65w",
        "nombre": "Cargador USB-C 65W",
        "categoria": "Accesorios",
        "descripcion": "Cargador rápido y compacto para laptops, tablets y teléfonos con puerto USB-C.",
        "caracteristicas": ["Potencia de 65 W de carga rápida", "Puerto USB-C con Power Delivery", "Cable desmontable de 1.5 metros", "Protección contra sobrecalentamiento", "Compacto y ligero para viajar"],
        "precio": 24900.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        # Imagen: colocar foto real en assets/images/cargador_usb_c_65w.jpg
        "imagen": "images/cargador_usb_c_65w.jpg",
    },
]
