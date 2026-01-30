"""
Security Toolkit - A Python security scanning toolkit

A simple, reusable security scanner for Python projects.
"""

__version__ = "0.1.0"
__author__ = "Security Toolkit Contributors"

from .core import SecurityScanner, scan_project

__all__ = ['SecurityScanner', 'scan_project']
