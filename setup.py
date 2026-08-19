# -*- coding: utf-8 -*-
"""Fallback setup.py for legacy tooling (prefer pyproject.toml)."""
from setuptools import setup, find_packages

setup(
    name="memoria",
    version="0.1.0",
    description="Graph-Native Context & Accountable AI Memory Infrastructure",
    packages=find_packages(include=["memoria", "memoria.*"]),
    python_requires=">=3.9",
    install_requires=["fastapi>=0.110.0", "uvicorn>=0.27.0", "pydantic>=2.5.0"],
    entry_points={"console_scripts": ["memoria=memoria.cli.main:main"]},
)
