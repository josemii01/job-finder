# Configuración rápida (tu máquina)

Este fichero es una guía local. Lo que ya está hecho en el repo y lo que **solo tú** puedes completar.

## Ya preparado

| Qué | Dónde |
| --- | --- |
| Perfil narrativo | `profile.md` (revisa años, empresas y stack) |
| Criterios formato 05b | `criteria.yaml` (esquema largo; umbral en `limits.fit_threshold`) |
| Plantilla de entorno | `.env` (claves comentadas; opcional memoria 08) |

Comprobar que el YAML carga:

```text
cd job-finder
uv run python -c "from job_finder.infrastructure.storage.criteria import YamlCriteriaSource; from pathlib import Path; print(YamlCriteriaSource(Path('criteria.yaml')).load().limits.fit_threshold)"
```

Debe imprimir tu umbral (p. ej. `65`) sin error.

## Tú: primer uso con LinkedIn

1. Instalar dependencias:

```text
uv sync --group dev
```

2. Abrir Jupyter (opcional pero recomendado):

```text
uv run jupyter lab
```

**No** uses `jupyter lab notebooks/daily_shortlist.ipynb`: Jupyter toma `notebooks/` como raíz y el notebook “desaparece”. Si Jupyter ya corre, abre Chrome:

```text
uv run python scripts/open_lab.py
```

El paso 2 abre Chrome dedicado en **LinkedIn login**. Si imprime `session already valid`, no abre ventana: pasa directo al listado.

3. **Celda 1:** `bootstrap.check_local_files()`.

4. **Celda 2 — primer login (una vez):** `bootstrap.first_login()`  
   Inicia sesión en LinkedIn **a mano** en la ventana que abre (`data/chrome-profile/`). Cierra Chrome cuando termines.

5. **Celda 3 (listar):** `bootstrap.list_daily_shortlist()`. Abre Chrome dedicado si no hay uno listo; **no cierres** la ventana hasta que termine la celda.

6. **Celda 4:** muestra el resumen de la pasada y el resultado (o mensaje si está vacía).

7. **Celda 5 (opcional):** la celda imprime `id` y título de cada oferta. Rellena el diccionario `decisions` con `rechazado`, `aplicado` o `pendiente` solo para las que quieras guardar. Si dejas `decisions = {}` vacío, **no** se escribe nada en sqlite. Los ids también salen en la celda 4 (`Id: …`). `pendiente` vuelve a abrirse en el **siguiente** listado; si relistas el mismo día, pasa a `visto`.

8. **Celda 6 (opcional):** `bootstrap.export_daily_shortlist(shortlist_view)` → `data/shortlist-YYYY-MM-DD.md` (incluye **decisión** leída de sqlite: `visto`, `rechazado`, `aplicado`, `pendiente`; mejor exportar **después** de la celda 5); `bootstrap.open_offer(item.url)` navega en Chrome dedicado (no candidata). Mantén Chrome abierto.

Opcional (terminal): `uv run python -m job_finder.infrastructure.browser.open_chrome` si prefieres tener Chrome abierto antes de listar.

Si ves mensaje de `run-block`, LinkedIn detectó riesgo: revisa la página en Chrome y borra `data/run-block` cuando puedas continuar.

### Si la shortlist sale vacía pero «0 ofertas nuevas»

LinkedIn no reabre fichas ya registradas en `data/offer-state.sqlite`. Para **forzar** otra pasada completa (solo si lo necesitas):

```text
uv run python -c "import sqlite3; c=sqlite3.connect('data/offer-state.sqlite'); c.execute('delete from offer_state'); c.commit(); print('estado de ofertas borrado')"
```

No borres `chrome-profile/` (perderías la sesión).

### Si Chrome no arranca

En PowerShell (ajusta la ruta):

```text
$env:CHROME_EXECUTABLE = "C:\Program Files\Google\Chrome\Application\chrome.exe"
```

## Tú: ajustar búsqueda

Edita `criteria.yaml`:

- **`searches`:** roles y `locations` (solo **España**, **Unión Europea** o **Polonia** en `locations`; una por búsqueda).
- **`limits.fit_threshold`:** mínimo de puntuación para entrar en la shortlist.
- **`exclusions`:** palabras, empresas, sectores.

