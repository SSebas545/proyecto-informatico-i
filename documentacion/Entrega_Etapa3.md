Proyecto informático
Trabajo Práctico N°1

Alumnos: Sebastian Rivero
         Tomas Palomino
         Santiago Huamani
         Santiago Angeles
         Benjamin Rozich

División: 4to 2da computación

Profesor: Nestor Reyna

Ciclo lectivo: 2026

Grupo: Los Patismos

═══════════════════════════════════════════════════════════════════════════════

                              Tercera etapa

═══════════════════════════════════════════════════════════════════════════════

ÍNDICE

1. Introducción
2. Objetivos de la etapa
3. Arquitectura del sistema
4. Stack tecnológico
   4.1 Stack declarado en la primera etapa
   4.2 Stack definitivo
   4.3 Desvío: de MySQL a MariaDB
5. Modelo de datos
   5.1 Entidades
   5.2 Relaciones
   5.3 Decisiones de diseño
6. Funcionalidades implementadas
   6.1 Recorrido del comprador
   6.2 Recorrido del gerente
   6.3 Casos de uso y trazabilidad
7. Diagramas de flujo
   7.1 Flujo de compra
   7.2 Flujo de gestión
8. Catálogo de ejemplo
9. Pruebas realizadas
   9.1 Pruebas automáticas de la API
   9.2 Prueba de humo con navegador
10. Manual de usuario
11. Pendientes declarados
12. Conclusiones

═══════════════════════════════════════════════════════════════════════════════

1. INTRODUCCIÓN

En esta tercera etapa se presenta el sistema de gestión de librería "Los
Patismos" ya construido y funcionando. Las dos etapas anteriores definieron el
problema, los recursos, el backlog, los wireframes y los casos de uso; esta
etapa los convierte en una aplicación real que se abre en el navegador y
trabaja contra una base de datos.

El sistema digitaliza dos recorridos de la librería. El primero es el del
comprador: buscar un libro, filtrarlo por categoría o disponibilidad, abrir su
ficha, armar un carrito y confirmar la compra. El segundo es el del gerente:
ver los indicadores del negocio, revisar las alertas de stock, actualizar el
inventario, dar de alta libros y categorías y administrar los roles de las
cuentas.

La entrega incluye el código fuente completo, la base de datos con un catálogo
de ejemplo, los diagramas definitivos, el manual de usuario, la matriz de
trazabilidad y el presupuesto del proyecto.

═══════════════════════════════════════════════════════════════════════════════

2. OBJETIVOS DE LA ETAPA

Los objetivos planteados para esta etapa fueron:

• Implementar el sistema completo con las dos vistas definidas en la etapa 2.
• Construir la base de datos relacional que sostiene el catálogo, los carritos
  y los pedidos.
• Conectar el frontend con el backend y el backend con la base de datos.
• Verificar el funcionamiento con pruebas automáticas y con una prueba de
  recorrido en un navegador real.
• Documentar el sistema para que pueda instalarse, usarse y defenderse.
• Revisar que el stack declarado en la primera etapa se cumpla, y explicar
  cualquier diferencia.

Cada uno de estos objetivos tiene una verificación concreta, que se detalla en
la sección 9.

═══════════════════════════════════════════════════════════════════════════════

3. ARQUITECTURA DEL SISTEMA

El sistema se organiza en tres capas, todas ejecutándose en la misma máquina.

La primera capa es el navegador. Muestra dos páginas construidas con HTML5,
CSS3 y JavaScript en módulos: la tienda (index.html) y el panel del gerente
(admin.html). El navegador no guarda datos: pide todo al servidor.

La segunda capa es el servidor, escrito en Node.js con el framework Express.
Cumple dos funciones. Por un lado atiende la API: recibe las peticiones del
navegador, valida los datos, verifica la sesión y consulta la base. Por el
otro sirve los archivos del frontend, de modo que la página y la API comparten
el mismo origen.

La tercera capa es la base de datos MariaDB, que guarda la información en
siete tablas relacionadas.

El recorrido de un dato es siempre el mismo: el JavaScript del navegador hace
una petición HTTP a la API, el servidor ejecuta una consulta SQL, la base
responde y el servidor devuelve el resultado en formato JSON. El navegador lo
recibe y vuelve a dibujar la pantalla.

