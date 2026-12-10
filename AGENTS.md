# Agentes

Proyecto local. Una fase cada vez. Spec, plan y tasks **ya están** en `docs/<fase>/`.

El orquestador es la skill `delivery-workflow` adaptada (`.agents/skills/delivery-workflow/SKILL.md`). El contrato está en `docs/CICLO.md`. Si chocan, manda el ciclo.

No es el paquete APM completo de venturars/delivery-workflow: no hay issues, PR, `issue-spec` ni git automático.

## Orquestador

Cuando la persona pide implementar o continuar una fase:

1. Sigue `docs/CICLO.md` y la skill `delivery-workflow`.
2. No crees spec, plan ni tasks. No abras issues ni pull requests.
3. No uses git ni GitHub salvo que lo pida en el mismo mensaje. Al subir una fase: rama `phase/NN-nombre` → merge en `staging` → push `staging`. `main` solo si pide fusionar `staging` → `main` (`docs/CICLO.md`).
4. Empieza en la primera casilla `- [ ]` de `docs/<fase>/TASKS.md`.
5. Si la spec tiene huecos sin respuesta, para y pregunta.

## Subagentes

Misma definición en Cursor (`.cursor/agents/`) y OpenCode (`.opencode/agents/`). En OpenCode no llevan el campo `skills:` del frontmatter (el proveedor `openai-compatible` lo reenvía); las skills se nombran en el texto.

| Rol | Qué hace aquí |
| --- | --- |
| `code-developer` | Código de una task de una ronda. No edita `docs/` ni la spec. |
| `code-tester` | Tests y suite de la ronda. No toca producción ni docs. |
| `concept-developer` | Solo lo que `TASKS.md` ya pide (README, docs). En el cierre, docs desfasados. No reescribe spec/plan/tasks al arrancar. |
| `concept-tester` | Al cerrar: spec, docs y código coinciden. No edita. |

## Skills

En `.agents/skills/`:

- `delivery-workflow` — orquestador
- `say-it-straight` — prosa de docs
- `layered-architecture-guideline` — capas (fase 01 en adelante)
- `data-protection-guideline` — si `docs/CONSTITUTION.md` tiene `## Datos personales`
- `help-me-to-think`, `interview-with-repo`, `interview-free` — pensar; no crean issue
- `setup-constitution` — `docs/CONSTITUTION.md` si falta; no pisa este `AGENTS.md`
- `setup-context7`, `configure-models`, `setup-auto-configure-models` — entorno (`setup-auto-configure-models` para si no hay `apm.yml`)
- `setup-sandbox`, `expand-sandbox` — sandbox local
- `commit-changes`, `launch-push` — git **solo** si la persona lo pide; sin `Closes #`; ver ramas en `docs/CICLO.md`

En OpenCode hay un `/comando` por skill en `.opencode/commands/` (p. ej. `/repo-map`).

## Documentos

- `README.md` — resumen y enlace a constitución
- `docs/README.md` — índice de las diez fases
- `docs/CICLO.md` — implementación por fase
- `docs/CONSTITUTION.md` — objetivo, alcance, principios y datos personales
- `docs/CONTRIBUTING.md` — ramas, verificación y contribución
- `docs/DATOS.md` — registro orientativo de tratamiento de datos
- `docs/dpia.md` — DPIA orientativa (art. 35 RGPD)
- `docs/ai-act.md` — clasificación orientativa AI Act
- `docs/system-card.md` — ficha del sistema
- `docs/security.md` — threat model orientativo
- `LICENSE` / `NOTICE` — licencia Apache 2.0 del repositorio
- `docs/ARCHITECTURE.md` cuando exista
- `docs/STYLE.md` cuando exista
- `docs/COMMANDS.md` cuando exista
