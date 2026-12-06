# Ciclo de implementación

Adaptación de delivery-workflow para este repositorio. Las instrucciones ejecutables están en `.agents/skills/delivery-workflow/SKILL.md`. Los subagentes están en `.cursor/agents/` (Cursor) y `.opencode/agents/` (OpenCode). En OpenCode: `/delivery-workflow`. **Spec, plan y tasks ya están** en cada carpeta de fase. El ciclo **no los crea**. Git, GitHub y push **solo si la persona lo pide** en el chat.

Se trabaja **una fase cada vez**. Un chat, una fase. Para otra: chat nuevo y «continúa fase NN» o «implementa fase NN».

## Qué se ha quitado

- Abrir issue, rama al arrancar la fase, commit vacío, pull request, revisores, `Closes #`, `Refs #`.
- Ronda 0 de `concept-developer` que escribe `## Spec`, `## Plan` y `## Tasks`.
- `issue-spec`, huella de la plantilla de issue, `--revision`.
- Ciclo lite: aquí cada fase ya trae las tres secciones completas.
- Fase 4 (Pull request) y agente `orquestador` para commit.

## Qué queda

Leer los tres ficheros, ejecutar las tasks en orden, marcar casillas, dejar rastro en `ROUNDS.md`, comprobar código y docs.

## Ficheros de la fase

Carpeta `docs/<NN-nombre>/`:

| Fichero | Uso |
| --- | --- |
| `SPEC.md` | Qué tiene que hacer la fase. No se reescribe al arrancar. |
| `PLAN.md` | Cómo se construye y qué se prueba. No se reescribe al arrancar. |
| `TASKS.md` | Casillas. Aquí se marca el avance. |
| `ROUNDS.md` | Se crea al implementar. Comentarios de ronda y de cierre. |

Índice de fases: `docs/README.md`.

## Roles

El orquestador (este chat) no escribe código de producto ni tests. Llama o actúa como:

- **`code-developer`:** una task de código de una ronda. Lee spec, el `### Ronda N` del plan y su task. Lint y formato del proyecto si existen. Lista docs desfasadas; no las edita.
- **`code-tester`:** tests de la ronda según «Traducción a tests» del plan. No toca producción ni docs. Los escenarios «Comprobación de concepto» no son suyos.
- **`concept-developer`:** solo si `TASKS.md` ya le asigna un trabajo (README, constitución extraída, docs que el plan nombra). **No** inventa spec, plan ni tasks nuevas al empezar. En el cierre, actualiza docs desfasados que el código ya cumple.
- **`concept-tester`:** al cerrar el bloque. Compara spec, docs y código. No edita.

Si el entorno no lanza subagentes, el mismo chat cumple el rol de cada paso, uno detrás de otro, sin mezclar en el mismo paso código y tests.

## Arranque

La persona dice «implementa fase NN» o «continúa fase NN».

1. Lee `TASKS.md`, `SPEC.md` y `PLAN.md` de esa carpeta. No los sustituyas.
2. Si **Huecos** de la spec tiene ítems sin respuesta, para y pregunta. No rellenes.
3. Si el estado de la spec es **Implementada** o **Fallida**, dilo y para.
4. La **siguiente task** es la primera casilla `- [ ]` de `TASKS.md`.
5. Empieza por esa task. La ronda 0 de preparación (suite previa, constitución ya escrita) forma parte de la implementación, no de redactar la spec.

## Cada ronda de código (1–9)

Número de ronda: el `- **Ronda:** N` de la task de `code-developer` (o 0 si es preparación de `code-tester`).

