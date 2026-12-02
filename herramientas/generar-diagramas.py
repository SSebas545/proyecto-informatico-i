#!/usr/bin/env python3
"""Genera los diagramas finales del proyecto en PNG.

Reemplaza a draw.io: la fuente es este script y el resultado son PNG sueltos
en documentacion/diagramas/. No hace falta ninguna libreria grafica externa,
solo matplotlib (ya instalado en la maquina de desarrollo).

Uso:
    python3 herramientas/generar-diagramas.py            # todos
    python3 herramientas/generar-diagramas.py modelo-er  # uno solo

Los nombres de tablas y columnas salen de server/database.js. Si cambia el
esquema, hay que actualizar `TABLAS` aca y volver a correr el script.
"""

import os
import sys

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

# ---------------------------------------------------------------------------
# Paleta y constantes
# ---------------------------------------------------------------------------

AZUL = "#1f3a5f"
AZUL_CLARO = "#e8eef5"
GRIS = "#f5f5f5"
GRIS_BORDE = "#9aa5b1"
NEGRO = "#1a1a1a"
ROJO = "#a4262c"
VERDE = "#1e6b3a"
AMARILLO = "#8a6d00"

SALIDA = os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "documentacion", "diagramas")
)

DPI = 160


def preparar_lienzo(ancho, alto, titulo):
    """Devuelve (fig, ax) con ejes 0..ancho x 0..alto, sin marcos."""
    fig, ax = plt.subplots(figsize=(ancho, alto))
    ax.set_xlim(0, ancho)
    ax.set_ylim(0, alto)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor("white")
    ax.set_title(titulo, fontsize=15, fontweight="bold", color=AZUL, pad=14)
    return fig, ax


def guardar(fig, nombre):
    os.makedirs(SALIDA, exist_ok=True)
    ruta = os.path.join(SALIDA, nombre)
    fig.savefig(ruta, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  {ruta}")


# ---------------------------------------------------------------------------
# Piezas compartidas
# ---------------------------------------------------------------------------


def entidad(ax, x, y, ancho, titulo, filas, alto_fila=0.30, alto_cab=0.42):
    """Dibuja una tabla del modelo relacional.

    `filas` es una lista de (marca, columna) donde marca es 'PK', 'FK', 'U' o ''.
    Devuelve (x, y, ancho, alto) para poder calcular anclajes.
    """
    alto = alto_cab + alto_fila * len(filas) + 0.06

    ax.add_patch(
        Rectangle((x, y), ancho, alto, facecolor="white", edgecolor=NEGRO, lw=1.1, zorder=2)
    )
    ax.add_patch(
        Rectangle(
            (x, y + alto - alto_cab),
            ancho,
            alto_cab,
            facecolor=AZUL,
            edgecolor=NEGRO,
            lw=1.1,
            zorder=3,
        )
    )
    ax.text(
        x + ancho / 2,
        y + alto - alto_cab / 2,
        titulo,
        ha="center",
        va="center",
        color="white",
        fontsize=11,
        fontweight="bold",
        zorder=4,
    )

    for i, (marca, columna) in enumerate(filas):
        yy = y + alto - alto_cab - (i + 0.5) * alto_fila
        if marca == "PK":
            color = ROJO
        elif marca == "FK":
            color = AMARILLO
        elif marca == "U":
            color = VERDE
        else:
            color = NEGRO
        ax.text(
            x + 0.08,
            yy,
            marca,
            ha="left",
            va="center",
            fontsize=7.5,
            color=color,
            fontweight="bold",
            zorder=4,
        )
        ax.text(x + 0.48, yy, columna, ha="left", va="center", fontsize=8.5, zorder=4)

    return (x, y, ancho, alto)


def relacion(ax, p1, p2, etiqueta, rad=0.0, color=NEGRO):
    """Linea entre dos puntos con la cardinalidad escrita al costado."""
    ax.add_patch(
        FancyArrowPatch(
            p1,
            p2,
            arrowstyle="-",
            lw=1.4,
            color=color,
            connectionstyle=f"arc3,rad={rad}",
            zorder=1,
            shrinkA=1,
            shrinkB=1,
        )
    )
    mx = (p1[0] + p2[0]) / 2
    my = (p1[1] + p2[1]) / 2
    ax.text(
        mx,
        my + 0.14,
        etiqueta,
        ha="center",
        va="bottom",
        fontsize=8,
        color=color,
        bbox=dict(facecolor="white", edgecolor="none", pad=1.2),
        zorder=5,
    )


def caja(ax, x, y, w, h, texto, relleno=AZUL_CLARO, borde=AZUL, fs=9, bold=False):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.02,rounding_size=0.10",
            facecolor=relleno,
            edgecolor=borde,
            lw=1.2,
            zorder=2,
        )
    )
    ax.text(
        x + w / 2,
        y + h / 2,
        texto,
        ha="center",
        va="center",
        fontsize=fs,
        color=NEGRO,
        fontweight="bold" if bold else "normal",
        linespacing=1.45,
        zorder=3,
    )