[Diagrama: diagramas/arquitectura.png]

Ventajas de esta arquitectura para un proyecto educativo:

• Cada capa se puede explicar por separado.
• No hay dependencias externas ni servicios pagos.
• El mismo servidor sirve la página y la API, así que no hay problemas de
  permisos entre orígenes distintos (CORS).
• Si mañana se quisiera publicar en internet, sólo habría que mover el
  servidor y la base a un hosting; el código no cambia.

═══════════════════════════════════════════════════════════════════════════════

4. STACK TECNOLÓGICO

───────────────────────────────────────────────────────────────────────────────
4.1 STACK DECLARADO EN LA PRIMERA ETAPA
───────────────────────────────────────────────────────────────────────────────

En la evaluación de recursos de la primera etapa se declaró el siguiente
software:

• Visual Studio Code (entorno de desarrollo)
• HTML5, CSS3 y JavaScript (frontend)
• Node.js (entorno de ejecución del backend)
• MySQL (sistema de gestión de bases de datos)
• Git y GitHub (control de versiones)

───────────────────────────────────────────────────────────────────────────────
4.2 STACK DEFINITIVO
───────────────────────────────────────────────────────────────────────────────

El sistema entregado usa:

• HTML5 y CSS3 para la estructura y el estilo de las dos páginas.
• JavaScript con módulos ES para la lógica del navegador, sin frameworks ni
  herramientas de compilación.
• Node.js 26 como entorno de ejecución del servidor.
• Express 5 como framework del servidor y de la API.
• MariaDB 13.0.2 como motor de base de datos.
• El driver mysql2 para conectar Node con la base.
• JSON Web Tokens (JWT) para la sesión y bcrypt para las contraseñas.
• Git y GitHub para el control de versiones.
• Visual Studio Code como editor.

Se cumple todo lo declarado, con una sola diferencia: donde decía MySQL, el
sistema corre sobre MariaDB.

───────────────────────────────────────────────────────────────────────────────
4.3 DESVÍO: DE MySQL A MariaDB
───────────────────────────────────────────────────────────────────────────────

La primera etapa declaró MySQL como sistema de gestión de bases de datos. La
implementación se hizo sobre MariaDB. No se trata de un cambio de tecnología,
sino del mismo motor con otro nombre comercial.

MariaDB nació en 2009 como una bifurcación libre de MySQL, realizada por los
propios creadores del proyecto original. Mantiene el mismo lenguaje SQL, el
mismo protocolo de red y la misma forma de conectarse. Por eso:

• Las consultas escritas para MySQL funcionan sin cambios en MariaDB.
• El driver mysql2 se conecta a MariaDB sin modificar una línea.
• El cliente de consola mysql de esta máquina es, en realidad, el cliente de
  MariaDB: al ejecutarlo avisa que el nombre "mysql" está en desuso y sugiere
  usar "mariadb".

La razón práctica es el sistema operativo. En EndeavourOS (Arch Linux) no
existe un paquete llamado mysql: el paquete de la familia es mariadb, y es el
que está en los repositorios oficiales. Instalar MySQL propietario habría
requerido compilarlo o agregar un repositorio externo, sin ninguna ventaja
para el proyecto.

Cómo se explica en la defensa:

"En la etapa 1 pusimos MySQL porque es el motor relacional que conocíamos. Al
implementar usamos MariaDB, que es la bifurcación libre de MySQL: mismo
lenguaje, mismo protocolo y mismo driver. En Linux es el paquete estándar de
la familia y el sistema funciona igual."

La verificación concreta es que el servidor se conecta con el driver mysql2 y
las 65 pruebas automáticas pasan sin adaptar ninguna consulta.

═══════════════════════════════════════════════════════════════════════════════

5. MODELO DE DATOS

La base se llama libreria_db y tiene siete tablas. El diagrama definitivo está
en diagramas/modelo-er.png y se genera con el script
herramientas/generar-diagramas.py, de modo que siempre coincide con el código.

