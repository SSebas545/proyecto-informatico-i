# Checklist de entrega — Etapa 3

Qué subir a Classroom, en qué orden y qué no subir. Está pensado para que
cualquiera de los cinco pueda armar el paquete sin preguntar.

---

## 1. Antes de subir nada

Correr estos comandos y confirmar que dan lo que dice al lado:

```bash
cd server && npm test
# 65 tests, 65 pass, 0 fail

npm run seed
# Seed: 0 creados, 15 ya existían, total en catálogo: 15

systemctl status mariadb
# active (running)

npm start
# Servidor backend corriendo en http://localhost:3000
```

Con el servidor levantado, abrir `http://localhost:3000` y comprobar:

- [ ] La tienda muestra 15 libros.
- [ ] El login funciona con `admin@libreria.com` / `12345678`.
- [ ] El panel abre y muestra los indicadores.
- [ ] Una compra de prueba termina en "Compra confirmada".

Después de la prueba:

```bash
npm run demo:limpiar
# 0 pedidos, stock del catálogo repuesto
```

---

## 2. Qué se sube

### 2.1 Documento principal

| archivo | qué es |
|---|---|
| `documentacion/Entrega_Etapa3.md` | la entrega formal de la etapa 3 |

Se pega en Google Docs igual que las dos entregas anteriores (texto plano,
portada, índice y separadores). Los diagramas se insertan en los lugares
marcados con `[Diagrama: ...]`.

### 2.2 Diagramas (van dentro del documento)

| archivo | dónde va |
|---|---|
| `documentacion/diagramas/arquitectura.png` | sección 3 |
| `documentacion/diagramas/modelo-er.png` | sección 5 |
| `documentacion/diagramas/flujo-compra.png` | sección 7.1 |
| `documentacion/diagramas/flujo-gestion.png` | sección 7.2 |
| `documentacion/diagramas/casos-de-uso.png` | sección 6.3 (mejor en página horizontal: es muy ancho) |

### 2.3 Anexos

| archivo | para qué |
|---|---|
| `documentacion/Manual_de_Usuario.md` | manual de uso |
| `documentacion/Matriz_Trazabilidad.md` | cada CU con su pantalla o ruta |
| `documentacion/Presupuesto.md` | costos del proyecto |
| `documentacion/capturas/*.png` | evidencia de la prueba de humo |

### 2.4 Código

Si la consigna pide el código, se sube el repositorio o un ZIP **sin**
`node_modules` y **sin** `server/.env`:

```
frontend/
server/            (sin node_modules ni .env)
documentacion/
casos_de_uso/
wireframes/
herramientas/
experimental/      (opcional: muestra el proceso)
README.md
```

Link del repositorio: `https://github.com/SSebas545/proyecto-informatico-i`

---

## 3. Qué NO se sube

- `server/node_modules/` — pesa cientos de MB y se reinstala con `npm install`.
- `server/.env` — tiene la contraseña de la base y el `JWT_SECRET`.
- `server/.env.bak-*` — respaldos con los mismos secretos.
- Archivos temporales, capturas de pantalla sueltas o pruebas personales.

---

## 4. Cómo armar el PDF (si se pide PDF)

No hay `pandoc` instalado. El camino probado es el de las entregas anteriores:

1. Abrir Google Docs y crear un documento en blanco.
2. Pegar el contenido de `Entrega_Etapa3.md`.
3. Aplicar el formato: título en negrita, secciones en mayúsculas, fuente
   monoespaciada para los separadores (`═══`).
4. Insertar los cinco PNG en los lugares marcados.
5. `Archivo → Descargar → PDF`.

El resultado se llama `Entrega_Etapa3.pdf`.

---

## 5. Orden sugerido de subida

1. `Entrega_Etapa3.pdf` (o el documento de Google Docs compartido).
2. `Manual_de_Usuario.md` o su PDF.
3. `Matriz_Trazabilidad.md`.
4. `Presupuesto.md`.
5. Capturas de evidencia (si el campo lo permite).
6. Link del repositorio (si el campo lo permite).

Si Classroom tiene **un solo campo**, se sube un ZIP con todo y el link del
repositorio adentro de un `LEEME.txt`.

---

## 6. Verificación final del repositorio

```bash
git status -sb          # ## main...origin/main, sin cambios pendientes
git log --oneline -1    # el merge de la etapa 3
git ls-files | grep -c "\.env$"   # 0
```

El repositorio tiene que quedar limpio y en `main`. Si hay cambios sin
commitear, no se sube el ZIP: primero se commitea.
