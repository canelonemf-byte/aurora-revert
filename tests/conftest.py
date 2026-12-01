# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial. ORCID 0000-0001-8601-1963.
"""Configuración de pytest: hace importables los módulos de code/."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