───────────────────────────────────────────────────────────────────────────────
5.1 ENTIDADES
───────────────────────────────────────────────────────────────────────────────

usuarios
Guarda las cuentas del sistema. Campos: id, nombre, email (único), password,
rol y fecha de creación. El rol es un valor entre "usuario" y "gerente". La
contraseña no se guarda en texto plano: se guarda un hash de bcrypt.

categorias
Agrupa los libros por género o tema. Campos: id y nombre (único). El sistema
crea ocho categorías por defecto: Ficción, Arte, Tecnología, Ingeniería,
Infantil, Terror, Deportes y Otros.

libros
Es el catálogo. Campos: id, título, autor, descripción, precio, stock, la
categoría a la que pertenece y fecha de creación.

carritos
Representa el carrito abierto de un usuario. Campos: id, usuario y fecha de
creación.

carrito_items
Son los libros cargados en un carrito. Campos: id, carrito, libro, cantidad y
precio unitario.

pedidos
Es la compra confirmada. Campos: id, usuario, total, estado y fecha. El estado
puede ser "pendiente", "pagado" o "cancelado".

pedido_items
Son los libros de un pedido. Campos: id, pedido, libro, cantidad y precio
unitario.

───────────────────────────────────────────────────────────────────────────────
5.2 RELACIONES
───────────────────────────────────────────────────────────────────────────────

• Un usuario tiene muchos carritos.
• Un usuario tiene muchos pedidos.
• Un carrito tiene muchos carrito_items.
• Un pedido tiene muchos pedido_items.
• Una categoría agrupa muchos libros.
• Un libro puede aparecer en muchos carrito_items y en muchos pedido_items.

Las claves foráneas mantienen la coherencia: si se borra una categoría, los
libros quedan sin categoría en lugar de desaparecer; si se borra un pedido,
sus ítems se borran con él.

───────────────────────────────────────────────────────────────────────────────
5.3 DECISIONES DE DISEÑO
───────────────────────────────────────────────────────────────────────────────

Tres decisiones merecen explicarse.

La primera es que el precio se copia al ítem del pedido. El pedido guarda el
precio que se pagó en ese momento, no una referencia al precio actual del
libro. Si mañana el libro sube de precio, el pedido viejo conserva su importe.
Eso es lo que hace cualquier sistema de ventas.

La segunda es que la compra se ejecuta dentro de una transacción. Crear el
pedido, copiar los ítems y descontar el stock ocurre como un solo bloque: si
un paso falla, se deshace todo. Así no queda un pedido sin stock descontado ni
un stock descontado sin pedido.

La tercera es que no hay tabla de permisos. El rol es un campo de la tabla de
usuarios, con dos valores. Para un sistema de dos perfiles alcanza, y evita
complejidad que no se pide.

═══════════════════════════════════════════════════════════════════════════════

6. FUNCIONALIDADES IMPLEMENTADAS

El sistema tiene 24 rutas de API: 21 en el archivo principal del servidor y 3
en módulos separados para usuarios y recomendaciones. Cada pantalla del
frontend usa un subconjunto de esas rutas.

───────────────────────────────────────────────────────────────────────────────
6.1 RECORRIDO DEL COMPRADOR
───────────────────────────────────────────────────────────────────────────────

El comprador puede:

• Crear una cuenta e iniciar sesión.
• Ver el catálogo completo de libros.
• Buscar por título o autor.
• Filtrar por categoría y por disponibilidad (todos, en stock, sin stock).
• Abrir la ficha de un libro con autor, categoría, descripción, precio y
  stock.
• Agregar libros al carrito, cambiar cantidades y quitarlos.
• Confirmar la compra, que genera el pedido y descuenta el stock.

Si un libro no tiene stock, el botón de compra aparece deshabilitado. Si otro
usuario compró el último ejemplar mientras tanto, el sistema avisa y no
descuenta nada.

───────────────────────────────────────────────────────────────────────────────
6.2 RECORRIDO DEL GERENTE
───────────────────────────────────────────────────────────────────────────────

El gerente, además de lo anterior, puede:

• Ver cinco indicadores: títulos en catálogo, con stock, sin stock, con stock
  bajo y ventas de los pedidos pagados.
