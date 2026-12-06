## Spec

> Estado: **Borrador** · Creada: 2026-12-06 · Aprobada: — · Fase: 06 Recolección

### Metadata

- **Componente(s) Afectado(s):** `infrastructure/browser/linkedin_jobs.py`, `domain/search_url.py`, `domain/risk_signal.py`, `application/run_brake.py`
- **Impacto:** Alto

### Requerimientos funcionales

- [ ] **RF-01:** Cada búsqueda de criterios se convierte en un paso (consulta, una ubicación, fecha). No se arman URLs con keywords ni geoId a mano.
- [ ] **RF-02:** El recolector escribe solo en la caja de búsqueda y en la de ubicación, y pulsa filtros de ubicación y fecha. No clic en resultados, no perfiles, no login, no candidaturas.
- [ ] **RF-03:** Límites: 3 búsquedas, 30 ofertas abiertas. No reabre vistas / rechazadas / aplicadas. No persiste descripciones aquí (eso es estado de ids).
- [ ] **RF-04:** `detect_risk` por URL, título e iframes visibles: captcha, actividad inusual, sesión cerrada. Ante señal: para, escribe `run-block`, deja Chrome abierto en esa página.
- [ ] **RF-05:** Implementa el puerto `OfferSource` para cablearlo al caso de uso de la fase 04.

### Requerimientos no funcionales (límites)

- [ ] **RNF-01:** Pausas humanas; scroll con rueda, no JS inyectado para desplazarse.
- [ ] **RNF-02:** Tests con página doble y HTML de fixture, no contra LinkedIn real.
- [ ] **RNF-03:** Riesgo de condiciones de uso de LinkedIn: ya declarado en constitución; no ampliar escritura ni clics.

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
  - **Dado que:** una búsqueda no trae tarjetas
  - **Cuando:** termina esa búsqueda
  - **Entonces:** aviso `zero_cards` y sigue con las demás

### Casos de borde y errores

- [ ] **CB-01:** Varias ubicaciones en un `Search`: error de validación.
- [ ] **CB-02:** Ubicación fuera del mapa: error.
- [ ] **CB-03:** geoId sugerido no coincide con el mapa: error.

### Huecos

Mapa concreto de ubicaciones (nombres y geoId) a fijar al implementar.

### Documentos que mandan

- `docs/00-constitucion/SPEC.md`
- `docs/04-shortlist-falsa/SPEC.md`
- `docs/05-chrome/SPEC.md`