1. Si hay task de `code-developer` sin marcar para esa ronda: impleméntala. Solo esa.
2. `code-tester` con spec, plan de esa ronda y sus tasks de verificación que correspondan a la ronda (si el plan no reparte tests por ronda, los de «Traducción a tests» de esa ronda; si no hay código en la ronda, reejecuta la suite).
3. Escribe en `ROUNDS.md` un bloque `## Ronda N` con: task, veredicto del tester, ficheros, linter, docs desfasadas, comprobaciones fallidas.
4. Si el tester **pasa:** marca en `TASKS.md` las tasks de `code-developer` y `code-tester` que esa ronda cumple.
5. Si **falla:** no marques esas tasks. No reescribas la spec. Informa y, si la persona no dice otra cosa, reintenta la misma task de código. Tras varios fallos, para.

Máximo 9 rondas de código por fase. Si al llegar a 9 el bloque no cierra, estado **Fallida** en la spec y para.

## Cierre del bloque

Cuando no queda ninguna task de `code-developer` sin marcar:

1. `concept-developer` actualiza de una vez los docs que `ROUNDS.md` marcó desfasados y las tasks suyas sin marcar. No toca `SPEC.md` ni `PLAN.md` ni `TASKS.md` salvo las casillas de sus tasks. No inventa constitución ni arquitectura si la fase no lo pide.
2. `concept-tester` lee spec, plan, tasks, docs que mandan y el código tocado.
3. Escribe en `ROUNDS.md` un `## Cierre` con veredicto, ficheros de docs, observaciones.
4. Si pasa: marca las tasks de concepto del cierre. Pon en `SPEC.md` `Estado: **Implementada**` y la fecha de aprobación.
5. Si pasa con observaciones: una corrección de docs/redacción y un `concept-tester` otra vez. Sin gastar ronda de código.
6. Si falla: no marques. Informa. No abras issue ni PR.

## Git

No `git init`, `add`, `commit`, `push`, ni la API de GitHub, salvo que la persona lo pida en el mensaje. El rastro principal del trabajo sigue siendo `TASKS.md` y `ROUNDS.md`. Sin issues ni pull requests.

### Ramas

| Rama | Rol |
| --- | --- |
| `main` | Estable; solo se actualiza cuando la persona pide fusionar `staging` → `main`. |
| `staging` | Integración: recibe cada fase cerrada antes de llegar a `main`. |
| `phase/NN-nombre` | Rama de trabajo al **subir** una fase (ej. `phase/01-esqueleto`). |

### Subir una fase a git (petición explícita)

Cuando pida guardar, subir o publicar **una fase** (no hace falta que esté en `main`):

1. Actualiza `staging` con el remoto (`git fetch`; `git checkout staging`; `git merge origin/staging` o `git pull` si procede).
2. Crea o actualiza la rama `phase/NN-nombre` desde `staging`.
3. `commit-changes` con los ficheros nombrados de esa fase (pie `Phase: NN-nombre`, sin `Closes`/`Refs`).
4. Fusiona `phase/NN-nombre` en `staging` (`git checkout staging`; `git merge phase/NN-nombre`).
5. `launch-push` en `staging` (sube `staging` a `origin`).

No hagas commit directo en `main` al cerrar una fase.

### Pasar a `main` (petición explícita)

Solo si lo pide (p. ej. «fusiona staging con main», «sube staging a main»):

1. `git checkout main`; `git pull origin main`.
2. `git merge staging` (sin force).
3. `launch-push` en `main`.
4. Vuelve a `staging` si vas a seguir integrando fases.

Sin force push. Si hay conflicto, para y dilo.

## Skills auxiliares

Pensar: `help-me-to-think`. Constitución si falta: `setup-constitution`. Context7, modelos y sandbox: sus `/setup-*` y `/configure-models`. No forman parte de cada ronda.

## Continuar

«Continúa fase NN»: primera casilla sin marcar. Lee `ROUNDS.md` si existe. No relance la spec.

## Encargo (si hay subagente)

```text
Fase: <NN-nombre>
Ronda: <0-9|cierre>
Task: <TASK-NN|TASK-NN TASK-MM|->
```

Después: rutas de `SPEC.md`, `PLAN.md`, `TASKS.md`. El subagente lee solo su ronda del plan y su task. No usa número de issue ni huella.
