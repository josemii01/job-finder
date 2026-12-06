## Spec

> Estado: **Borrador** · Creada: 2026-12-06 · Aprobada: — · Fase: 04 Shortlist con fuente falsa

### Metadata

- **Componente(s) Afectado(s):** `src/job_finder/application/build_daily_shortlist.py`, `bootstrap/`
- **Impacto:** Alto

### Requerimientos funcionales

- [ ] **RF-01:** `build_daily_shortlist` lee perfil y criterios, pide ofertas a `OfferSource`, aplica exclusiones y puntuación, recorta a cinco por umbral.
- [ ] **RF-02:** Hay un `OfferSource` falso (memoria o JSON) para desarrollar y testear sin navegador.
- [ ] **RF-03:** Las ofertas ya vistas, rechazadas o aplicadas no se reabren ni entran en el resumen. Las que salen de la recolección se marcan vistas, pasen o no el umbral.
- [ ] **RF-04:** `bootstrap` cablea loaders, estado y fuente falsa. No lee `.env`.

### Requerimientos no funcionales (límites)

- [ ] **RNF-01:** Sin Playwright.
- [ ] **RNF-02:** El caso de uso solo habla con puertos.

### Criterios de aceptación

- **Escenario 1:** Lista de cinco
  - **Dado que:** la fuente falsa tiene ofertas suficientes y criterios con umbral
  - **Cuando:** se ejecuta el caso de uso
  - **Entonces:** como máximo cinco, con subnotas y total

- **Escenario 2:** Vistas fuera
  - **Dado que:** un id ya está visto
  - **Cuando:** corre otra pasada
  - **Entonces:** esa oferta no aparece

- **Escenario 3:** Vacío
  - **Dado que:** ninguna supera el umbral
  - **Cuando:** termina el caso de uso
  - **Entonces:** shortlist vacía y las evaluadas quedan vistas

### Casos de borde y errores

- [ ] **CB-01:** Fuente falsa vacía: shortlist vacía, sin error técnico.
- [ ] **CB-02:** Bloqueo `run-block` presente: no arranca.

### Huecos

Ninguno.

### Documentos que mandan

- `docs/02-dominio/SPEC.md`
- `docs/03-datos-locales/SPEC.md`