def terminal(ax, x, y, w, h, texto):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.02,rounding_size=0.35",
            facecolor=GRIS,
            edgecolor=NEGRO,
            lw=1.2,
            zorder=2,
        )
    )
    ax.text(x + w / 2, y + h / 2, texto, ha="center", va="center", fontsize=9.5, zorder=3)


def rombo(ax, cx, cy, w, h, texto, fs=9):
    ax.add_patch(
        plt.Polygon(
            [(cx, cy + h / 2), (cx + w / 2, cy), (cx, cy - h / 2), (cx - w / 2, cy)],
            closed=True,
            facecolor="#fff8e1",
            edgecolor=AMARILLO,
            lw=1.3,
            zorder=2,
        )
    )
    ax.text(cx, cy, texto, ha="center", va="center", fontsize=fs, linespacing=1.35, zorder=3)


def flecha(ax, p1, p2, texto=None, rad=0.0, color=NEGRO, fs=8.5, dy=0.18, dx=0.0):
    """Flecha con punta. La etiqueta va corrida `dy`/`dx` para no pisar la linea."""
    ax.add_patch(
        FancyArrowPatch(
            p1,
            p2,
            arrowstyle="-|>",
            mutation_scale=12,
            lw=1.2,
            color=color,
            connectionstyle=f"arc3,rad={rad}",
            zorder=1,
            shrinkA=0,
            shrinkB=0,
        )
    )
    if texto:
        mx = (p1[0] + p2[0]) / 2 + dx
        my = (p1[1] + p2[1]) / 2 + dy
        ax.text(
            mx,
            my,
            texto,
            ha="center",
            va="center",
            fontsize=fs,
            color=color,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.2),
            zorder=5,
        )


def linea(ax, p1, p2, color=NEGRO, lw=1.2):
    """Segmento sin punta, para los ramales que se abren en abanico."""
    ax.add_patch(
        FancyArrowPatch(
            p1,
            p2,
            arrowstyle="-",
            lw=lw,
            color=color,
            zorder=1,
            shrinkA=0,
            shrinkB=0,
        )
    )


def leyenda(ax, x, y):
    """Explica las marcas del diagrama de entidad-relacion."""
    ax.text(x, y, "PK  clave primaria", fontsize=8, color=ROJO, fontweight="bold")
    ax.text(x, y - 0.22, "FK  clave foranea", fontsize=8, color=AMARILLO, fontweight="bold")
    ax.text(x, y - 0.44, "U   valor unico", fontsize=8, color=VERDE, fontweight="bold")


# ---------------------------------------------------------------------------
# 1. Modelo entidad-relacion (esquema relacional)
# ---------------------------------------------------------------------------

