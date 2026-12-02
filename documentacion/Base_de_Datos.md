# Cómo funciona la base de datos

Guía interna del grupo: qué motor usamos, cómo se prende, cómo se consulta y
qué hay que tocar para que un cambio se vea en el HTML. No es la entrega
formal —esa está en `Entrega_Etapa3.md`—; esto es el instructivo para que
cualquiera de los cinco pueda levantar el sistema sin adivinar.

---

## 1. Qué motor usa el sistema y por qué MariaDB

El sistema usa **MariaDB 13.0.2**, con el driver de Node **`mysql2`**.

Cuando en la primera etapa escribimos "MySQL", nos referíamos a la familia de
bases de datos relacionales que hablan SQL. Lo que terminó instalado es
MariaDB, que es el mismo motor con otro nombre comercial.

### La diferencia, en corto

MariaDB nació en 2009 como una bifurcación (fork) de MySQL, hecha por los
propios creadores de MySQL, cuando Oracle compró el proyecto. La idea era
mantener el mismo lenguaje, el mismo protocolo de red y la misma forma de
usarlo, pero con licencia libre (GPL).

En la práctica eso significa que:

- **El SQL es el mismo.** `CREATE TABLE`, `SELECT`, `JOIN`, `TRANSACTION`,
  todo funciona igual. Las consultas del proyecto no distinguen uno del otro.
- **El driver es el mismo.** `mysql2` se conecta a MariaDB sin cambiar una
  línea, porque el protocolo de red es compatible.
- **El cliente de consola también.** En esta máquina, `/usr/bin/mysql` es un
  alias del cliente de MariaDB: al ejecutarlo avisa
  `Deprecated program name... use '/usr/bin/mariadb' instead`. Es el mismo
  programa con otro nombre.

### Por qué no instalamos MySQL

Porque en EndeavourOS (Arch) **no hay un paquete `mysql` separado**: el
paquete de la familia es `mariadb`, y es el que está en los repositorios
oficiales. Lo verificamos con:

```bash
pacman -Ss "^mysql$"     # no devuelve ningún paquete llamado mysql
pacman -Qi mariadb       # "Fast SQL database server, derived from MySQL"
```

Instalar MySQL "de verdad" implicaría compilarlo o usar el repositorio de
Oracle, que es más pesado y no aporta nada para un trabajo práctico. MariaDB
es la opción natural en Linux y la que cualquier profesor va a reconocer como
"MySQL".

### Cómo lo explicamos en la defensa

> "En la etapa 1 pusimos MySQL porque es el motor relacional que conocíamos.
> Al implementar usamos MariaDB, que es la bifurcación libre de MySQL: mismo
> lenguaje SQL, mismo protocolo y mismo driver. El cambio no afecta al
> sistema, y en Linux es el paquete estándar de la familia."

No es un cambio de tecnología: es el mismo motor con otro nombre.

---

## 2. Cómo está organizada

La base se llama `libreria_db` y tiene **7 tablas**:

```
usuarios          id, nombre, email (único), password (hash), rol, creado_en
categorias        id, nombre (único)
libros            id, titulo, autor, descripcion, precio, stock, categoria_id, creado_en
carritos          id, usuario_id, creado_en
carrito_items     id, carrito_id, libro_id, cantidad, precio
pedidos           id, usuario_id, total, estado, creado_en
pedido_items      id, pedido_id, libro_id, cantidad, precio
```

Relaciones:

- un **usuario** tiene muchos **carritos** y muchos **pedidos**;
- un **carrito** tiene muchos **carrito_items**, y cada ítem apunta a un **libro**;
- un **pedido** tiene muchos **pedido_items**, y cada ítem apunta a un **libro**;
- una **categoría** agrupa muchos **libros**.

El diagrama está en `documentacion/diagramas/modelo-er.png` y se regenera con
`python3 herramientas/generar-diagramas.py`.

### Detalles que importan

- **`password` guarda un hash, no la contraseña.** El servidor usa `bcrypt`;
  la clave `12345678` se guarda como una cadena que empieza con `$2b$10$`.
  Nadie puede leer la contraseña original desde la base.
