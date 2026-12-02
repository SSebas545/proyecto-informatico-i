# Proyecto Informático I - Los Patismos

## Sistema de Gestión de Librería

### Descripción del Proyecto

Plataforma web para la digitalización de una librería tradicional (venta y
préstamo de libros). El sistema cuenta con dos perfiles de acceso:
Usuario/Comprador y Gerente/Administrador.

### Integrantes del Grupo

- Sebastian Rivero
- Tomas Palomino
- Santiago Huamani
- Santiago Angeles
- Benjamin Rozich

### Datos del Curso

- **División:** 4to 2da Computación
- **Profesor:** Nestor Reyna
- **Ciclo Lectivo:** 2026
- **Grupo:** Los Patismos

---

## Estructura del Proyecto

```
Proyecto_Informatico/
├── frontend/              # Tienda y panel (HTML5 + CSS3 + JS en módulos)
│   ├── index.html         # Tienda (catálogo, carrito, compra)
│   ├── admin.html         # Panel del gerente
│   ├── css/
│   └── js/
├── server/                # API Express + base de datos
│   ├── index.js           # 21 rutas
│   ├── rutas-usuarios.js  # 2 rutas de gestión de usuarios
│   ├── rutas-recomendaciones.js
│   ├── database.js        # Esquema de las 7 tablas y pool de conexiones
│   ├── seed-libros.js     # Catálogo de ejemplo (15 libros)
│   ├── reiniciar-demo.js  # Deja la base limpia para la demo
│   └── test/              # 65 pruebas automáticas
├── documentacion/
│   ├── Entrega_Etapa1.md / .pdf
│   ├── Entrega_Etapa2.md / .pdf
│   ├── Entrega_Etapa3.md          # Entrega actual
│   ├── Defensa_y_Presentacion.md  # Guion para los 5 integrantes
│   ├── Base_de_Datos.md           # Cómo prenderla y modificarla
│   ├── Manual_de_Usuario.md
│   ├── Matriz_Trazabilidad.md
│   ├── Presupuesto.md
│   ├── diagramas/                 # PNG definitivos
│   └── capturas/                  # Evidencia de la prueba de humo
├── casos_de_uso/          # Diagrama y especificaciones (etapa 2)
├── wireframes/            # Wireframes HTML de la etapa 2
├── herramientas/          # Generador de diagramas y prueba Playwright
├── experimental/          # Fuentes draw.io y material que no entra en la entrega
└── README.md              # Este archivo
```

---

## Stack Tecnológico

### Frontend

- HTML5
- CSS3
- JavaScript (módulos ES, sin frameworks ni compilación)

### Backend

- Node.js
- Express 5
- JSON Web Tokens (sesión) y bcrypt (contraseñas)

### Base de Datos

- MariaDB 13 (misma familia que MySQL; driver `mysql2`)
- 7 tablas: usuarios, categorías, libros, carritos, carrito_items, pedidos,
  pedido_items

### Herramientas

- Visual Studio Code
- Git y GitHub

> La etapa 1 declaró MySQL. Se usa MariaDB, que es su bifurcación libre: mismo
> SQL, mismo protocolo y mismo driver. La explicación completa está en
> `documentacion/Entrega_Etapa3.md` (sección 4.3) y en
> `documentacion/Base_de_Datos.md`.

---

## Cómo ejecutar

```bash
# 1. Base de datos
sudo systemctl start mariadb

# 2. Servidor
cd server
npm install                 # sólo la primera vez
cp .env.example .env        # completar con los datos reales
npm run seed                # carga los 15 libros de ejemplo
npm start                   # http://localhost:3000
```

Usuarios de prueba:

- Gerente: `admin@libreria.com` / `12345678`
- Comprador: `usuario@test.com` / `12345678`

El sistema se abre **siempre** desde `http://localhost:3000`. Abrir
`frontend/index.html` con doble clic no funciona: los módulos ES y las
peticiones a la API necesitan un servidor de origen.

---

## Etapas del Proyecto

### Primera Etapa ✅

- Ficha del cliente y problema
- Evaluación de recursos
- Planificación (Product Backlog)
- Cronograma (Gantt)

### Segunda Etapa ✅

- Wireframes (HTML5/CSS3)
- Diagrama de casos de uso
- Especificaciones de casos de uso

### Tercera Etapa ✅

- Desarrollo del sistema (frontend + API)
- Implementación de la base de datos
- Diagramas definitivos (ER y flujos)
- Pruebas automáticas y prueba de humo
- Manual de usuario y documentación de defensa

---

## Documentación de la entrega

| documento | qué contiene |
|---|---|
| `documentacion/Entrega_Etapa3.md` | entrega formal de la etapa 3 |
| `documentacion/Defensa_y_Presentacion.md` | guion oral repartido en 5 bloques, demo y preguntas |
| `documentacion/Base_de_Datos.md` | cómo funciona la base, cómo prenderla y modificarla |
| `documentacion/Manual_de_Usuario.md` | recorrido del comprador y del gerente |
| `documentacion/Matriz_Trazabilidad.md` | cada caso de uso con su pantalla o ruta |
| `documentacion/Presupuesto.md` | costos del proyecto |

---

## Casos de Uso

### Usuario/Comprador

| ID | Caso de Uso |
|----|-------------|
| CU-01 | Buscar Libro |
| CU-02 | Filtrar por Categoría |
| CU-03 | Ver Detalle del Libro |
| CU-04 | Agregar al Carrito |
| CU-05 | Ver Carrito |
| CU-06 | Realizar Compra |
| CU-07 | Ver Recomendaciones |
| CU-08 | Iniciar Sesión |
| CU-09 | Registrarse |

### Gerente/Administrador

| ID | Caso de Uso |
|----|-------------|
| CU-10 | Gestionar Libros |
| CU-11 | Gestionar Stock |
| CU-12 | Gestionar Usuarios |
| CU-13 | Ver Estadísticas |
| CU-14 | Ver Resumen General |
| CU-15 | Agregar Categorías |
| CU-16 | Restockear Libros |
| CU-17 | Ver Alertas de Stock Bajo |

---

## Integración con Obsidian

Este proyecto está conectado con la base de conocimiento de Obsidian ubicada en:
`/home/sebas/.config/obsidian-notes/proyectos/`

### Notas relacionadas en Obsidian:

- `proyectos/Proyecto_Informatico_I.md` - Nota principal del proyecto
- `proyectos/Proyecto_Informatico_I_Casos_de_Uso.md` - Nota de casos de uso
- `proyectos/Proyecto_Informatico_I_Wireframes.md` - Nota de wireframes

---

## Licencia

Proyecto educativo - Uso académico
