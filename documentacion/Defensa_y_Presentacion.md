# Defensa y presentación del proyecto

Guion para exponer el sistema de librería **Los Patismos** en la defensa de la
etapa 3. Está pensado para **cinco integrantes** con el mismo peso: cada uno
tiene un bloque de unos dos minutos y medio, y entre todos cubren la demo en
vivo.

> El reparto por nombre es una sugerencia. Si a alguien le toca un tema que no
> preparó, se cambia el nombre y listo: lo que importa es que cada bloque
> quede cubierto por una persona.

---

## 1. Reparto y tiempos

Duración total: **15 minutos** (12 de exposición + 3 de demo).

```
BLOQUE 1  Sebastian Rivero   El problema, el sistema y la arquitectura   2:30
BLOQUE 2  Tomas Palomino     La base de datos                            2:30
BLOQUE 3  Santiago Huamani   El backend: API, sesiones y compras         2:30
BLOQUE 4  Santiago Angeles   La tienda: catálogo, filtros y carrito      2:30
BLOQUE 5  Benjamin Rozich    El panel del gerente, pruebas y cierre      2:00
DEMO      Todos              Recorrido en vivo                           3:00
```

---

## 2. Antes de empezar (checklist técnico)

Se hace 15 minutos antes, no en el momento:

```bash
systemctl status mariadb          # tiene que decir "active (running)"
cd server && npm run seed         # deja el catálogo completo (15 libros)
npm start                         # http://localhost:3000
```

Comprobar en el navegador:

- [ ] La tienda abre y muestra los libros.
- [ ] El login funciona con `admin@libreria.com` / `12345678`.
- [ ] El panel del gerente abre y muestra los indicadores.
- [ ] La consola del navegador (F12) no tira errores rojos.

Si algo falla, el plan B está en la sección 8.

---

## 3. Guion por bloque

### BLOQUE 1 — El problema y la arquitectura (Sebastian Rivero)

**Qué decir:**

- El cliente es una librería tradicional que vende y presta libros. Todo se
  maneja de memoria y en cuadernos: buscar un título o saber si hay stock es
  lento y se presta a errores.
- El sistema digitaliza dos recorridos: el **comprador** (busca, filtra, arma
  un carrito y compra) y el **gerente** (controla stock, altas y usuarios).
- La arquitectura tiene tres capas y es simple a propósito:
  1. el **navegador** muestra HTML, CSS y JavaScript;
  2. el **servidor Node con Express** atiende la API y sirve la página;
  3. **MariaDB** guarda los datos.
- Todo corre en la misma máquina: no hay servidores externos ni servicios
  pagos. Es un proyecto educativo.
- El stack es el que declaramos en la etapa 1, con una aclaración: escribimos
  "MySQL" y usamos MariaDB, que es su bifurcación libre. Mismo SQL, mismo
  protocolo, mismo driver. Lo explica Tomás en el bloque siguiente.

**Qué mostrar:**

- `documentacion/diagramas/arquitectura.png` en pantalla.
- La tienda abierta en otra pestaña, sin tocar todavía.

**Pregunta probable:** *¿Por qué no usaron un framework como React?*

> Porque el objetivo es que el código se pueda leer y defender sin capas
> mágicas. Con módulos ES el navegador ya entiende el JavaScript; un framework
> habría agregado un paso de compilación y una dependencia que no aporta nada
> a este alcance.

---

### BLOQUE 2 — La base de datos (Tomas Palomino)

**Qué decir:**

- La base se llama `libreria_db` y tiene **7 tablas**: usuarios, categorías,
  libros, carritos, carrito_items, pedidos y pedido_items.
- Las relaciones son las de cualquier tienda: un usuario tiene carritos y
  pedidos; un carrito y un pedido tienen ítems; cada ítem apunta a un libro;
  una categoría agrupa libros.
- Dos decisiones que vale la pena contar:
  - **La contraseña no se guarda**: se guarda un hash de `bcrypt`. Ni nosotros
    podemos leer la clave original.
  - **El precio se copia al pedido**: si mañana sube el precio del libro, el
    pedido viejo conserva lo que se pagó.
- El catálogo tiene **15 libros conocidos** (Borges, Cortázar, Orwell,
  Cervantes, Tolkien…) para que cualquiera reconozca el resultado de una
  búsqueda.
- **MySQL y MariaDB**: en la etapa 1 escribimos MySQL porque es el motor
  relacional que conocíamos. Al implementar usamos MariaDB, que es la
  bifurcación libre de MySQL: mismo lenguaje SQL, mismo protocolo de red y el
  mismo driver (`mysql2`). En Linux es el paquete estándar de la familia; no
  existe un paquete `mysql` separado. No es un cambio de tecnología.

**Qué mostrar:**

- `documentacion/diagramas/modelo-er.png`.
- Una consulta en vivo (opcional, si hay proyector):
  `SELECT titulo, stock FROM libros ORDER BY stock ASC LIMIT 5;`

