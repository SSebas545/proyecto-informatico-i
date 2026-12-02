# Proyecto Informático I — Los Patismos

Sistema de gestión de librería. La etapa **3** está cerrada al 2026-12-02:
frontend funcional contra MariaDB, diagramas definitivos, manual de usuario y
documentos de defensa.

## Stack

HTML5, CSS3, JavaScript (módulos, sin frameworks), Node.js + Express 5 y
MariaDB (misma familia que MySQL, driver `mysql2`).

## Dónde está cada cosa

| qué | dónde |
|---|---|
| frontend funcional | `frontend/` (`index.html` tienda, `admin.html` panel) |
| API + base de datos | `server/` (Express 5, 21 rutas en `index.js` + 3 en routers propios, 65 tests) |
| entregas | `documentacion/` (`Entrega_Etapa1/2/3`, manual, matriz, presupuesto, `Base_de_Datos.md`, `Defensa_y_Presentacion.md`) |
| diagramas finales | `documentacion/diagramas/` (PNG) |
| evidencia | `documentacion/capturas/` |
| wireframes (etapa 2) | `wireframes/` |
| casos de uso | `casos_de_uso/` |
| scripts de herramientas | `herramientas/` (`generar-diagramas.py`, `prueba-playwright.cjs`) |
| material descartado | `experimental/` (fuentes draw.io, planillas, exports viejos) |

## Cómo levantar

```bash
cd server
npm install && cp .env.example .env   # completar valores reales
npm run seed && npm start             # http://localhost:3000
```

Login de prueba: `admin@libreria.com` / `12345678` (gerente).
`usuario@test.com` / `12345678` (comprador).

## Comandos que se usan como criterio de terminado

| comando | qué prueba |
|---|---|
| `cd server && npm test` | 65/65 tests de la API (medido el 2026-12-02) |
| `npm run seed` | 15 libros, sin duplicar si se repite |
| `npm run demo:limpiar` | deja 0 pedidos y el stock del catálogo |
| `python3 herramientas/generar-diagramas.py` | los 4 PNG de `documentacion/diagramas/` |
| `NODE_PATH=/usr/lib/node_modules/@playwright/mcp/node_modules node herramientas/prueba-playwright.cjs` | 11 pasos de humo del frontend (requiere el servidor levantado y MariaDB) |

## Reglas del proyecto

- **Criterio por encima de comodidad**: si una decisión no se puede defender en
  una defensa oral, no va.
- Nada de frameworks ni bundlers: es un proyecto escolar y el frontend se lee
  directamente.
- Los comentarios del código van en español.
- **Nunca commitear** `server/.env` ni `server/.env.bak-*`: tienen la contraseña
  de la base y el `JWT_SECRET`.
- Lo que no se midió se dice como hipótesis, no como hecho.

## Notas de Obsidian

Antes de tocar diagramas o documentación, leer las notas del vault:

- `~/.config/obsidian-notes/proyectos/Proyecto_Informatico_I.md`
- `~/.config/obsidian-notes/proyectos/Proyecto_Informatico_I_Casos_de_Uso.md`
- `~/.config/obsidian-notes/proyectos/Proyecto_Informatico_I_Wireframes.md`
- `~/.config/obsidian-notes/proyectos/Proyecto_Informatico_I_Modelo_ER.md`

## Estado conocido

- CU-07 (recomendaciones) y CU-17 (alertas de stock) no tienen tabla propia: son
  derivados. CU-12 (gestión de usuarios) tiene sección propia en el panel
  (`frontend/js/usuarios.js`) pero sólo lista y cambia roles: no crea ni borra
  cuentas. CU-07 se expone por API y todavía no tiene pantalla. Está declarado
  en `documentacion/Matriz_Trazabilidad.md`.
- Los diagramas finales se generan con `herramientas/generar-diagramas.py`
  (matplotlib → PNG). Las fuentes `.drawio` y los exports viejos están en
  `experimental/`, fuera de la entrega.
- El catálogo tiene 15 libros; `El arte de la guerra` queda en stock 0 a
  propósito para mostrar el estado "sin stock".
