# agent_rules/__init__.py
# Este módulo contiene las reglas de validación específicas para cada agente zoonótico.
# Permite definir validaciones particulares según el código del agente detectado en el campo recId.

from .agent_config import AGENT_SPECIFIC_RULES

__all__ = ["AGENT_SPECIFIC_RULES"]