**Pregunta probable:** *¿Por qué MariaDB y no MySQL?*

> Porque en Linux el paquete de la familia es MariaDB y es compatible al
> 100 % con lo que escribimos. El driver se llama `mysql2` y se conecta
> igual; las consultas no cambian. Para el proyecto es el mismo motor con
> otro nombre.

---

### BLOQUE 3 — El backend (Santiago Huamani)

**Qué decir:**

- El servidor es **Node.js con Express 5** y tiene **24 rutas**: 21 en
  `index.js` y 3 en routers propios (usuarios y recomendaciones).
- Se agrupan en: sesión (login y registro), catálogo (libros y categorías),
  carrito, pedidos y administración.
- **La sesión no se guarda en el servidor**: cuando alguien entra, el servidor
  firma un **token JWT** que vence a las 24 horas. El navegador lo manda en
  cada pedido y el servidor verifica la firma.
- **La compra es una transacción.** Si algo falla en el medio —por ejemplo,
  otro usuario compró el último ejemplar— se deshace todo: no queda un pedido
  a medias ni stock descontado de más. Es la parte más importante del backend.
- Las contraseñas se guardan con `bcrypt`, nunca en texto plano.
- El servidor también sirve la página (`express.static`): por eso la tienda y
  la API comparten el mismo origen y no hay problemas de CORS.

**Qué mostrar:**

- `documentacion/diagramas/flujo-compra.png`.
- En el navegador, la pestaña **Red** (F12) durante una compra: se ve el
  `POST /api/pedidos` y la respuesta.

**Pregunta probable:** *¿Qué pasa si dos personas compran el último libro?*

> La compra va dentro de una transacción: se verifica el stock y se descuenta
> en el mismo bloque. Si el stock ya no alcanza, la transacción se deshace
> completa y el segundo comprador recibe un aviso de "sin stock". Nunca queda
> stock negativo.

---

### BLOQUE 4 — La tienda (Santiago Angeles)

**Qué decir:**

- La tienda es `frontend/index.html` con JavaScript en módulos, sin
  frameworks ni compilación.
- Tiene **búsqueda por título o autor**, **filtro por categoría**,
  **filtro por disponibilidad** (todos, en stock, sin stock) y los filtros se
  combinan.
- Cada libro abre una **ficha** con autor, categoría, descripción, precio y
  stock. Si no hay stock, el botón de compra está deshabilitado.
- El **carrito** permite sumar, restar y quitar. Al confirmar, se crea el
  pedido, se descuenta el stock y el carrito se vacía.
- La sesión vive en `sessionStorage`: se cierra al cerrar la pestaña, que es
  lo que se espera en una computadora de mostrador.

**Qué mostrar (demo):**

1. Buscar "borges" → aparece *Ficciones*.
2. Filtrar por *Ficción* y por *En stock*.
3. Abrir la ficha de un libro.
4. Agregar dos libros al carrito y cambiar una cantidad.

**Pregunta probable:** *¿Por qué no hay página de "Mis pedidos"?*

> El historial existe en la API (`GET /api/pedidos/historial`), pero la
> pantalla no estaba en los 17 casos de uso acordados. Lo dejamos declarado
> como pendiente en la matriz de trazabilidad en vez de improvisar una
> pantalla fuera de alcance.

---

### BLOQUE 5 — El panel y el cierre (Benjamin Rozich)

**Qué decir:**

- El panel es `frontend/admin.html` y sólo lo ve una cuenta con rol
  **gerente**. Con una cuenta de comprador, el panel queda bloqueado.
- Tiene **cinco indicadores**: títulos en catálogo, con stock, sin stock, con
  stock bajo y ventas de los pedidos pagados.
- Tiene **alertas de stock bajo** (menos de 5 ejemplares), **inventario** para
  cambiar el stock de cada libro, **alta de libros**, **alta de categorías** y
  **gestión de usuarios** (listar y cambiar roles).
- Lo que no hace: no crea ni borra cuentas. Cada persona se registra sola y
  borrar una cuenta con pedidos rompería el historial. Está declarado.
- **Pruebas:** 65 pruebas automáticas de la API (9 suites) y una prueba de
  humo con navegador real de 11 pasos que recorre la tienda y compra un libro.
  Todo pasa en verde.
- **Cierre:** el sistema cumple el objetivo de la etapa: reemplaza el cuaderno
  por una base de datos, dos perfiles de acceso y un catálogo que se puede
  consultar en segundos.

**Qué mostrar:**

- El panel con los indicadores y las alertas.
- Cambiar el stock de un libro y ver que se refleja.
- La salida de `npm test` (65/65).

**Pregunta probable:** *¿Qué falta?*

> Tres cosas, todas declaradas en la matriz de trazabilidad: la pantalla de
> recomendaciones (la API existe, la pantalla no), la creación y baja de
> usuarios desde el panel, y los préstamos, que se mencionan en el
> relevamiento pero no estaban entre los 17 casos de uso acordados.

