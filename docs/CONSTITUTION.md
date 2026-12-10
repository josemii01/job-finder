# Constitución

## Objetivo

Ayuda de búsqueda de empleo para **una sola persona**, en su ordenador. Recoge ofertas, las puntúa con una rúbrica fija y mantiene una shortlist de **hasta cinco** candidatas al día. El éxito es decidir con criterio estable sin automatizar la relación con las empresas.

## Alcance

### Entra

- Uso local en un único equipo; sin servicio en red ni varios usuarios.
- Trabajo por **fases** en `docs/`: cada una con `SPEC.md`, `PLAN.md` y `TASKS.md`.
- Ciclo de implementación en `docs/CICLO.md` (sin issues ni pull requests para el trabajo diario).
- Chrome dedicado para ver ofertas; login y sesión **a mano** la primera vez.
- Única fuente de ofertas reales: **LinkedIn**, en la UI de **AI job search** (`/jobs/search-results/`), no la búsqueda clásica. Detalle en las fases 05, 05b y 06.
- El `OfferSource` falso de la fase 04 es solo para desarrollar y testear, no un segundo portal.
- Parsers y reglas propias; inspiración en proyectos públicos solo con **reescritura**, sin copiar código con licencia incompatible (véase principios).

### No entra

- Login automático, candidaturas automáticas ni mensajes automáticos en portales.
- Tratar la búsqueda de LinkedIn como la clásica (`/jobs/search/`, caja de título/skill/company, filtro `f_WT`).
- Otros portales de empleo distintos de LinkedIn.
- Producto multiusuario, API pública ni despliegue como servicio.
- Usar issues o pull requests de GitHub como tablero del ciclo (el forge es opcional y solo si la persona pide git).

## Principios

1. **Una persona, una máquina.** Los datos y el perfil son del titular del repo. Inventario y tratamiento: [DATOS.md](DATOS.md).
2. **El humano candidata.** El software informa y ordena; no aplica ni escribe en nombre del usuario.
3. **Documentación por fase.** La spec, el plan y las tasks ya viven en `docs/<fase>/`; el ciclo **no** las crea al arrancar.
4. **Git a petición.** Commits y push solo cuando la persona lo pide. Flujo: rama `phase/NN-nombre` → `staging`; `main` solo si pide fusionar `staging` → `main` (detalle en `docs/CICLO.md`).
5. **Huecos visibles.** Lo no decidido se lista como hueco; no se inventa para avanzar. Los de constitución están cerrados (véase abajo).
6. **Prosa clara.** Documentación en español, sin citar números de issue ni URL de pull request en `README.md` ni en `docs/`.
7. **Independencia de job-helper.** Este proyecto se reescribe; no se copia el código de referencias con GPL-3 u otras licencias que obliguen a derivar igual.

## Datos personales

- **Rol en el tratamiento:** responsable (titular del repositorio y del equipo donde corre el software).
- **Interesados:** el propio titular; en textos de ofertas de LinkedIn pueden figurar datos de terceros (p. ej. reclutadores) sin que el producto persista un fichero dedicado a contactos de contratación.
- **Categorías especiales:** no previstas en el diseño; el titular controla el contenido local de `profile.md`.
- **Estado de la DPIA:** evaluación orientativa en [dpia.md](dpia.md), inventario en [DATOS.md](DATOS.md); no certifica cumplimiento ni sustituye asesoramiento jurídico.

## Huecos

Ninguno. Cerrados el 2026-12-06:

- **Nombre del paquete Python:** `job_finder`.
- **Fuentes de ofertas:** LinkedIn es la única fuente real. Ningún otro portal en este producto.