TABLAS = {
    "usuarios": [
        ("PK", "id"),
        ("", "nombre"),
        ("U", "email"),
        ("", "password"),
        ("", "rol"),
        ("", "creado_en"),
    ],
    "categorias": [("PK", "id"), ("U", "nombre")],
    "libros": [
        ("PK", "id"),
        ("", "titulo"),
        ("", "autor"),
        ("", "descripcion"),
        ("", "precio"),
        ("", "stock"),
        ("FK", "categoria_id"),
        ("", "creado_en"),
    ],
    "carritos": [("PK", "id"), ("FK", "usuario_id"), ("", "creado_en")],
    "carrito_items": [
        ("PK", "id"),
        ("FK", "carrito_id"),
        ("FK", "libro_id"),
        ("", "cantidad"),
        ("", "precio"),
    ],
    "pedidos": [
        ("PK", "id"),
        ("FK", "usuario_id"),
        ("", "total"),
        ("", "estado"),
        ("", "creado_en"),
    ],
    "pedido_items": [
        ("PK", "id"),
        ("FK", "pedido_id"),
        ("FK", "libro_id"),
        ("", "cantidad"),
        ("", "precio"),
    ],
}


def diagrama_modelo_er():
    fig, ax = preparar_lienzo(12.4, 10.4, "Modelo entidad-relacion - Libreria Los Patismos")

    u = entidad(ax, 0.5, 7.3, 3.0, "usuarios", TABLAS["usuarios"])
    c = entidad(ax, 4.4, 7.7, 2.7, "carritos", TABLAS["carritos"])
    ci = entidad(ax, 8.7, 7.3, 3.0, "carrito_items", TABLAS["carrito_items"])
    l = entidad(ax, 4.4, 4.3, 3.0, "libros", TABLAS["libros"])
    cat = entidad(ax, 8.7, 4.7, 2.7, "categorias", TABLAS["categorias"])
    p = entidad(ax, 0.5, 1.3, 3.0, "pedidos", TABLAS["pedidos"])
    pi = entidad(ax, 4.4, 1.3, 3.0, "pedido_items", TABLAS["pedido_items"])

    # usuarios 1:N carritos
    relacion(ax, (u[0] + u[2], u[1] + u[3] - 0.5), (c[0], c[1] + c[3] - 0.5), "1 : N")
    # usuarios 1:N pedidos (linea vertical a la izquierda)
    relacion(ax, (u[0] + 1.5, u[1]), (p[0] + 1.5, p[1] + p[3]), "1 : N")
    # carritos 1:N carrito_items
    relacion(ax, (c[0] + c[2], c[1] + 1.0), (ci[0], ci[1] + 1.0), "1 : N")
    # carritos 1:1 con su lista de items, libros 1:N carrito_items
    relacion(ax, (ci[0] + 1.5, ci[1]), (l[0] + 2.0, l[1] + l[3]), "1 : N", rad=-0.12)
    # categorias 1:N libros
    relacion(ax, (cat[0], cat[1] + 0.7), (l[0] + l[2], l[1] + 0.7), "1 : N")
    # libros 1:N pedido_items
    relacion(ax, (l[0] + 1.5, l[1]), (pi[0] + 1.5, pi[1] + pi[3]), "1 : N")
    # pedidos 1:N pedido_items
    relacion(ax, (p[0] + p[2], p[1] + 1.0), (pi[0], pi[1] + 1.0), "1 : N")

    leyenda(ax, 0.5, 0.55)
    ax.text(
        5.9,
        0.30,
        "Las lineas marcan la clave foranea que une cada tabla con su dueña.",
        fontsize=8.5,
        color="#555555",
        ha="left",
    )

    guardar(fig, "modelo-er.png")


# ---------------------------------------------------------------------------
# 2. Flujo de compra
# ---------------------------------------------------------------------------


