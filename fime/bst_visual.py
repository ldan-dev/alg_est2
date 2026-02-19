"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 15/02/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: Algoritmos y Estructuras de Datos 2
DESCRIPTION: Visualizador interactivo de Árbol Binario de Búsqueda (BST) con Flet.
             Permite insertar, eliminar, buscar y recorrer (InOrder, PreOrder, PostOrder)
             con animaciones paso a paso.
"""

import flet as ft
import flet.canvas as cv
import asyncio
from collections import deque


# ======================== CONSTANTES ========================

NODE_RADIUS = 24
LEVEL_HEIGHT = 80
ANIMATION_DELAY = 0.5


class Colores:
    """Paleta de colores para la visualización."""
    NODO       = "#1565C0"   # Azul - nodo por defecto
    VISITANDO  = "#FF6F00"   # Naranja - nodo siendo visitado
    ENCONTRADO = "#2E7D32"   # Verde - nodo encontrado / completado
    ELIMINADO  = "#C62828"   # Rojo - nodo a eliminar
    INSERTADO  = "#7B1FA2"   # Púrpura - nodo recién insertado
    BFS        = "#00ACC1"   # Cyan - recorrido en anchura
    ARISTA     = "#546E7A"   # Gris azulado - aristas
    FONDO      = "#1E1E2E"   # Fondo de la app
    CANVAS_BG  = "#262637"   # Fondo del canvas
    TEXTO      = "#E0E0E0"   # Texto principal
    SUBTEXTO   = "#90A4AE"   # Texto secundario


# ======================== MODELO: NODO ========================

class NodoVisual:
    """Nodo del BST con propiedades de posición y color para renderizado."""

    def __init__(self, valor: int):
        self.valor = valor
        self.izquierda: "NodoVisual | None" = None
        self.derecha: "NodoVisual | None" = None
        # Propiedades visuales
        self.x: float = 0.0
        self.y: float = 0.0
        self.color: str = Colores.NODO


# ======================== MODELO: BST ========================

class BSTVisual:
    """Árbol Binario de Búsqueda con soporte para animación.

    Incluye métodos estándar (insertar, eliminar, buscar) y generadores
    que producen los nodos uno a uno para animar recorridos.
    """

    def __init__(self):
        self.raiz: "NodoVisual | None" = None

    # ---- Inserción ----

    def insertar(self, valor: int) -> None:
        if self.raiz is None:
            self.raiz = NodoVisual(valor)
        else:
            self._insertar_rec(self.raiz, valor)

    def _insertar_rec(self, nodo: NodoVisual, valor: int) -> None:
        if valor < nodo.valor:
            if nodo.izquierda is None:
                nodo.izquierda = NodoVisual(valor)
            else:
                self._insertar_rec(nodo.izquierda, valor)
        elif valor > nodo.valor:
            if nodo.derecha is None:
                nodo.derecha = NodoVisual(valor)
            else:
                self._insertar_rec(nodo.derecha, valor)
        # Duplicados se ignoran

    # ---- Eliminación ----

    def eliminar(self, valor: int) -> None:
        self.raiz = self._eliminar_rec(self.raiz, valor)

    def _eliminar_rec(self, nodo, valor):
        if nodo is None:
            return None
        if valor < nodo.valor:
            nodo.izquierda = self._eliminar_rec(nodo.izquierda, valor)
        elif valor > nodo.valor:
            nodo.derecha = self._eliminar_rec(nodo.derecha, valor)
        else:
            if nodo.izquierda is None:
                return nodo.derecha
            if nodo.derecha is None:
                return nodo.izquierda
            sucesor = self._min_valor(nodo.derecha)
            nodo.valor = sucesor
            nodo.derecha = self._eliminar_rec(nodo.derecha, sucesor)
        return nodo

    def _min_valor(self, nodo: NodoVisual) -> int:
        while nodo.izquierda is not None:
            nodo = nodo.izquierda
        return nodo.valor

    # ---- Búsqueda ----

    def buscar_nodo(self, valor: int):
        """Busca un nodo por valor y lo devuelve (o None)."""
        nodo = self.raiz
        while nodo is not None:
            if valor == nodo.valor:
                return nodo
            nodo = nodo.izquierda if valor < nodo.valor else nodo.derecha
        return None

    def buscar_gen(self, valor: int):
        """Generador: produce cada nodo visitado durante la búsqueda."""
        nodo = self.raiz
        while nodo is not None:
            yield nodo
            if valor == nodo.valor:
                return
            nodo = nodo.izquierda if valor < nodo.valor else nodo.derecha

    # ---- Recorridos (generadores para animación) ----

    def inorder_gen(self, nodo="RAIZ"):
        if nodo == "RAIZ":
            nodo = self.raiz
        if nodo is None:
            return
        yield from self.inorder_gen(nodo.izquierda)
        yield nodo
        yield from self.inorder_gen(nodo.derecha)

    def preorder_gen(self, nodo="RAIZ"):
        if nodo == "RAIZ":
            nodo = self.raiz
        if nodo is None:
            return
        yield nodo
        yield from self.preorder_gen(nodo.izquierda)
        yield from self.preorder_gen(nodo.derecha)

    def postorder_gen(self, nodo="RAIZ"):
        if nodo == "RAIZ":
            nodo = self.raiz
        if nodo is None:
            return
        yield from self.postorder_gen(nodo.izquierda)
        yield from self.postorder_gen(nodo.derecha)
        yield nodo

    # ---- BFS: recorrido en anchura (generadores para animación) ----

    def bfs_iterativo_gen(self):
        """Generador BFS iterativo: usa una cola (deque) y un ciclo."""
        if self.raiz is None:
            return
        cola = deque([self.raiz])
        while cola:
            actual = cola.popleft()
            yield actual
            if actual.izquierda is not None:
                cola.append(actual.izquierda)
            if actual.derecha is not None:
                cola.append(actual.derecha)

    def bfs_recursivo_gen(self):
        """Generador BFS recursivo: recorre nivel por nivel sin cola explícita."""
        altura = self._altura(self.raiz)
        for nivel in range(1, altura + 1):
            yield from self._visitar_nivel_gen(self.raiz, nivel)

    def _altura(self, nodo) -> int:
        if nodo is None:
            return 0
        return 1 + max(self._altura(nodo.izquierda), self._altura(nodo.derecha))

    def _visitar_nivel_gen(self, nodo, nivel):
        """Produce los nodos que están exactamente en el nivel dado."""
        if nodo is None:
            return
        if nivel == 1:
            yield nodo
        else:
            yield from self._visitar_nivel_gen(nodo.izquierda, nivel - 1)
            yield from self._visitar_nivel_gen(nodo.derecha, nivel - 1)

    # ---- Cálculo de posiciones ----

    def calcular_posiciones(self, ancho: float) -> None:
        """Asigna (x, y) a cada nodo para el dibujo en canvas."""
        if self.raiz is not None:
            self._calc_pos(self.raiz, ancho / 2, NODE_RADIUS + 20, ancho / 4)

    def _calc_pos(self, nodo, x, y, offset):
        if nodo is None:
            return
        nodo.x, nodo.y = x, y
        siguiente = max(offset / 2, NODE_RADIUS + 5)
        self._calc_pos(nodo.izquierda, x - offset, y + LEVEL_HEIGHT, siguiente)
        self._calc_pos(nodo.derecha, x + offset, y + LEVEL_HEIGHT, siguiente)

    # ---- Utilidades visuales ----

    def reset_colores(self) -> None:
        """Restaura todos los nodos al color por defecto."""
        self._reset_rec(self.raiz)

    def _reset_rec(self, nodo):
        if nodo is None:
            return
        nodo.color = Colores.NODO
        self._reset_rec(nodo.izquierda)
        self._reset_rec(nodo.derecha)

    def obtener_nodos(self) -> list:
        """Devuelve una lista con todos los nodos del árbol."""
        nodos = []
        self._recolectar(self.raiz, nodos)
        return nodos

    def _recolectar(self, nodo, lista):
        if nodo is None:
            return
        lista.append(nodo)
        self._recolectar(nodo.izquierda, lista)
        self._recolectar(nodo.derecha, lista)

    def obtener_aristas(self) -> list:
        """Devuelve una lista de tuplas (padre, hijo) representando aristas."""
        aristas = []
        self._aristas_rec(self.raiz, aristas)
        return aristas

    def _aristas_rec(self, nodo, aristas):
        if nodo is None:
            return
        for hijo in (nodo.izquierda, nodo.derecha):
            if hijo is not None:
                aristas.append((nodo, hijo))
        self._aristas_rec(nodo.izquierda, aristas)
        self._aristas_rec(nodo.derecha, aristas)

    def bounding_box(self) -> tuple:
        """Devuelve (min_x, min_y, max_x, max_y) del árbol, con margen."""
        nodos = self.obtener_nodos()
        if not nodos:
            return (0, 0, 400, 300)
        margen = NODE_RADIUS + 15
        min_x = min(n.x for n in nodos) - margen
        max_x = max(n.x for n in nodos) + margen
        min_y = min(n.y for n in nodos) - margen
        max_y = max(n.y for n in nodos) + margen
        return (min_x, min_y, max_x, max_y)

    def esta_vacio(self) -> bool:
        return self.raiz is None


# ======================== RENDERIZADOR ========================

class TreeRenderer:
    """Dibuja el BST sobre un Canvas de Flet."""

    def __init__(self):
        self.canvas = cv.Canvas()
        self.canvas_container = ft.Container(content=self.canvas)

    def dibujar(self, bst: BSTVisual, offset_x: float = 0, offset_y: float = 0,
                ancho: float = 400, alto: float = 300) -> None:
        """Redibuja el árbol completo en el canvas con offset para centrar."""
        # Ajustar dimensiones del canvas al tamaño del árbol
        self.canvas.width = ancho
        self.canvas.height = alto
        self.canvas_container.width = ancho
        self.canvas_container.height = alto

        shapes: list = []

        if bst.esta_vacio():
            shapes.append(cv.Text(
                20, 40,
                "Árbol vacío — inserta un valor para comenzar",
                style=ft.TextStyle(size=16, color=Colores.SUBTEXTO),
            ))
            self.canvas.shapes = shapes
            self.canvas.update()
            self.canvas_container.update()
            return

        # 1) Aristas (se dibujan primero, quedan debajo de los nodos)
        for padre, hijo in bst.obtener_aristas():
            shapes.append(cv.Line(
                padre.x + offset_x, padre.y + offset_y,
                hijo.x + offset_x, hijo.y + offset_y,
                paint=ft.Paint(stroke_width=2, color=Colores.ARISTA),
            ))

        # 2) Nodos
        for nodo in bst.obtener_nodos():
            nx = nodo.x + offset_x
            ny = nodo.y + offset_y
            # Relleno del círculo
            shapes.append(cv.Circle(
                nx, ny, NODE_RADIUS,
                paint=ft.Paint(style=ft.PaintingStyle.FILL, color=nodo.color),
            ))
            # Borde semitransparente
            shapes.append(cv.Circle(
                nx, ny, NODE_RADIUS,
                paint=ft.Paint(
                    style=ft.PaintingStyle.STROKE,
                    stroke_width=2.5,
                    color="#FFFFFF40",
                ),
            ))
            # Texto centrado en el círculo
            texto = str(nodo.valor)
            font_size = 14
            # Calcular ancho estimado del texto para centrarlo horizontalmente
            chars = len(texto)
            char_w = font_size * 0.62  # ancho promedio por carácter
            text_w = chars * char_w
            tx = nx - text_w / 2
            ty = ny - font_size / 2
            shapes.append(cv.Text(
                tx,
                ty,
                texto,
                style=ft.TextStyle(
                    size=font_size,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ))

        self.canvas.shapes = shapes
        self.canvas.update()
        self.canvas_container.update()


# ======================== APLICACIÓN ========================

class BSTApp:
    """Aplicación Flet que integra el BST visual con controles interactivos."""

    def __init__(self, page: ft.Page):
        self.page = page
        self.bst = BSTVisual()
        self.renderer = TreeRenderer()
        self.animando = False
        self.delay = ANIMATION_DELAY
        self._construir_ui()

    # ---------- Construcción de la UI ----------

    def _construir_ui(self):
        pg = self.page
        pg.title = "BST Visualizer"
        pg.bgcolor = Colores.FONDO
        pg.padding = 15

        # Campo de entrada
        self.campo = ft.TextField(
            label="Valor", width=130, text_size=14,
            border_color="#42A5F5", focused_border_color="#90CAF9",
            color="white", label_style=ft.TextStyle(color="#90CAF9"),
            on_submit=self._on_insertar,
        )

        # Slider de velocidad
        self.slider = ft.Slider(
            min=0.1, max=2.0, value=ANIMATION_DELAY,
            divisions=19, label="{value}s", width=160,
            active_color="#42A5F5",
            on_change=lambda e: setattr(self, "delay", e.control.value),
        )

        # Log de operaciones
        self.log = ft.Text("", size=13, color=Colores.SUBTEXTO)

        # Botones de operaciones
        bs = ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8))
        fila_ops = ft.Row([
            self.campo,
            ft.Button("Insertar", icon=ft.Icons.ADD,
                bgcolor="#1565C0", color="white", style=bs,
                on_click=self._on_insertar),
            ft.Button("Eliminar", icon=ft.Icons.DELETE,
                bgcolor="#C62828", color="white", style=bs,
                on_click=self._on_eliminar),
            ft.Button("Buscar", icon=ft.Icons.SEARCH,
                bgcolor="#2E7D32", color="white", style=bs,
                on_click=self._on_buscar),
            ft.Button("Limpiar", icon=ft.Icons.CLEAR_ALL,
                bgcolor="#546E7A", color="white", style=bs,
                on_click=self._on_limpiar),
            ft.Button("Ejemplo", icon=ft.Icons.AUTO_AWESOME,
                bgcolor="#6A1B9A", color="white", style=bs,
                on_click=self._on_ejemplo),
        ], spacing=8, alignment=ft.MainAxisAlignment.CENTER, wrap=True)

        # Botones de recorridos
        ob = ft.ButtonStyle(
            side=ft.BorderSide(1, "#FF6F00"), color="#FF6F00",
            shape=ft.RoundedRectangleBorder(radius=8),
        )
        fila_rec = ft.Row([
            ft.Text("Recorridos:", color=Colores.SUBTEXTO, size=14),
            ft.OutlinedButton("InOrder", style=ob,
                on_click=self._handler_recorrido("inorder")),
            ft.OutlinedButton("PreOrder", style=ob,
                on_click=self._handler_recorrido("preorder")),
            ft.OutlinedButton("PostOrder", style=ob,
                on_click=self._handler_recorrido("postorder")),
        ], spacing=8, alignment=ft.MainAxisAlignment.CENTER, wrap=True)

        # Botones de recorrido en anchura (BFS)
        bfs_style = ft.ButtonStyle(
            side=ft.BorderSide(1, "#00ACC1"), color="#00ACC1",
            shape=ft.RoundedRectangleBorder(radius=8),
        )
        fila_bfs = ft.Row([
            ft.Text("Anchura (BFS):", color=Colores.SUBTEXTO, size=14),
            ft.OutlinedButton("BFS Iterativo", style=bfs_style,
                on_click=self._handler_recorrido("bfs_iterativo")),
            ft.OutlinedButton("BFS Recursivo", style=bfs_style,
                on_click=self._handler_recorrido("bfs_recursivo")),
            ft.Container(width=20),
            ft.Text("Velocidad:", color=Colores.SUBTEXTO, size=14),
            self.slider,
        ], spacing=8, alignment=ft.MainAxisAlignment.CENTER, wrap=True)

        # Contenedor del canvas con scroll en ambas direcciones
        self.scroll_col = ft.Column(
            [ft.Row(
                [self.renderer.canvas_container],
                scroll=ft.ScrollMode.AUTO,
            )],
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        )

        canvas_box = ft.Container(
            content=self.scroll_col,
            bgcolor=Colores.CANVAS_BG,
            border_radius=12,
            border=ft.Border(
                left=ft.BorderSide(1, "#3D3D5C"),
                top=ft.BorderSide(1, "#3D3D5C"),
                right=ft.BorderSide(1, "#3D3D5C"),
                bottom=ft.BorderSide(1, "#3D3D5C"),
            ),
            expand=True,
            padding=10,
        )

        pg.add(ft.Column([
            ft.Text("BST Visualizer", size=26, weight=ft.FontWeight.BOLD,
                color=Colores.TEXTO, text_align=ft.TextAlign.CENTER),
            fila_ops,
            fila_rec,
            fila_bfs,
            self.log,
            canvas_box,
        ], expand=True, spacing=12,
           horizontal_alignment=ft.CrossAxisAlignment.CENTER))

        # Dibujar estado inicial (vacío)
        self._redibujar()

    # ---------- Helpers ----------

    def _msg(self, texto: str):
        self.log.value = texto
        self.log.update()

    def _redibujar(self):
        ventana_ancho = max(self.page.width or 800, 400) - 60
        self.bst.calcular_posiciones(ventana_ancho)
        if self.bst.esta_vacio():
            self.renderer.dibujar(self.bst, 0, 0, ventana_ancho, 300)
            return
        min_x, min_y, max_x, max_y = self.bst.bounding_box()
        tree_w = max_x - min_x
        tree_h = max_y - min_y
        canvas_w = max(tree_w, ventana_ancho)
        canvas_h = max(tree_h, 300)
        offset_x = -min_x
        offset_y = -min_y
        # Centrar horizontalmente si el árbol cabe en la ventana
        if tree_w < ventana_ancho:
            offset_x += (ventana_ancho - tree_w) / 2
        self.renderer.dibujar(self.bst, offset_x, offset_y, canvas_w, canvas_h)

    def _valor(self):
        try:
            return int(self.campo.value.strip())
        except (ValueError, TypeError, AttributeError):
            self._msg("⚠ Ingresa un número entero válido")
            return None

    def _handler_recorrido(self, tipo: str):
        """Fábrica: devuelve un handler async para un tipo de recorrido."""
        async def handler(e):
            if self.animando or self.bst.esta_vacio():
                return
            await self._animar_recorrido(tipo)
        return handler

    # ---------- Eventos ----------

    async def _on_insertar(self, e):
        if self.animando:
            return
        v = self._valor()
        if v is not None:
            await self._animar_insercion(v)

    async def _on_eliminar(self, e):
        if self.animando:
            return
        v = self._valor()
        if v is not None:
            await self._animar_eliminacion(v)

    async def _on_buscar(self, e):
        if self.animando:
            return
        v = self._valor()
        if v is not None:
            await self._animar_busqueda(v)

    def _on_limpiar(self, e):
        if self.animando:
            return
        self.bst = BSTVisual()
        self._redibujar()
        self._msg("Árbol limpiado")

    def _on_ejemplo(self, e):
        if self.animando:
            return
        self.bst = BSTVisual()
        for v in [7, 5, 14, 1, 3, 20, 19, 67, 59, 81]:
            self.bst.insertar(v)
        self._redibujar()
        self._msg("Ejemplo cargado: [7, 5, 14, 1, 3, 20, 19, 67, 59, 81]")

    # ---------- Animaciones ----------

    async def _animar_insercion(self, valor: int):
        self.animando = True
        self.bst.reset_colores()

        # Recorrer la ruta donde se insertará
        nodo = self.bst.raiz
        while nodo is not None:
            nodo.color = Colores.VISITANDO
            self._redibujar()
            await asyncio.sleep(self.delay)
            if valor < nodo.valor:
                nodo.color = Colores.NODO
                nodo = nodo.izquierda
            elif valor > nodo.valor:
                nodo.color = Colores.NODO
                nodo = nodo.derecha
            else:
                self._msg(f"⚠ El valor {valor} ya existe")
                self.bst.reset_colores()
                self._redibujar()
                self.animando = False
                return

        # Insertar y resaltar el nuevo nodo
        self.bst.insertar(valor)
        self.bst.reset_colores()
        nuevo = self.bst.buscar_nodo(valor)
        if nuevo:
            nuevo.color = Colores.INSERTADO
        self._redibujar()
        self._msg(f"✓ Valor {valor} insertado")
        await asyncio.sleep(self.delay * 1.5)
        self.bst.reset_colores()
        self._redibujar()
        self.animando = False

    async def _animar_busqueda(self, valor: int):
        self.animando = True
        self.bst.reset_colores()
        encontrado = False

        for nodo in self.bst.buscar_gen(valor):
            nodo.color = Colores.VISITANDO
            self._redibujar()
            self._msg(f"Buscando {valor}… comparando con {nodo.valor}")
            await asyncio.sleep(self.delay)
            if nodo.valor == valor:
                nodo.color = Colores.ENCONTRADO
                self._redibujar()
                self._msg(f"✓ Valor {valor} encontrado")
                encontrado = True
            else:
                nodo.color = Colores.NODO

        if not encontrado:
            self._msg(f"✗ Valor {valor} no encontrado")
            await asyncio.sleep(self.delay * 2)
            self.bst.reset_colores()
            self._redibujar()

        # Si se encontró, el nodo queda en verde hasta la siguiente acción
        self.animando = False

    async def _animar_eliminacion(self, valor: int):
        self.animando = True
        self.bst.reset_colores()
        nodo = self.bst.buscar_nodo(valor)

        if nodo is None:
            self._msg(f"✗ Valor {valor} no encontrado para eliminar")
            self.animando = False
            return

        nodo.color = Colores.ELIMINADO
        self._redibujar()
        self._msg(f"Eliminando {valor}…")
        await asyncio.sleep(self.delay * 1.5)

        self.bst.eliminar(valor)
        self.bst.reset_colores()
        self._redibujar()
        self._msg(f"✓ Valor {valor} eliminado")
        self.animando = False

    async def _animar_recorrido(self, tipo: str):
        self.animando = True
        self.bst.reset_colores()
        self._redibujar()

        generadores = {
            "inorder":        self.bst.inorder_gen,
            "preorder":       self.bst.preorder_gen,
            "postorder":      self.bst.postorder_gen,
            "bfs_iterativo":  self.bst.bfs_iterativo_gen,
            "bfs_recursivo":  self.bst.bfs_recursivo_gen,
        }
        nombres = {
            "inorder":        "InOrder (Izq → Raíz → Der)",
            "preorder":       "PreOrder (Raíz → Izq → Der)",
            "postorder":      "PostOrder (Izq → Der → Raíz)",
            "bfs_iterativo":  "BFS Iterativo (por niveles, con cola)",
            "bfs_recursivo":  "BFS Recursivo (por niveles, sin cola)",
        }

        # Color diferente para BFS
        es_bfs = tipo.startswith("bfs")

        orden = []
        for nodo in generadores[tipo]():
            nodo.color = Colores.BFS if es_bfs else Colores.VISITANDO
            self._redibujar()
            self._msg(f"{nombres[tipo]}: visitando {nodo.valor}")
            await asyncio.sleep(self.delay)
            nodo.color = Colores.ENCONTRADO
            self._redibujar()
            orden.append(str(nodo.valor))

        self._msg(f"{nombres[tipo]}: [{', '.join(orden)}]")
        await asyncio.sleep(self.delay * 2)
        self.bst.reset_colores()
        self._redibujar()
        self.animando = False


# ======================== PUNTO DE ENTRADA ========================

def main(page: ft.Page):
    BSTApp(page)


if __name__ == "__main__":
    ft.app(target=main)