---

## 4. Demo en vivo (3 minutos)

Orden pensado para no repetir pantallas y para terminar con algo visual.

```
1. Abrir http://localhost:3000                       (tienda, catálogo completo)
2. Buscar "tolkien"                                  (búsqueda por autor)
3. Filtrar Ficción + En stock                        (filtros combinados)
4. Abrir la ficha de El Señor de los Anillos         (detalle)
5. Agregar al carrito y abrir Mi carrito             (carrito con ítem)
6. Iniciar sesión como usuario@test.com              (sesión de comprador)
7. Confirmar compra                                  ("Compra confirmada")
8. Ver que el stock bajó en la ficha                 (efecto real en la base)
9. Cerrar sesión y entrar como admin@libreria.com    (cambio de rol)
10. Panel: indicadores, alertas, cambiar un stock    (gestión)
11. Cerrar con la salida de npm test                 (65/65 en verde)
```

Consejos:

- Tener el servidor ya levantado **antes** de empezar.
- No escribir en vivo lo que no se practicó: los usuarios de prueba ya están
  creados.
- Si el proyector achica la letra, agrandar el navegador con `Ctrl + +`.
- Si una compra falla por stock, no improvisar: decir "esto es justamente la
  validación" y mostrar el mensaje.

---

## 5. Preguntas generales y respuestas cortas

**¿Cuántas tablas tiene la base y cuáles son?**
Siete: usuarios, categorías, libros, carritos, carrito_items, pedidos y
pedido_items.

**¿Dónde se guarda la contraseña?**
En la tabla `usuarios`, como hash de `bcrypt`. No se puede revertir.

**¿Cómo se protege el panel del gerente?**
Con el rol que viaja dentro del token JWT. El servidor lo verifica en cada
ruta de administración; no alcanza con ocultar el botón.

**¿Qué pasa si se cae la base?**
El servidor arranca igual, pero avisa "No hay MySQL respondiendo" y toda
consulta falla: la página abre pero no trae datos. Se prende con
`sudo systemctl start mariadb` y se reinicia el servidor.

**¿Se puede usar desde otra computadora?**
Sí, dentro de la misma red, entrando a la IP de la máquina en el puerto 3000.
MariaDB escucha en la red local por defecto.

**¿Por qué no hay registro de "préstamos"?**
Porque los 17 casos de uso acordados son de venta. El préstamo quedó como
funcionalidad futura y así está declarado.

**¿Qué pasa si dos usuarios editan el mismo libro?**
Gana el último que guarda. Para este alcance no hace falta bloqueo optimista;
está asumido y no afecta la demo.

**¿Cómo se cargan los libros?**
Con `npm run seed`, que es idempotente: si se repite no duplica. También se
pueden dar de alta desde el panel.

**¿Qué prueba que el sistema funciona?**
65 pruebas automáticas de la API y una prueba de humo con navegador real que
compra un libro de punta a punta.

**¿Qué fue lo más difícil?**
La transacción de compra: descontar stock, crear el pedido y sus ítems sin
dejar nada a medias si algo falla.

---

## 6. Frases para cerrar (elegir una)

- "El sistema reemplaza el cuaderno por una base de datos: el stock se
  consulta en segundos y no depende de la memoria de nadie."
- "Lo que no está, está declarado: preferimos entregar 17 casos de uso
  funcionando antes que 20 a medias."
- "Cada decisión se puede defender: el stack es simple porque el problema es
  simple."

---

## 7. Reparto de la demo (si el docente pide que hable uno solo)

Si una sola persona tiene que mostrar todo, el orden de la sección 4 alcanza.
Si se reparte:

```
Sebastian  pasos 1 a 3   (catálogo, búsqueda, filtros)
Santiago A pasos 4 a 5   (detalle y carrito)
Santiago H pasos 6 a 8   (sesión, compra, efecto en el stock)
Benjamin   pasos 9 a 11  (panel, gestión, pruebas)
Tomas      responde las preguntas de base de datos
```

---

## 8. Plan B: si algo falla en el momento

**El servidor no arranca.**

```bash
systemctl status mariadb      # ¿está prendida?
sudo systemctl start mariadb
cd server && npm start
```

Si el puerto 3000 está ocupado, el servidor lo dice. Cerrar el proceso que lo
ocupa o cambiar `PORT` en `server/.env`.

**La página abre pero no hay libros.**

```bash
cd server && npm run seed
```

**La base quedó con pedidos de prueba.**

```bash
cd server && npm run demo:limpiar
```

**No hay internet.** El sistema no lo necesita: todo corre local. Sólo se
necesitó para instalar las dependencias (`npm install`).

**Se rompió algo y no hay tiempo.** Mostrar las capturas de
`documentacion/capturas/` y la salida guardada de `npm test`. La demo se puede
explicar con imágenes.