def diagrama_flujo_compra():
    fig, ax = preparar_lienzo(11.0, 15.5, "Flujo de compra (CU-06)")

    cx = 3.9  # centro de la columna principal

    terminal(ax, cx - 0.8, 14.55, 1.6, 0.55, "Inicio")
    caja(ax, cx - 1.6, 13.25, 3.2, 0.85, "El comprador agrega libros\nal carrito")
    caja(ax, cx - 1.6, 12.05, 3.2, 0.85, "Revisa el carrito y\najusta cantidades")
    caja(ax, cx - 1.6, 10.85, 3.2, 0.85, "Confirma la compra")
    caja(ax, cx - 1.6, 9.55, 3.2, 0.95, "La API valida la sesion (JWT)\ny el carrito no esta vacio")
    rombo(ax, cx, 8.05, 3.6, 1.35, "¿Hay stock de\ntodos los libros?")

    # Rama "no hay stock"
    caja(ax, 8.1, 7.75, 2.5, 0.9, "Responde 409:\n\"Sin stock\"")
    caja(ax, 8.1, 6.45, 2.5, 0.9, "No se descuenta\nnada")
    terminal(ax, 8.55, 5.55, 1.6, 0.55, "Fin")

    # Rama principal
    caja(
        ax,
        cx - 1.9,
        5.85,
        3.8,
        1.0,
        "Transaccion: crea el pedido\ny sus items, descuenta stock",
    )
    rombo(ax, cx, 4.55, 3.4, 1.2, "¿Fallo algun paso?")

    # Rama de error de la transaccion, a la derecha
    caja(ax, 8.1, 4.15, 2.5, 0.85, "Rollback:\ntodo vuelve atras")
    terminal(ax, 8.55, 3.25, 1.6, 0.55, "Fin")

    caja(ax, cx - 1.9, 2.95, 3.8, 0.8, "Commit y vaciar el carrito")
    caja(ax, cx - 1.9, 1.75, 3.8, 0.8, "Muestra \"Compra confirmada\"")
    terminal(ax, cx - 0.8, 0.85, 1.6, 0.55, "Fin")

    # Flechas
    flecha(ax, (cx, 14.55), (cx, 14.10))
    flecha(ax, (cx, 13.25), (cx, 12.90))
    flecha(ax, (cx, 12.05), (cx, 11.70))
    flecha(ax, (cx, 10.85), (cx, 10.50))
    flecha(ax, (cx, 9.55), (cx, 8.72))

    flecha(ax, (cx + 1.8, 8.05), (8.1, 8.20), "No", dy=0.22)
    flecha(ax, (9.35, 7.75), (9.35, 7.35))
    flecha(ax, (9.35, 6.45), (9.35, 6.10))

    flecha(ax, (cx, 7.37), (cx, 6.85), "Si", dx=0.28, dy=0.0)
    flecha(ax, (cx, 5.85), (cx, 5.15))
    flecha(ax, (cx + 1.7, 4.55), (8.1, 4.57), "Si", dy=0.22)
    flecha(ax, (9.35, 4.15), (9.35, 3.80))
    flecha(ax, (cx, 3.95), (cx, 3.75), "No", dx=0.30, dy=0.0)
    flecha(ax, (cx, 2.95), (cx, 2.55))
    flecha(ax, (cx, 1.75), (cx, 1.40))

    ax.text(
        6.05,
        2.30,
        "La transaccion es lo que evita un pedido a medias:\n"
        "o se descuenta el stock y se guarda el pedido,\n"
        "o no pasa nada.",
        fontsize=8.5,
        color="#555555",
        ha="left",
        va="center",
        linespacing=1.5,
    )

    guardar(fig, "flujo-compra.png")


# ---------------------------------------------------------------------------
# 3. Flujo de gestion del gerente
# ---------------------------------------------------------------------------