Madrid en preferencias de puntuación está en `preferences.locations`; la búsqueda en LinkedIn usa el geoId de **España**, no Madrid como ciudad en el mapa.

## Opcional: memoria semántica (fase 08)

1. Docker Desktop en marcha.

```text
docker compose -f deploy/qdrant/docker-compose.yml up -d
```

2. En `.env`, descomenta y rellena `OPENAI_API_KEY=sk-...`.

3. Con la celda 1 del notebook (`from job_finder import bootstrap`) el `.env` se carga solo. Si arrancas scripts sin importar bootstrap, puedes cargarlo a mano en PowerShell con el mismo patrón que antes o usar `from job_finder import bootstrap` una vez.

4. Tras listar, vectores en Qdrant local. Purge a 30 días:

```text
uv run python -c "from job_finder import bootstrap; print(bootstrap.purge_old_offers())"
```

Sin `OPENAI_API_KEY` la shortlist funciona igual; no hace falta este bloque.

## Opcional: carta y CV con IA local (fase 14)

Genera `data/applications/{id}/cover-letter.md` y `cv.md` desde plantillas en la raíz. **No** envía candidaturas ni escribe en LinkedIn.

1. Copia plantillas:

```text
copy cover-letter.example.md cover-letter.md
copy cv.example.md cv.md
```

2. Arranca **llama-server** (llama.cpp) en una terminal aparte y déjala abierta. El paquete **no** abre el `.gguf`; solo llama por HTTP. Ejemplo con tu **Qwen3.5-9B Q4_K_M** en este equipo (ajusta la ruta a `llama-server.exe` si no está en el PATH):

```powershell
$gguf = "C:\Users\Jose Miguel\Documents\IA\Modelos\HuggingFace\hub\models--axteam--Qwen3.5-9B-GGUF\snapshots\557d48d08797c03394db2877c14a76d094def3ed\Qwen3.5-9B-Q4_K_M.gguf"
llama-server.exe -m $gguf --host 127.0.0.1 --port 8080
```

Puerto típico **8080**. Si usas LM Studio u otro servidor, copia la URL base que exponga (suele acabar en `/v1`).

3. En `.env` (separado de la fase 08; copia desde `.env.example`):

```text
LOCAL_LLM_BASE_URL=http://127.0.0.1:8080/v1
LOCAL_LLM_MODEL=qwen3.5-9b
LOCAL_LLM_TIMEOUT_S=600
```

Al hacer `from job_finder import bootstrap` (celda 1 del notebook), se cargan las variables del `.env` **sin pisar** las que ya tengas en el sistema. Ajusta `LOCAL_LLM_MODEL` al **id** real que devuelve tu servidor (paso 4).

**Qwen3 / Qwen3.5 en llama.cpp:** con el modo “thinking” activo la API puede devolver `content` vacío y solo texto en `reasoning_content`. `job-finder` envía `enable_thinking: false` en cada petición; si aun así ves “empty response”, actualiza `llama-server`.

4. Comprobar que responde (servidor en marcha; basta importar bootstrap para leer `.env`):

```text
uv run --system-certs python -c "from job_finder import bootstrap; import os; from openai import OpenAI; c=OpenAI(base_url=os.environ['LOCAL_LLM_BASE_URL'], api_key='local'); print(c.models.list())"
```

Copia el `id` del modelo a `LOCAL_LLM_MODEL` en `.env` si no coincide con `qwen3.5-9b`. Prueba chat:

```text
uv run --system-certs python -c "from job_finder import bootstrap; import os; from openai import OpenAI; c=OpenAI(base_url=os.environ['LOCAL_LLM_BASE_URL'], api_key='local'); r=c.chat.completions.create(model=os.environ['LOCAL_LLM_MODEL'], messages=[{'role':'user','content':'Di hola en una linea'}]); print(r.choices[0].message.content)"
```

5. En el notebook: listar (paso 3) → snapshots en `data/offer-snapshots/` → paso 7: `generate_documents = True` y ejecutar (genera para el primer `offer_id` de la shortlist).

Sin `LOCAL_LLM_*` el listado diario sigue igual; solo fallan las funciones de generación.

## Privacidad

Ver [docs/DATOS.md](docs/DATOS.md).