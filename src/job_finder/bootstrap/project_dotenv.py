"""Carga `.env` de la raíz al importar bootstrap (sin pisar variables ya definidas)."""

from dotenv import load_dotenv

from job_finder.shared.project_paths import PROJECT_ROOT


def load_project_env() -> None:
    path = PROJECT_ROOT / ".env"
    if path.is_file():
        load_dotenv(path, override=False)
