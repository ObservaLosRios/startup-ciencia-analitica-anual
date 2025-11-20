# Startup Ciencia · ETL + Visualizaciones

Este repositorio reúne dos componentes complementarios:

1. **Pipeline ETL reproducible** para limpiar y enriquecer el dataset Observa Startup Ciencia (2021-2025).
2. **Plantilla web de visualizaciones** en `docs/` que muestra los indicadores clave (proyectos/año, monto promedio y treemap de montos) usando Highcharts.

## Estructura principal
```
config/                 # Parámetros de ejecución del ETL
data/raw/               # Fuentes originales (no se modifican)
data/processed/         # Salidas del ETL: tablas limpias y enriquecidas
docs/                   # Visualizaciones HTML listas para publicar
notebooks/              # Exploración y generación auxiliar de datos
scripts/                # Wrappers y comandos shell (p.ej. run_etl.sh)
src/                    # Código Python del pipeline y CLI
tests/                  # Pruebas automatizadas (pytest)
```

## Cómo ejecutar el ETL
1. Crear y activar un entorno virtual: `python -m venv .venv && source .venv/bin/activate`.
2. Instalar dependencias: `pip install -r requirements.txt`.
3. Correr la tubería: `python -m src.cli.run_etl --config config/settings.yaml`.
4. Revisar las salidas en `data/processed/` (`projects_clean.csv`, `projects_enriched.csv`, etc.).
5. Validar con `pytest` si necesitas asegurar transformaciones.

## Visualizaciones incluidas
Los HTML en `docs/` ya consumen los datos procesados y funcionan de forma estática:

- `docs/index.html`: landing con navegación que integra las tres gráficas Highcharts.
- `docs/proyectos_por_ano.html`: gráfico de columnas para el conteo anual.
- `docs/monto_promedio_anual.html`: línea con montos promedio solicitados.
- `docs/treemap_basico.html`: treemap interactivo año → fuente → proyecto.

### Cómo visualizar
Abrir cualquier HTML directamente en el navegador (doble clic o `python -m http.server` en la carpeta `docs/`).
`docs/index.html` centraliza todas las visualizaciones y usa los recursos incluidos (Highcharts CDN + `treemap_data.js`).

## Recursos adicionales
- `notebooks/observa_basico.ipynb`: notebook para revisar cálculos y generar exports.
- `scripts/run_etl.sh`: ejemplo de ejecución automatizada.
- `treemap_data.js`: jerarquía precalculada que alimenta el treemap.

Para más detalles de diseño del pipeline, consulta `docs/etl_design.md` (si corresponde) y los comentarios en `src/etl/`.
