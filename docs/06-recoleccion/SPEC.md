## Spec

> Estado: **Implementada** · Creada: 2026-12-06 · Aprobada: 2026-12-08 · Fase: 06 Recolección

Observación de UI (diciembre 2026, cuenta logueada, Chrome por CDP): LinkedIn migró empleos a **AI job search**. No se asumen parámetros ni cajas de la búsqueda clásica.

### Metadata

- **Componente(s) Afectado(s):** `infrastructure/browser/linkedin_jobs.py`, `domain/search_url.py`, `domain/risk_signal.py`, `application/run_brake.py`
- **Impacto:** Alto

### Requerimientos funcionales

- [x] **RF-01:** `build_search_steps` parte de `criteria.searches` (fase 05b). Cada búsqueda es un paso: texto de consulta (roles y modalidades pedidas), **un** `geoId` del **mapa de esta spec**, y recencia si los criterios la piden. Resultados en `/jobs/search-results/` (no `/jobs/search/` clásico de job-helper). El `geoId` va siempre en la URL. Tras Enter, LinkedIn deja `?origin=JOBS_HOME_SEARCH_BUTTON` **sin** `keywords`: si se recarga o se construye la URL, hay que poner `keywords` el código.
- [x] **RF-02:** Una sola caja AI job search (placeholder observado en EN: `Describe the job you want`; en ES: p. ej. `Describe el empleo que te gustaría` — fase 10: selector multidioma en `search_url.AI_JOB_SEARCH_INPUT`). No existe `input[aria-label='Search by title, skill, or company']`. No hay caja de ubicación fiable: no escribir ciudad en un campo de sitio. `f_WT` **no filtra**; remoto/híbrido/presencial se escribe en el texto (p. ej. `Python developer remote or hybrid`). Clics permitidos: enviar la búsqueda (Enter) y abrir hasta 30 fichas de oferta de la lista. No perfiles, no login, no candidaturas, no Easy Apply.
- [x] **RF-03:** Límites: `limits.max_searches` y `limits.max_offers_opened` del YAML (fase 05b), con techo del dominio (`MAX_SEARCHES` / `MAX_OPENED_OFFERS`, hoy 3 y 30). No reabre vistas / rechazadas / aplicadas. No persiste descripciones aquí (eso es estado de ids).
- [x] **RF-04:** `detect_risk` por URL, título e iframes visibles: captcha, actividad inusual, sesión cerrada. Ante señal: para, escribe `run-block`, deja Chrome abierto en esa página. Fase 10: no tratar iframes `google.com/recaptcha` de fondo en el feed como captcha bloqueante.
- [x] **RF-05:** Implementa el puerto `OfferSource` para cablearlo al caso de uso de la fase 04.
- [x] **RF-06:** Cero tarjetas es señal de posible cambio de LinkedIn, no un éxito silencioso. Una búsqueda vacía: aviso `zero_cards` y sigue con las demás. Si **todas** las búsquedas del lote dan 0 tarjetas: el lote falla (no shortlist vacía como si no hubiera ofertas). Tests de dobles/fixtures con ofertas esperadas **fallan** si extraen 0 tarjetas.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** Pausas humanas; scroll con rueda, no JS inyectado para desplazarse.
- [x] **RNF-02:** Tests con página doble y HTML de fixture, no contra LinkedIn real.
- [x] **RNF-03:** Riesgo de condiciones de uso de LinkedIn: ya declarado en constitución; no ampliar escritura ni clics más allá de RF-02.
- [x] **RNF-04:** No usar `f_WT`. No usar `f_TPR` hasta cerrar el hueco de fecha. No navegar a `/jobs/search/`.

### Criterios de aceptación

- **Escenario 1:** Límites
  - **Dado que:** hay más ofertas que el tope
  - **Cuando:** corre `collect_offers`
  - **Entonces:** no abre más de 30 y no hace más de 3 búsquedas

- **Escenario 2:** Freno
  - **Dado que:** la página tiene señal de captcha o sesión cerrada
  - **Cuando:** el recolector observa
  - **Entonces:** lanza el error de riesgo y queda `run-block`

- **Escenario 3:** Búsqueda vacía
  - **Dado que:** una búsqueda no trae tarjetas y hay más pasos en el lote
  - **Cuando:** termina esa búsqueda
  - **Entonces:** aviso `zero_cards` y sigue con las demás

- **Escenario 4:** Lote vacío
  - **Dado que:** todas las búsquedas del lote dan 0 tarjetas
  - **Cuando:** termina `collect_offers`
  - **Entonces:** falla el lote (cambio de UI o de query), no una shortlist vacía normal

### Casos de borde y errores

- [x] **CB-01:** Varias ubicaciones en un `Search`: error de validación.
- [x] **CB-02:** Ubicación fuera del mapa: error.
- [x] **CB-03:** geoId sugerido no coincide con el mapa: error.
- [x] **CB-04:** Tras Enter, si la URL no lleva `keywords`, el recolector lo añade antes de recargar o de seguir.

### Huecos

Pendiente de verificar **en vivo** (no asumir sí ni no):

- Si una URL directa `/jobs/search-results/?keywords=…&geoId=…` carga tarjetas **sin** pasar por la caja.
- Si `f_TPR` (fecha de publicación) sigue filtrando.

Hasta entonces: estrategia de implementación, en este orden:

1. Escribir el texto en la caja, Enter, asegurar `keywords` y `geoId` en la URL.
2. Si en implementación se verifica el punto 1 del hueco, se puede ir directo a esa URL; dejar un test/doble que documente el camino usado.
3. Recencia: incluirla en el texto de búsqueda; no enviar `f_TPR` hasta verificarlo.

Mapa de `geoId` (solo ids **verificados** en AI job search, diciembre 2026). Una búsqueda usa **un** nombre de este mapa.

| Nombre canónico | Sinónimos | geoId |
| --- | --- | --- |
| Unión Europea | European Union, EU, Europa | 91000000 |
| España | Spain, España (país) | 105646813 |
| Polonia | Poland, Polska | 105072130 |

No usar como mapa (no verificados en esta UI): Madrid `100994331`, Barcelona `107025191`, Valencia `104533004`. Ampliar el mapa es un cambio de spec tras probarlo logueado.

La ubicación en texto libre en la página **no** es fiable; el filtro geográfico es el parámetro `geoId`.

### Documentos que mandan

- `docs/00-constitucion/SPEC.md`
- `docs/04-shortlist-falsa/SPEC.md`
- `docs/05-chrome/SPEC.md`
- `docs/05b-perfil-criterios/SPEC.md` (`searches` y `limits` del YAML)