def diagrama_flujo_gestion():
    fig, ax = preparar_lienzo(12.4, 12.6, "Flujo de gestion del gerente (CU-10 a CU-16)")

    cx = 5.4

    terminal(ax, cx - 0.9, 11.85, 1.8, 0.55, "Inicio")
    caja(ax, cx - 2.0, 10.65, 4.0, 0.8, "El gerente inicia sesion\n(admin@libreria.com)")
    caja(ax, cx - 2.0, 9.45, 4.0, 0.8, "La API verifica el rol\nen el token (JWT)")
    rombo(ax, cx, 8.15, 3.4, 1.25, "¿El rol es gerente?")

    caja(ax, 9.3, 7.85, 2.6, 0.9, "Panel bloqueado:\n\"Necesita sesion de gerente\"")
    terminal(ax, 9.8, 6.95, 1.6, 0.55, "Fin")

    caja(ax, cx - 2.2, 6.55, 4.4, 0.85, "Panel: indicadores, alertas\ne inventario")
    caja(ax, cx - 2.2, 5.25, 4.4, 0.85, "Elige que quiere hacer")

    # Cuatro acciones
    acciones = [
        (0.35, "Cambiar stock", "PATCH /api/libros/:id/stock"),
        (3.30, "Alta de libro", "POST /api/libros"),
        (6.25, "Alta de categoria", "POST /api/categorias"),
        (9.20, "Cambiar rol", "PATCH /api/usuarios/:id/rol"),
    ]
    for x, titulo, ruta in acciones:
        caja(ax, x, 3.55, 2.65, 0.95, f"{titulo}\n{ruta}", fs=8)

    # Validaciones
    validaciones = [
        (0.35, "Stock entero,\nno negativo"),
        (3.30, "Titulo, autor, precio\ny categoria validos"),
        (6.25, "Nombre no\nrepetido"),
        (9.20, "No se puede quitar\nel ultimo gerente"),
    ]
    for x, texto in validaciones:
        caja(ax, x, 2.25, 2.65, 0.95, texto, relleno="#fff8e1", borde=AMARILLO, fs=8)

    caja(ax, cx - 2.2, 0.95, 4.4, 0.85, "La tabla se refresca con el dato nuevo")
    terminal(ax, cx - 0.9, 0.15, 1.8, 0.55, "Fin")

    flecha(ax, (cx, 11.85), (cx, 11.45))
    flecha(ax, (cx, 10.65), (cx, 10.25))
    flecha(ax, (cx, 9.45), (cx, 8.78))
    flecha(ax, (cx + 1.7, 8.15), (9.3, 8.30), "No", dy=0.22)
    flecha(ax, (10.6, 7.85), (10.6, 7.50))
    flecha(ax, (cx, 7.52), (cx, 7.40), "Si", dx=0.28, dy=0.0)
    flecha(ax, (cx, 6.55), (cx, 6.10))

    # Abanico de acciones: un tramo comun y un ramal a cada caja.
    y_bus = 4.95
    flecha(ax, (cx, 5.25), (cx, y_bus))
    linea(ax, (1.675, y_bus), (10.525, y_bus))
    for x, _, _ in acciones:
        flecha(ax, (x + 1.325, y_bus), (x + 1.325, 4.50))

    for x, _, _ in acciones:
        flecha(ax, (x + 1.325, 3.55), (x + 1.325, 3.20))

    # Las cuatro validaciones vuelven a un mismo punto: la tabla refrescada.
    y_bus2 = 2.02
    for x, _, _ in acciones:
        linea(ax, (x + 1.325, 2.25), (x + 1.325, y_bus2))
    linea(ax, (1.675, y_bus2), (10.525, y_bus2))
    flecha(ax, (cx, y_bus2), (cx, 1.80))

    ax.set_ylim(-0.55, 12.6)
    ax.text(
        0.35,
        -0.15,
        "Cada accion es una ruta de la API: valida, escribe en MariaDB y devuelve el dato actualizado.",
        fontsize=8.5,
        color="#555555",
        ha="left",
        va="center",
    )

    guardar(fig, "flujo-gestion.png")


# ---------------------------------------------------------------------------
# 4. Arquitectura
# ---------------------------------------------------------------------------