- **`rol` es un `ENUM('usuario','gerente')`.** No hay tabla de permisos: para
  este proyecto alcanza con dos valores.
- **`estado` del pedido es `ENUM('pendiente','pagado','cancelado')`.** El
  panel suma ventas sólo de los `pagado`.
- **`pedido_items.precio` guarda el precio del momento de la compra.** Si
  mañana sube el precio del libro, el pedido viejo conserva el precio que se
  pagó. Por eso el precio se copia y no se lee del libro.
- **`ON DELETE SET NULL` / `CASCADE`**: si se borra una categoría, los libros
  quedan sin categoría (`SET NULL`); si se borra un pedido, sus ítems se van
  con él (`CASCADE`).

---

## 3. Cómo prenderla (de cero)

### 3.1 Arrancar el motor

```bash
sudo systemctl start mariadb     # prender ahora
sudo systemctl enable mariadb    # prender también al iniciar la máquina
systemctl status mariadb         # tiene que decir "active (running)"
```

Si dice `inactive`, la base no está corriendo. El servidor Node igual arranca,
pero avisa `No hay MySQL respondiendo` y toda consulta falla: la página abre y
no trae datos.

### 3.2 Configurar la conexión

El servidor lee los datos de `server/.env`. Ese archivo **no está en GitHub**
(tiene la contraseña y el secreto de los tokens). Se crea copiando la
plantilla:

```bash
cd server
cp .env.example .env
```

y completando:

```
DB_HOST=localhost
DB_PORT=3306
DB_USER=<usuario de la base>
DB_PASSWORD=<contraseña>
DB_NAME=libreria_db
JWT_SECRET=<cadena larga y distinta>
PORT=3000
```

`JWT_SECRET` es obligatorio: sin esa variable el servidor no arranca, a
propósito.

### 3.3 Crear la base y las tablas

No hace falta escribir `CREATE DATABASE`. La primera vez que arranca, el
servidor ejecuta `inicializar()` (en `server/database.js`), que:

1. crea la base `libreria_db` si no existe;
2. crea las 7 tablas si no existen;
3. carga las 8 categorías por defecto;
4. crea los dos usuarios de prueba (`admin@libreria.com` y
   `usuario@test.com`, ambos con `12345678`).

Para que la base tenga libros:

```bash
cd server
npm install        # sólo la primera vez
npm run seed       # carga los 15 libros del catálogo
```

`npm run seed` es **idempotente**: si se corre dos veces no duplica nada.
La segunda corrida imprime `Seed: 0 creados, 15 ya existían`.

### 3.4 Levantar la aplicación

```bash
cd server
npm start
```

Tiene que imprimir `Servidor backend corriendo en http://localhost:3000`.
Ahí se abre el navegador.

### 3.5 Apagarla

```bash
# en la terminal donde corre npm start: Ctrl + C
sudo systemctl stop mariadb     # sólo si hace falta apagar el motor
```

---

## 4. Cómo mirar los datos

Con el motor prendido, desde una terminal:

```bash
mariadb -u <usuario> -p libreria_db
```

Pide la contraseña y abre una consola SQL. Adentro:

```sql
SHOW TABLES;
SELECT id, titulo, autor, stock FROM libros ORDER BY id;
SELECT COUNT(*) FROM pedidos;
DESCRIBE libros;
```

Para salir: `exit` (o `Ctrl + D`).

También se puede mandar una consulta suelta sin entrar a la consola:

```bash
mariadb -u <usuario> -p libreria_db -e "SELECT titulo, stock FROM libros WHERE stock = 0;"
```

---

## 5. Cómo hacer un cambio y que se vea en el HTML

Este es el recorrido completo. Ejemplo: agregar el **año de publicación** de
cada libro.

### Paso 1 — Cambiar la tabla

`inicializar()` usa `CREATE TABLE IF NOT EXISTS`: si la tabla ya existe, **no
la modifica**. Entonces, en una base que ya tiene datos, hay que aplicar el
cambio a mano:

