## Spec

> Estado: **Borrador** · Creada: 2026-12-06 · Aprobada: — · Fase: 07 Notebook

### Metadata

- **Componente(s) Afectado(s):** `notebooks/daily_shortlist.ipynb`, `bootstrap/list_daily_shortlist.py`
- **Impacto:** Medio

### Requerimientos funcionales

- [ ] **RF-01:** Notebook con cuatro pasos en orden: comprobar `profile.md` y `criteria.yaml`; primer login si no hay sesión; listar (Chrome ya abierto con el script); mostrar shortlist o vacío.
- [ ] **RF-02:** Las celdas solo llaman a `bootstrap`. No importan dominio ni infraestructura.
- [ ] **RF-03:** Errores de negocio: mensaje. Errores técnicos: texto genérico, sin traza ni secretos.
- [ ] **RF-04:** El notebook se guarda sin salidas (sin títulos, empresas ni URLs en git).
- [ ] **RF-05:** Si hay `RiskDetectedError`, Chrome queda abierto en la página de riesgo.

### Requerimientos no funcionales (límites)

- [ ] **RNF-01:** Ruff formatea el notebook. import-linter no lo analiza.
- [ ] **RNF-02:** Playwright no se importa en las celdas.

### Criterios de aceptación

- **Escenario 1:** Ficheros
  - **Dado que:** falta el perfil o los criterios
  - **Cuando:** corre la primera celda
  - **Entonces:** nombra el fichero que falta

- **Escenario 2:** Resultado
  - **Dado que:** la shortlist tiene ofertas
  - **Cuando:** corre la celda de resultado
  - **Entonces:** se ven subnotas, total y señales

- **Escenario 3:** Sin salidas
  - **Dado que:** se ha ejecutado el notebook en local
  - **Cuando:** se mira el fichero versionado
  - **Entonces:** no hay celdas de salida con ofertas

### Casos de borde y errores

- [ ] **CB-01:** Jupyter con loop asyncio: la conexión a Chrome va en un hilo propio si Playwright síncrono no arranca.
- [ ] **CB-02:** `run-block` presente: mensaje de bloqueo, no traza.

### Huecos

Ninguno.

### Documentos que mandan

- `docs/04-shortlist-falsa/SPEC.md`
- `docs/06-recoleccion/SPEC.md`
