// Deja la base en el estado de la demo: catálogo completo, stock del catálogo
// y sin pedidos de prueba.
//
// Sirve después de correr `herramientas/prueba-playwright.cjs`, que compra un
// libro y deja un pedido. No toca usuarios ni categorías.
//
// Uso: npm run demo:limpiar
const { query, inicializar, cerrarPool } = require('./database');
const { LIBROS } = require('./seed-libros');

async function limpiar() {
  await inicializar();

  // El orden importa: primero los hijos, después los padres.
  await query('DELETE FROM pedido_items');
  await query('DELETE FROM pedidos');
  await query('DELETE FROM carrito_items');
  await query('DELETE FROM carritos');

  // El stock vuelve al valor del catálogo, incluso si una prueba lo bajó.
  let repuestos = 0;
  for (const libro of LIBROS) {
    const [result] = await query(
      'UPDATE libros SET stock = ? WHERE titulo = ? AND stock <> ?',
      [libro.stock, libro.titulo, libro.stock]
    );
    repuestos += result.affectedRows;
  }

  const [libros] = await query('SELECT COUNT(*) AS n FROM libros');
  console.log(
    `Demo limpia: 0 pedidos, 0 carritos, ${repuestos} libros con stock repuesto, ${libros[0].n} en catálogo.`
  );
}

limpiar()
  .catch((error) => {
    console.error('Falló la limpieza:', error.message);
    process.exitCode = 1;
  })
  .finally(() => cerrarPool());
