## Spec

> Estado: **Borrador** · Creada: 2026-12-06 · Aprobada: — · Fase: 09 Datos personales (opcional)

### Metadata

- **Componente(s) Afectado(s):** `docs/`
- **Impacto:** Bajo en código, alto si hay ofertas reales con nombres de terceros

### Requerimientos funcionales

- [ ] **RF-01:** Un documento dice quién es responsable, qué datos hay (perfil propio en `profile.md`, criterios en `criteria.yaml`, estado y logs en `data/`, posibles nombres en ofertas), base jurídica y plazos. La UI diaria es el notebook vía `job_finder.bootstrap` (no guarda ofertas: el `.ipynb` versionado no incluye salidas). Redacción propia; no copiar `dpia.md` de job-helper.
- [ ] **RF-02:** Dice qué sale de la máquina (embeddings, si la fase 08 existe) y qué no (`hiring_contact`, cookies, `.env`).
- [ ] **RF-03:** Si el detalle de oferta lee equipos de contratación, hay aviso de que esos datos no se persisten.
- [ ] **RF-04:** No afirma cumplimiento legal cerrado. Nombra encargado (OpenAI si la fase 08 está activa), que el DPA no se verifica en este repositorio y que no hay DPIA formal.

### Requerimientos no funcionales (límites)

- [ ] **RNF-01:** Sin código nuevo salvo que el código esté mintiendo respecto a estos docs: entonces se corrige el código o el doc.
- [ ] **RNF-02:** Honestidad: no inventar DPIA hecha si no está hecha.

### Criterios de aceptación

- **Escenario 1:** Trazabilidad
  - **Dado que:** alguien pregunta qué se guarda
  - **Cuando:** lee `docs/` de esta fase
  - **Entonces:** hay lista de `profile.md`, `criteria.yaml`, `.env`, notebook de presentación (`notebooks/daily_shortlist.ipynb`, sin ofertas en git) y ficheros en `data/` (`offer-state.sqlite`, `runs.jsonl`, `chrome-port`, `chrome-profile/`) y de campos enviados o no

- **Escenario 2:** Huecos
  - **Dado que:** falta verificar un encargado
  - **Cuando:** se lee el doc
  - **Entonces:** el hueco está escrito, no tapado

### Casos de borde y errores

- [ ] **CB-01:** Fase 08 no hecha: el doc no habla de embeddings como si existieran.

### Huecos

Ninguno. Decisiones:

- **DPIA formal:** no. Este producto es local y de una persona; el documento de la fase es registro de tratamiento, no certificación.
- **Encargo:** si la fase 08 está activa, el encargado de embeddings es OpenAI. El contrato/DPA se acepta en la cuenta de OpenAI **antes** de la primera llamada; este repositorio no guarda ni verifica ese contrato.
- Sin fase 08 no hay encargado de embeddings ni transferencias de texto de perfil/ofertas.

El escenario 2 se cumple nombrando esas limitaciones, no dejando la decisión abierta.

### Documentos que mandan

- `docs/00-constitucion/SPEC.md`
- `docs/05b-perfil-criterios/SPEC.md`
- `docs/08-memoria/SPEC.md`
