# Agentes

Proyecto local. Una fase cada vez. Spec, plan y tasks **ya están** en `docs/<fase>/`. El ciclo de implementación está en `docs/CICLO.md`.

## Orquestador

Cuando la persona pide implementar o continuar una fase:

1. Sigue `docs/CICLO.md`.
2. No crees spec, plan ni tasks. No abras issues ni pull requests.
3. No uses git ni GitHub salvo que lo pida en el mismo mensaje.
4. Empieza en la primera casilla `- [ ]` de `docs/<fase>/TASKS.md`.
5. Si la spec tiene huecos sin respuesta, para y pregunta.

## Subagentes

| Rol | Qué hace aquí |
| --- | --- |
| `code-developer` | Código de una task de una ronda. No edita `docs/` ni la spec. |
| `code-tester` | Tests y suite de la ronda. No toca producción ni docs. |
| `concept-developer` | Solo lo que `TASKS.md` ya pide (README, docs). En el cierre, docs desfasados. No reescribe spec/plan/tasks. |
| `concept-tester` | Al cerrar: spec, docs y código coinciden. No edita. |

## Documentos

- `README.md`
- `docs/README.md`
- `docs/CICLO.md`
- `docs/CONSTITUTION.md` cuando exista
- `docs/ARCHITECTURE.md` cuando exista
