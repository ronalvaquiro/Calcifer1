"""
Primera Dama — Stripe / GiveWP Checker
Exporta primera_dama_check() como punto de entrada público del módulo.

Uso desde calcifer.py:
    from Gateways.Charged.Stripe.primera_dama import primera_dama_check
"""
from .checker import primera_dama_check

__all__ = ["primera_dama_check"]
