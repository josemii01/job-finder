## Spec

> Estado: **Borrador** · Creada: 2026-12-06 · Aprobada: —

### Metadata

- **Componente(s) Afectado(s):** `docs/`, `src/` (cuando exista), `notebooks/` (cuando exista)
- **Impacto:** Alto

### Requerimientos funcionales

- [ ] **RF-01:** En local hay un perfil (`profile.md`) y unos criterios (`criteria.yaml`). Las plantillas se versionan; los ficheros reales no.
- [ ] **RF-02:** El dominio puntúa cada oferta de forma determinista: seis subnotas de 0 a 100 (stack, seniority, modalidad y ubicación, salario, confianza de la empresa, tamaño) y un total con los pesos de la rúbrica, que suman 100.
- [ ] **RF-03:** Las exclusiones de los criterios son el único filtro duro. Una coincidencia descarta la oferta antes de puntuar.
- [ ] **RF-04:** La shortlist diaria son como máximo cinco ofertas con total igual o superior al umbral, ordenadas de mayor a menor. Cada una muestra las seis subnotas, el total y las señales de confianza.
- [ ] **RF-05:** Un caso de uso `build_daily_shortlist` lee perfil y criterios, pide ofertas a un puerto `OfferSource`, aplica exclusiones y puntuación, y respeta el estado visto / rechazado / aplicado: esas ofertas no se reabren ni entran en el resumen.
- [ ] **RF-06:** Con un `OfferSource` falso (lista en memoria o JSON) ya se obtiene la shortlist, sin navegador.
- [ ] **RF-07:** Chrome se abre a mano con un perfil dedicado y depuración remota solo en `127.0.0.1`. El código se conecta; no arranca ni cierra Chrome. El primer login es a mano.
- [ ] **RF-08:** La recolección escribe en LinkedIn solo en la caja de búsqueda y en la de ubicación del filtro, y pulsa filtros de ubicación y fecha. No aplica, no envía mensajes, no hace login automático, no visita perfiles, no hace clic en resultados.
- [ ] **RF-09:** Límites duros por ejecución: 3 búsquedas, 30 ofertas abiertas. Extrae tarjetas y detalle por enlaces y texto visible, no por clases CSS.
- [ ] **RF-10:** Si la página señala captcha, actividad inusual o sesión cerrada, la ejecución para, deja un bloqueo en disco y no arranca otra hasta que la persona lo borre a mano.
- [ ] **RF-11:** El uso normal es un notebook con cuatro pasos: comprobar ficheros, primer login si hace falta, listar, mostrar el resultado. Se guarda sin salidas.
- [ ] **RF-12:** (Opcional) Memoria semántica local: guarda perfil y ofertas evaluadas sin extraer hechos. El contacto de contratación no se persiste ni se envía. El borrado de ofertas antiguas es a mano.

### Requerimientos no funcionales (límites)

- [ ] **RNF-01:** Una sola persona en su máquina. No es un servicio ni tiene varios usuarios.
- [ ] **RNF-02:** Capas: dominio sin entrada ni salida; aplicación con casos de uso y puertos; infraestructura en `browser`, `storage` y `ai` sin importarse entre sí; composición solo en `bootstrap`. Playwright solo en `browser`; YAML solo en `storage`; LangChain / LangGraph / Mem0 solo en `ai`.
- [ ] **RNF-03:** La puntuación no usa modelos ni azar. La API de embeddings, si existe, no puntúa.
- [ ] **RNF-04:** Secretos, cookies, texto del perfil y descripciones no salen en logs ni en errores mostrados.
- [ ] **RNF-05:** Verificación local: pytest, ruff, import-linter. Las pruebas no usan red ni servicios reales.
- [ ] **RNF-06:** Spec, plan y tasks viven en `docs/`. No se usan issues ni pull requests de GitHub para el ciclo. Git solo cuando lo pida la persona.
- [ ] **RNF-07:** Fuera de alcance: login automatizado, candidaturas, mensajes, decisiones sobre personas, servicio remoto, datos de menores.

### Criterios de aceptación

- **Escenario 1:** Shortlist con fuente falsa
  - **Dado que:** hay perfil, criterios y un `OfferSource` con ofertas de ejemplo
  - **Cuando:** se ejecuta `build_daily_shortlist`
  - **Entonces:** salen como máximo cinco ofertas por encima del umbral, con subnotas y total, y las excluidas no aparecen

- **Escenario 2:** Exclusión dura
  - **Dado que:** una oferta coincide con una exclusión (título, empresa, seniority u otra)
  - **Cuando:** se construye la shortlist
  - **Entonces:** esa oferta no se puntúa ni entra en la lista

- **Escenario 3:** Estado visto
  - **Dado que:** una oferta ya está marcada como vista, rechazada o aplicada
  - **Cuando:** corre otra pasada
  - **Entonces:** no se reabre y no entra en el resumen

- **Escenario 4:** Chrome y sesión
  - **Dado que:** Chrome está abierto con el script de perfil dedicado
  - **Cuando:** el flujo se conecta
  - **Entonces:** usa CDP en localhost y no cierra Chrome; si no hay sesión, el primer login es a mano

- **Escenario 5:** Recolección acotada
  - **Dado que:** hay criterios con búsquedas
  - **Cuando:** corre el recolector
  - **Entonces:** no pasa de 3 búsquedas ni de 30 ofertas abiertas, y solo escribe en las cajas de búsqueda y ubicación y en los filtros de ubicación y fecha

- **Escenario 6:** Freno de riesgo
  - **Dado que:** la página muestra captcha, actividad inusual o sesión cerrada
  - **Cuando:** el recolector lo detecta
  - **Entonces:** para, deja el bloqueo en disco y no arranca otra ejecución hasta que la persona borre ese fichero

- **Escenario 7:** Notebook
  - **Dado que:** perfil y criterios existen y Chrome está abierto si toca listar
  - **Cuando:** se ejecutan las celdas en orden
  - **Entonces:** se ve la shortlist o un mensaje de vacío o de error seguro, sin trazas ni secretos

- **Escenario 8:** Documentos de trabajo
  - **Dado que:** el repositorio está en GitHub
  - **Cuando:** se mira el ciclo de la tarea
  - **Entonces:** spec, plan y tasks están en `docs/` y no hay issues ni pull requests para ese ciclo

### Casos de borde y errores

- [ ] **CB-01:** Falta `profile.md` o `criteria.yaml`: el flujo nombra el fichero y no arranca.
- [ ] **CB-02:** La rúbrica no suma 100 o falta `preferences.desired_seniority`: no carga los criterios.
- [ ] **CB-03:** Ninguna oferta supera el umbral: shortlist vacía y mensaje de vacío.
- [ ] **CB-04:** Una búsqueda no devuelve tarjetas: aviso, se sigue con el resto.
- [ ] **CB-05:** Existe el fichero de bloqueo: ninguna ejecución arranca hasta borrarlo a mano.

### Huecos

- Nombre público del paquete Python (por defecto `job_finder`).
- Si LinkedIn es la única fuente o hay otra en paralelo.
- Repositorio público o privado: hoy se crea público.

### Documentos que mandan

- `README.md`
- `docs/SPEC.md`
- `docs/PLAN.md`
- `docs/TASKS.md`
