## Spec

> Estado: **Implementada** · Creada: 2026-12-08 · Aprobada: 2026-12-08 · Fase: 11 Decisiones y resumen de pasada

Cierra el hueco entre «listar» y «decidir»: marcar cada ítem de la shortlist (descartar / he aplicado / guardar para mañana) en `offer-state.sqlite`, y un **resumen de la pasada** (también cuando hay ofertas) para saber por qué la lista está vacía o corta. La fase **12** (abrir en Chrome y exportar Markdown) depende de `id` y `url` en la vista.

### Metadata

- **Componente(s) Afectado(s):** `application/offer_state_store.py`, `infrastructure/storage/offer_state.py`, `infrastructure/browser/linkedin_jobs.py`, `application/build_daily_shortlist.py`, `bootstrap/list_daily_shortlist.py`, nuevo `bootstrap/mark_offer.py`, `bootstrap/__init__.py`, `notebooks/daily_shortlist.ipynb`, `CONFIGURACION.md`
- **Impacto:** Medio (fachada notebook + estado; no cambia rúbrica ni LinkedIn AI search)

### Requerimientos funcionales

- [x] **RF-01:** `bootstrap.mark_offer(offer_id, decision)` persiste en `data/offer-state.sqlite`. `decision` acepta los valores de dominio `rechazado`, `aplicado` y `pendiente` (el notebook puede etiquetar: descartar / he aplicado / guardar para mañana).
- [x] **RF-02:** Nuevo `OfferStatus.DEFERRED` con valor `"pendiente"`. `is_new()` es `True` si no hay fila **o** el estado es `pendiente`. `rechazado` y `aplicado` no se reabren. Sin decisión tras el listado, el ítem queda `visto` y **no** se reabre al día siguiente.
- [x] **RF-03:** Tras listar, las recolectadas siguen marcándose `visto` (como ahora). `mark_offer` **sobrescribe** ese estado. Una oferta `pendiente` vuelve a evaluarse en la siguiente pasada; al terminar esa pasada vuelve a `visto` salvo nueva decisión.
- [x] **RF-04:** `ShortlistItemView` incluye `id` (id de oferta LinkedIn) y `url` construida en bootstrap: `https://www.linkedin.com/jobs/view/{id}`. No se añade `url` al modelo de dominio `Offer`.
- [x] **RF-05:** Resumen de pasada visible **también con shortlist no vacía**: recolectadas/abiertas en esta pasada, ya vistas (saltadas), excluidas por reglas, por debajo del umbral, en shortlist. Contadores en `data/runs.jsonl` y en `DailyShortlistView` (campo `summary` o texto estable en `message` / atributo dedicado).
- [x] **RF-06:** El recolector cuenta tarjetas no abiertas por estado no nuevo (`visto` / `rechazado` / `aplicado`). El caso de uso cuenta exclusiones y las puntuadas bajo `fit_threshold`. Si el puerto `OfferSource` no basta, estadísticas junto a `Shortlist` o acumuladas en el runner, sin I/O en dominio.
- [x] **RF-07:** Notebook: **paso 5** (celda) llama solo `bootstrap.mark_offer` (y muestra el resumen del paso 4). Sin imports de dominio ni infraestructura. Notebook versionado sin salidas.
- [x] **RF-08:** `mark_offer` no abre Chrome ni escribe en LinkedIn. Errores de negocio: `DailyShortlistError` (o el mismo tipo ya usado en la fachada) con `message` seguro; id desconocido o decisión inválida no filtran secretos.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** Tests con dobles y `tmp_path`; sin LinkedIn real en CI.
- [x] **RNF-02:** import-linter: `mark_offer` no importa Playwright ni YAML.
- [x] **RNF-03:** El notebook sigue usando solo `from job_finder import bootstrap`.

### Criterios de aceptación

- **Escenario 1:** Decisión
  - **Dado que:** hay una shortlist con ítems y `offer-state.sqlite`
  - **Cuando:** se llama `bootstrap.mark_offer(id, "rechazado")` (o `aplicado` / `pendiente`)
  - **Entonces:** `get_status` refleja ese valor; al listar de nuevo, `rechazado` y `aplicado` no se reabren; `pendiente` sí

- **Escenario 2:** Resumen
  - **Dado que:** una pasada abre N ofertas, salta ya vistas, excluye algunas y deja M bajo umbral
  - **Cuando:** termina `list_daily_shortlist`
  - **Entonces:** la vista (y `runs.jsonl`) muestran esos conteos, haya o no ítems en shortlist

- **Escenario 3:** Notebook
  - **Cuando:** se leen las celdas de código
  - **Entonces:** hay paso 5 con `bootstrap.mark_offer`; no hay `job_finder.domain` ni `infrastructure`

### Casos de borde y errores

- [x] **CB-01:** Decisión que no sea `rechazado` | `aplicado` | `pendiente` → error de validación, sqlite sin cambio.
- [x] **CB-02:** `offer_id` vacío → error de validación.
- [x] **CB-03:** Marcar `pendiente` una oferta nunca vista: se crea fila `pendiente`; `is_new` sigue verdadero.

### Huecos

Ninguno. URL canónica fijada en bootstrap; estadísticas: recolector + caso de uso como en RF-06.

### Documentos que mandan

- `docs/03-datos-locales/SPEC.md` (estado sqlite)
- `docs/04-shortlist-falsa/SPEC.md` (`build_daily_shortlist`)
- `docs/07b-bootstrap-notebook/SPEC.md` (fachada)
- `docs/10-correcciones-listado-real/SPEC.md` (mensaje vacío; esta fase lo amplia a pasada con datos)
- `docs/CONSTITUTION.md` (el humano candidata; no aplicar en el portal)