• Ver las alertas de stock bajo (menos de cinco ejemplares).
• Actualizar el stock de cualquier libro del inventario.
• Dar de alta libros nuevos.
• Dar de alta categorías nuevas.
• Listar las cuentas y cambiar su rol entre usuario y gerente.

El panel sólo responde a una sesión con rol gerente. Con una cuenta de
comprador, el panel queda bloqueado en el servidor, no sólo oculto en la
pantalla.

───────────────────────────────────────────────────────────────────────────────
6.3 CASOS DE USO Y TRAZABILIDAD
───────────────────────────────────────────────────────────────────────────────

Los 17 casos de uso definidos en la etapa 2 están implementados o declarados
como derivados. La correspondencia entre cada caso de uso y su pantalla o ruta
de API está en documentacion/Matriz_Trazabilidad.md, que también indica los
tres puntos que quedaron fuera de esta versión.

[Diagrama: diagramas/casos-de-uso.png]

═══════════════════════════════════════════════════════════════════════════════

7. DIAGRAMAS DE FLUJO

Los dos recorridos principales se documentan con diagramas de flujo. Se
generan con el mismo script que el modelo de datos, así que se pueden
actualizar sin depender de una herramienta externa.

───────────────────────────────────────────────────────────────────────────────
7.1 FLUJO DE COMPRA
───────────────────────────────────────────────────────────────────────────────

El comprador agrega libros al carrito, los revisa y confirma. La API verifica
la sesión y que el carrito no esté vacío. Después controla que haya stock de
cada libro: si falta alguno, responde con un aviso y no descuenta nada.

Si hay stock, abre una transacción, crea el pedido, copia los ítems y
descuenta las unidades. Si algo falla en ese bloque, hace rollback y todo
vuelve atrás. Si todo sale bien, confirma los cambios, vacía el carrito y
muestra el mensaje de compra confirmada.

[Diagrama: diagramas/flujo-compra.png]

───────────────────────────────────────────────────────────────────────────────
7.2 FLUJO DE GESTIÓN
───────────────────────────────────────────────────────────────────────────────

El gerente inicia sesión y el servidor verifica su rol en el token. Si el rol
no es gerente, el panel queda bloqueado. Si es gerente, accede a los
indicadores y a las alertas, y desde ahí elige una acción: cambiar el stock de
un libro, dar de alta un libro, dar de alta una categoría o cambiar el rol de
una cuenta.

Cada acción es una ruta de la API que valida los datos, escribe en la base y
devuelve el dato actualizado. El panel vuelve a dibujar la tabla con el
resultado.

[Diagrama: diagramas/flujo-gestion.png]

═══════════════════════════════════════════════════════════════════════════════

8. CATÁLOGO DE EJEMPLO

La base se entrega con 15 libros conocidos, cargados por el comando
"npm run seed". La intención es que cualquier persona que abra el sistema
reconozca los títulos y pueda probar una búsqueda real.

Los títulos son:

• El Señor de los Anillos, de J.R.R. Tolkien
• Cien Años de Soledad, de Gabriel García Márquez
• Ficciones, de Jorge Luis Borges
• Rayuela, de Julio Cortázar
• 1984, de George Orwell
• Don Quijote de la Mancha, de Miguel de Cervantes
• El nombre de la rosa, de Umberto Eco
• It, de Stephen King
• Historia del arte, de E.H. Gombrich
• El mundo de las formas, de Wucius Wong
• JavaScript: The Good Parts, de Douglas Crockford
• Bases de datos relacionales, de C.J. Date
• Estructuras de datos en C, de Aaron Tenenbaum
• El principito, de Antoine de Saint-Exupéry
• El arte de la guerra, de Sun Tzu

Catorce tienen stock disponible. El arte de la guerra queda en cero a
propósito, para poder mostrar el estado "sin stock" y el botón de compra
deshabilitado sin tener que romper el catálogo durante la demostración.

El comando de carga es idempotente: si se ejecuta dos veces, no duplica
libros. La segunda corrida informa "0 creados, 15 ya existían".

═══════════════════════════════════════════════════════════════════════════════

9. PRUEBAS REALIZADAS

