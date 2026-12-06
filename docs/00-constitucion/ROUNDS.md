# Rondas — fase 00 Constitución

## Ronda 0

**Task:** TASK-01

**Veredicto:** pasa

- Índice `docs/README.md`: tabla con fases 00–09 (diez filas), enlaces a cada carpeta, nota de fases opcionales 08–09 y enlace a `CICLO.md`. Sin cambios necesarios.

## Ronda 1

**Tasks:** TASK-02, TASK-03

**Veredicto:** pasa

- Creado `docs/CONSTITUTION.md` (objetivo, alcance entra/no entra, principios, huecos).
- Huecos de la spec reiterados en constitución; no rellenados.
- `README.md` y `docs/README.md` enlazan constitución.
- `AGENTS.md`: tabla de documentos actualizada.

## Cierre

**Task:** TASK-04 (`concept-tester`)

**Veredicto:** pasa

- README, índice, `CONSTITUTION.md` y `SPEC.md` coinciden: una persona, local, sin login/candidaturas automáticas, ciclo en `docs/` sin issues ni PR.
- Escenario 2: alcance «No entra» cubre login automático y candidaturas.
- Sin observaciones de redacción ni documentación.

## Cierre de huecos (2026-12-06)

La persona pidió cerrar los huecos de esta fase y los de las tasks posteriores.

- Paquete: `job_finder`.
- Fuente real: solo LinkedIn.
- Constitución, esta spec, README e índice alineados con esas dos decisiones.

## Observación LinkedIn (2026-12-06)

La persona documentó la UI viva (cuenta logueada, Chrome por CDP): AI job search. Constitución y fases 05–06 actualizadas: sin caja clásica, sin `f_WT`, resultados en `/jobs/search-results/`, `geoId` verificado, anclas sin clases CSS hash.