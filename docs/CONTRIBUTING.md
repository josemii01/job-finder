# Cómo contribuir a job-finder

Guía para proponer cambios en este repositorio. El producto es **uso personal** (una persona, un equipo); si colaboras, respeta que los datos sensibles **no** van en git.

## Antes de empezar

Lee, en este orden:

1. [AGENTS.md](../AGENTS.md) — reglas para agentes y humanos.
2. [CONSTITUTION.md](CONSTITUTION.md) — objetivo, alcance y principios.
3. [CICLO.md](CICLO.md) — cómo se implementan las fases (spec, plan y tasks ya existen en `docs/<fase>/`).
4. [README.md](../README.md) — entorno, comandos y verificación.
5. [DATOS.md](DATOS.md) — qué datos hay en local y qué puede salir del equipo.

## Reglas que no se rompen

Haz:

- Trabaja por **fases** ya definidas en `docs/` o por cambios acotados acordados con el titular.
- Abre pull requests contra **`staging`**, no contra `main`.
- Commits en **inglés** con [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/).
- Ejecuta la verificación local antes de pedir merge (abajo).

No hagas:

- No subas `.env`, `profile.md`, `criteria.yaml`, `data/`, ni salidas del notebook con ofertas reales.
- No automatices login en LinkedIn, candidaturas ni mensajes a empresas.
- No copies código con licencia incompatible (véase constitución).
- No cites números de issue ni URL de pull request en `README.md` ni en `docs/` (prosa del proyecto).

## Flujo de git

Detalle completo: [CICLO.md](CICLO.md). Resumen:

1. Parte de **`staging`** actualizado.
2. Para una fase: rama `phase/NN-nombre` (ej. `phase/15-ejemplo`).
3. Implementa según `TASKS.md` de esa fase; deja rastro en `ROUNDS.md`.
4. Con OK del titular: commit, push de la rama de fase y **pull request → `staging`**.
5. **`main`** solo cuando el titular pida fusionar `staging` → `main`.

No hace falta abrir issues de GitHub para el ciclo diario; el tablero es la documentación de fase.

## Comprobaciones locales

Desde la raíz del proyecto:

```text
uv sync
uv run pytest
uv run ruff check
uv run ruff format --check
uv run lint-imports
```

Si alguna falla, corrígela antes de pedir revisión. Si no puedes ejecutarla (p. ej. sin Chrome), dilo en la pull request.

## Convenciones de commits

```text
tipo: qué hace el cambio
```

| Tipo | Uso |
| --- | --- |
| `feat` | Funcionalidad nueva |
| `fix` | Corrección de error |
| `docs` | Solo documentación |
| `test` | Pruebas |
| `refactor` | Cambio interno sin cambiar comportamiento |
| `chore` | Mantenimiento, dependencias, config |

## Seguridad y privacidad

- Threat model orientativo: [security.md](security.md).
- Tratamiento de datos: [DATOS.md](DATOS.md).
- Para reportar una vulnerabilidad en el **código del repositorio**, abre un [Security Advisory](https://github.com/josemii01/job-finder/security/advisories/new) en GitHub o contacta al titular del repo de forma privada. No publiques credenciales ni dumps de `data/` en issues públicas.

## Licencia

El código se publica bajo [Apache License 2.0](../LICENSE). Al contribuir, aceptas que tu aportación se licencia igual (sección 5 de la licencia). Conserva [NOTICE](../NOTICE) si reutilizas el proyecto.