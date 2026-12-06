## Spec

> Estado: **Borrador** · Creada: 2026-12-06 · Aprobada: — · Fase: 05 Chrome y parsers

Observación de UI (diciembre 2026, cuenta logueada, Chrome por CDP): LinkedIn usa **AI job search**. Las fixtures y extractores de esta fase modelan esa UI, no `/jobs/search/` clásico.

### Metadata

- **Componente(s) Afectado(s):** `infrastructure/browser/`, `domain/job_card.py`, `domain/offer_detail.py`
- **Impacto:** Medio

### Requerimientos funcionales

- [ ] **RF-01:** Un script abre Chrome con perfil dedicado, `about:blank` y `--remote-debugging-port` en `127.0.0.1`. Escribe el puerto en `data/chrome-port`. No cierra Chrome.
- [ ] **RF-02:** `ChromeSession.connect()` lee ese puerto y conecta por CDP. No arranca Chrome. `close()` suelta Playwright y borra el fichero de puerto; no mata Chrome.
- [ ] **RF-03:** El primer login es a mano. Sesión detectada por cookie `li_at`. El código no teclea credenciales.
- [ ] **RF-04:** `extract_job_cards` y `extract_offer_detail` sacan id, título, empresa, ubicación, descripción y señales desde HTML. **No** por clases CSS (hashes que cambian). Anclas estables observadas:
  - tarjetas: `div[role=button][componentkey^="job-card-component-ref-<id>"]`
  - descripción: `data-testid="expandable-text-box"`
  - ficha de empresa: `componentkey^="JobDetails_AboutTheCompany_"`
  - `aria-label` y `href` `/jobs/view/<id>`
- [ ] **RF-05:** Un test de extractor **falla** si el fixture de lista con ofertas conocidas produce 0 tarjetas (cambio de DOM, no lista vacía a propósito).

### Requerimientos no funcionales (límites)

- [ ] **RNF-01:** Playwright solo en `browser/`. Los extractores de dominio reciben HTML (str).
- [ ] **RNF-02:** Perfil de Chrome y `data/` fuera de git.
- [ ] **RNF-03:** Sin recolección real de búsquedas en esta fase.
- [ ] **RNF-04:** Fixtures de lista y detalle al estilo AI job search. No incluir `input[aria-label='Search by title, skill, or company']` como ancla.

### Criterios de aceptación

- **Escenario 1:** Conectar
  - **Dado que:** Chrome está abierto con el script
  - **Cuando:** `connect()`
  - **Entonces:** hay página usable y el puerto es localhost

- **Escenario 2:** Tarjetas de fixture
  - **Dado que:** un HTML de lista de ofertas de ejemplo (anclas de RF-04)
  - **Cuando:** `extract_job_cards`
  - **Entonces:** salen id, título, empresa y ubicación (al menos las tarjetas del fixture)

- **Escenario 3:** Detalle de fixture
  - **Dado que:** un HTML de ficha de ejemplo
  - **Cuando:** `extract_offer_detail`
  - **Entonces:** hay descripción y señales; no se exige el HTML entero

### Casos de borde y errores

- [ ] **CB-01:** Puerto caído o Chrome no arrancó: el script falla y no deja `chrome-port`.
- [ ] **CB-02:** Sin `li_at`: error que pide primer login, no un crash opaco.
- [ ] **CB-03:** HTML sin tarjetas (fixture vacío a propósito): lista vacía, sin excepción.

### Huecos

Ninguno en extractores y Chrome. La navegación de búsqueda y los query params viven en la fase 06.

### Documentos que mandan

- `docs/00-constitucion/SPEC.md`
- `docs/06-recoleccion/SPEC.md` (UI de búsqueda; no se implementa aquí)
