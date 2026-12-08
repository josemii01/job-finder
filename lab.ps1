# Jupyter desde la raíz del proyecto. No pases notebooks/ como argumento (cambia el root).
Set-Location $PSScriptRoot
uv run jupyter lab --notebook-dir=.