───────────────────────────────────────────────────────────────────────────────
9.1 PRUEBAS AUTOMÁTICAS DE LA API
───────────────────────────────────────────────────────────────────────────────

El servidor tiene 65 pruebas automáticas organizadas en 9 grupos. Se ejecutan
con:

    cd server
    npm test

Las pruebas cubren el arranque del servidor, el login y el registro, la
consulta y el alta de libros, el carrito, la compra con y sin stock, los
permisos del panel, la gestión de usuarios y las recomendaciones.

Resultado de la última ejecución:

    tests 65
    suites 9
    pass 65
    fail 0

Las pruebas no necesitan MySQL: reemplazan la base por una versión simulada y
ejercitan el servidor real. Así se puede verificar la lógica sin depender del
motor.

───────────────────────────────────────────────────────────────────────────────
9.2 PRUEBA DE HUMO CON NAVEGADOR
───────────────────────────────────────────────────────────────────────────────

Además de las pruebas de la API, hay una prueba de recorrido con un navegador
real (Playwright). Recorre 11 pasos: abre el catálogo, busca, filtra, abre una
ficha, agrega al carrito, inicia sesión, compra, verifica el descuento de
stock, entra al panel del gerente y comprueba los indicadores.

Se ejecuta con el servidor levantado:

    node herramientas/prueba-playwright.cjs

Los 11 pasos pasan en verde. La prueba repone el stock del libro que compró,
así que se puede repetir sin vaciar el catálogo.

Las capturas de la última corrida están en documentacion/capturas/.

═══════════════════════════════════════════════════════════════════════════════

10. MANUAL DE USUARIO

El manual completo está en documentacion/Manual_de_Usuario.md. Explica cómo
levantar el sistema, los dos usuarios de prueba, el recorrido del comprador,
el recorrido del gerente y los problemas frecuentes con su solución.

Los datos de acceso son:

• Gerente: admin@libreria.com, contraseña 12345678
• Comprador: usuario@test.com, contraseña 12345678

Para levantar el sistema, desde la carpeta server:

    npm install
    npm run seed
    npm start

Y abrir http://localhost:3000 en el navegador.

═══════════════════════════════════════════════════════════════════════════════

11. PENDIENTES DECLARADOS

Tres puntos quedaron fuera de esta versión. Se declaran porque una entrega
honesta también explica lo que no hizo.

El primero es la pantalla de recomendaciones (CU-07). La API existe y
devuelve hasta seis libros de las categorías de las últimas compras, sin los
ya comprados, pero la tienda todavía no tiene una sección que los muestre.

El segundo es la creación y baja de usuarios desde el panel (CU-12). El
gerente puede listar las cuentas y cambiar su rol, pero no crearlas ni
borrarlas. Cada persona se registra sola, y borrar una cuenta con pedidos
rompería el historial.

El tercero son los préstamos. Se mencionan en el relevamiento inicial, pero no
estaban entre los 17 casos de uso acordados, así que no se implementaron.

Los tres puntos están registrados en documentacion/Matriz_Trazabilidad.md.

═══════════════════════════════════════════════════════════════════════════════

12. CONCLUSIONES

La tercera etapa cierra el proyecto con un sistema que funciona de punta a
punta: un catálogo real en una base de datos, dos perfiles de acceso, una
compra que descuenta stock de forma segura y un panel de gestión para el
dueño de la librería.

El objetivo del relevamiento era reemplazar el cuaderno y la memoria por
información consultable. Eso está cumplido: buscar un libro o saber cuántos
ejemplares quedan lleva segundos y no depende de nadie.

El stack declarado en la primera etapa se cumplió, con la aclaración de
MySQL y MariaDB que se explicó en la sección 4.3. Las decisiones técnicas
fueron las mínimas necesarias: sin frameworks, sin servicios pagos y sin
complejidad que no se pueda defender.

Quedan tres pendientes declarados, todos fuera de los 17 casos de uso
acordados o con la API ya resuelta. Preferimos entregar lo acordado
funcionando y probado antes que prometer más de lo que se puede sostener.

═══════════════════════════════════════════════════════════════════════════════

Fin del documento
