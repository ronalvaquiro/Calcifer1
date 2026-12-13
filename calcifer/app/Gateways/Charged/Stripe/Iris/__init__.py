"""
Iris — Stripe Checker
Exporta iris_check() como punto de entrada público del módulo.

Uso desde calcifer.py:
    from Gateways.Charged.Stripe.Iris import iris_check
"""
from .checker import iris_check

__all__ = ["iris_check"]