def diagrama_arquitectura():
    fig, ax = preparar_lienzo(14.0, 9.6, "Arquitectura del sistema")

    # Navegador
    caja(ax, 0.4, 5.3, 3.2, 3.0, "", relleno=GRIS, borde=GRIS_BORDE)
    ax.text(2.0, 7.95, "Navegador", ha="center", fontsize=11, fontweight="bold", color=AZUL)
    ax.text(
        2.0,
        6.7,
        "index.html  (tienda)\nadmin.html  (panel)\n\nHTML5 + CSS3\nJavaScript (modulos ES)\n\nfetch() con el token",
        ha="center",
        va="center",
        fontsize=8.5,
        linespacing=1.5,
    )

    # Servidor
    caja(ax, 5.2, 3.4, 3.9, 4.9, "", relleno=AZUL_CLARO, borde=AZUL)
    ax.text(7.15, 7.95, "Servidor Node.js", ha="center", fontsize=11, fontweight="bold", color=AZUL)
    ax.text(
        7.15,
        6.0,
        "Express 5\n\n"
        "express.static  →  frontend/\n"
        "21 rutas + 3 routers\n"
        "JWT + bcrypt (sesion y claves)\n"
        "mysql2 (pool de conexiones)",
        ha="center",
        va="center",
        fontsize=8.5,
        linespacing=1.6,
    )

    # Base de datos
    caja(ax, 10.8, 3.4, 2.9, 4.9, "", relleno="#eef7f0", borde=VERDE)
    ax.text(12.25, 7.95, "MariaDB", ha="center", fontsize=11, fontweight="bold", color=VERDE)
    ax.text(
        12.25,
        5.6,
        "libreria_db\n\nusuarios\ncategorias\nlibros\ncarritos\ncarrito_items\npedidos\npedido_items",
        ha="center",
        va="center",
        fontsize=8.5,
        linespacing=1.45,
    )

    # Flechas entre capas: ida arriba, vuelta abajo
    flecha(ax, (3.6, 7.05), (5.2, 7.05), "HTTP + JSON", dy=0.28)
    flecha(ax, (5.2, 6.05), (3.6, 6.05), "respuesta", dy=-0.28)
    flecha(ax, (9.1, 7.05), (10.8, 7.05), "SQL", dy=0.28)
    flecha(ax, (10.8, 6.05), (9.1, 6.05), "filas", dy=-0.28)

    # Comandos
    caja(ax, 0.4, 1.3, 3.2, 1.5, "npm start\n\nlevanta API + pagina\nen el puerto 3000", relleno="white", fs=8.5)
    caja(ax, 5.2, 1.3, 3.9, 1.5, "npm run seed\n\ndeja el catalogo de ejemplo\n(sin duplicar si se repite)", relleno="white", fs=8.5)
    caja(ax, 10.8, 1.3, 2.9, 1.5, "systemctl start\nmariadb\n\nmotor de base de datos", relleno="white", fs=8.5)

    ax.text(
        0.4,
        0.45,
        "Todo corre en la misma maquina: no hay servidores externos ni servicios pagos.",
        fontsize=9,
        color="#555555",
        ha="left",
    )

    guardar(fig, "arquitectura.png")


# ---------------------------------------------------------------------------

DIAGRAMAS = {
    "modelo-er": diagrama_modelo_er,
    "flujo-compra": diagrama_flujo_compra,
    "flujo-gestion": diagrama_flujo_gestion,
    "arquitectura": diagrama_arquitectura,
}


def main():
    pedidos = sys.argv[1:] or list(DIAGRAMAS)
    desconocidos = [p for p in pedidos if p not in DIAGRAMAS]
    if desconocidos:
        print(f"No existe ese diagrama: {', '.join(desconocidos)}")
        print(f"Disponibles: {', '.join(DIAGRAMAS)}")
        return 1

    print(f"Generando en {SALIDA}")
    for nombre in pedidos:
        DIAGRAMAS[nombre]()
    return 0


if __name__ == "__main__":
    sys.exit(main())
