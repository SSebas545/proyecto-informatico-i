# Experimental / archivo

Acá va lo que **no forma parte de la entrega**: fuentes y exportaciones viejas de
los diagramas, planillas de trabajo y el script que se usaba antes para
exportar draw.io.

Nada de esto se borró. Si en la defensa alguien pregunta por el proceso, están
los archivos originales.

| archivo | qué es | por qué no va |
|---|---|---|
| `Modelo_ER.drawio` / `.png` / `.svg` | primer intento del modelo entidad-relación | tenía errores y no coincidía con el esquema final de 7 tablas |
| `Proyecto-informatico-1-Entidad-Relacion.png` | export viejo con las etiquetas HTML sin renderizar | ilegible |
| `Kanban.drawio` / `.png` / `.svg` | tablero de la etapa 1 | la entrega de la etapa 3 no lo pide |
| `Casos de Uso.drawio` / `.svg` / `.drawio.png` | fuente y exports de la etapa 2 | el PNG final está en `documentacion/diagramas/casos-de-uso.png` |
| `Casos de Uso (casos_de_uso).drawio.png` | duplicado exacto del anterior | sobraba un archivo repetido |
| `Casos_de_Uso_lib.drawio` | archivo de 417 B, una sola forma | quedó a medias |
| `kanban_y_backlog.xlsx` | planilla de planificación | herramienta de trabajo, no entregable |
| `exportar-diagramas.sh` | exportaba los `.drawio` a PNG/SVG | lo reemplazó `herramientas/generar-diagramas.py` |

Los diagramas que sí se entregan están en `documentacion/diagramas/` y se
regeneran con:

```bash
python3 herramientas/generar-diagramas.py
```