```sql
ALTER TABLE libros ADD COLUMN anio INT NULL AFTER autor;
```

Y además hay que agregar esa misma columna al `CREATE TABLE` de
`server/database.js`, para que una instalación nueva ya nazca con ella. Los
dos lugares tienen que coincidir.

> Si el cambio es más grande (renombrar una columna, cambiar un tipo), se hace
> con `ALTER TABLE ... CHANGE` o `MODIFY`. No hay sistema de migraciones: el
> proyecto es chico y el esquema vive en un solo archivo.

### Paso 2 — Tocar la API

En `server/index.js`, la ruta que devuelve libros es `GET /api/libros`. Hay
que sumar `anio` al `SELECT` y al `INSERT`/`UPDATE` del alta. Sin esto, la
columna existe en la base pero el servidor no la manda.

### Paso 3 — Tocar el frontend

En `frontend/js/tienda.js` o `frontend/js/admin.js`, mostrar el campo nuevo
donde corresponda. El frontend recibe JSON; si la API no lo manda, no hay
nada que mostrar.

### Paso 4 — Reiniciar el servidor

Node **no recarga solo**. Después de tocar `server/*.js`:

```bash
# Ctrl + C en la terminal del servidor
npm start
```

El frontend tampoco se cachea de forma agresiva, pero si el navegador muestra
la versión vieja, `Ctrl + F5` fuerza la recarga.

### Resumen del circuito

```
MariaDB (tabla)  →  server/index.js (consulta)  →  JSON  →  frontend/js/*.js (pantalla)
```

Si falta un eslabón, el dato no aparece. Es el error más común: cambiar la
base y olvidarse de la consulta, o cambiar la consulta y no reiniciar Node.

---

## 6. Por qué el HTML no abre con doble clic

Si se abre `frontend/index.html` haciendo doble clic, la página carga pero
**no trae datos**. No es un error: es cómo está armado.

Dos motivos:

1. El HTML carga `js/tienda.js` con `<script type="module">`. Los módulos ES
   no se cargan desde `file://` por seguridad del navegador.
2. El JavaScript pide los datos con `fetch('/api/libros')`, una ruta
   **relativa**. Sin un servidor de origen no hay a quién preguntarle.

La solución ya está puesta: `server/index.js` sirve la carpeta `frontend/`
con `express.static`, así que al entrar a `http://localhost:3000` el HTML y
la API viven en el mismo origen y todo funciona.

**Regla práctica:** el sistema se abre siempre con `npm start`, nunca con
doble clic en el archivo.

---

## 7. Copia de seguridad y restauración

Guardar la base completa en un archivo:

```bash
mariadb-dump -u <usuario> -p libreria_db > respaldo.sql
```

Restaurarla:

```bash
mariadb -u <usuario> -p libreria_db < respaldo.sql
```

El archivo `respaldo.sql` contiene las tablas y los datos. No contiene el
`.env`, así que la contraseña no queda adentro.

---

## 8. Problemas comunes

| síntoma | causa | solución |
|---|---|---|
| `No hay MySQL respondiendo en localhost:3306` | el motor está apagado | `sudo systemctl start mariadb` |
| `Access denied for user` | usuario o contraseña mal en `server/.env` | revisar `DB_USER` y `DB_PASSWORD` |
| `Unknown database 'libreria_db'` | nunca arrancó el servidor | `npm start` una vez (crea la base) |
| El catálogo aparece vacío | faltan libros | `npm run seed` |
| `JWT_SECRET no está definido` | falta la variable en `.env` | agregarla (ver `server/.env.example`) |
| Cambié la base y no se ve | Node no se reinició | `Ctrl + C` y `npm start` |
| El HTML abre pero no carga datos | se abrió con doble clic | entrar por `http://localhost:3000` |

---

## 9. Reiniciar la demo

Después de una prueba de humo o de una compra de muestra, la base queda con
pedidos y stock bajado. Para volver al estado de entrega:

```bash
cd server
npm run demo:limpiar
```

Borra pedidos y carritos, y repone el stock de los 15 libros al valor del
catálogo. No toca usuarios ni categorías.
