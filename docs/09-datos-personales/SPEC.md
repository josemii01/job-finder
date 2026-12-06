## Spec

> Estado: **Borrador** · Creada: 2026-12-06 · Aprobada: — · Fase: 09 Datos personales (opcional)

### Metadata

- **Componente(s) Afectado(s):** `docs/`
- **Impacto:** Bajo en código, alto si hay ofertas reales con nombres de terceros

### Requerimientos funcionales

- [ ] **RF-01:** Un documento dice quién es responsable, qué datos hay (perfil propio y posibles nombres en ofertas), base jurídica y plazos.
- [ ] **RF-02:** Dice qué sale de la máquina (embeddings, si la fase 08 existe) y qué no (`hiring_contact`, cookies, `.env`).
- [ ] **RF-03:** Si el detalle de oferta lee equipos de contratación, hay aviso de que esos datos no se persisten.
- [ ] **RF-04:** No afirma cumplimiento legal cerrado. Los huecos (contrato de encargo, transferencias) se nombran.

### Requerimientos no funcionales (límites)

- [ ] **RNF-01:** Sin código nuevo salvo que el código esté mintiendo respecto a estos docs: entonces se corrige el código o el doc.
- [ ] **RNF-02:** Honestidad: no inventar DPIA hecha si no está hecha.

### Criterios de aceptación

- **Escenario 1:** Trazabilidad
  - **Dado que:** alguien pregunta qué se guarda
  - **Cuando:** lee `docs/` de esta fase
  - **Entonces:** hay lista de ficheros en `data/` y de campos enviados o no

- **Escenario 2:** Huecos
  - **Dado que:** falta verificar un encargado
  - **Cuando:** se lee el doc
  - **Entonces:** el hueco está escrito, no tapado

### Casos de borde y errores

- [ ] **CB-01:** Fase 08 no hecha: el doc no habla de embeddings como si existieran.

### Huecos

- Verificación de contrato de encargo con el proveedor de embeddings, si se usa.
- Si hace falta DPIA formal: lo decide la persona.

### Documentos que mandan

- `docs/00-constitucion/SPEC.md`
- `docs/08-memoria/SPEC.md`
