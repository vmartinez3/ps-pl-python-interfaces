"""
setup.py

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from setuptools import setup, find_packages

setup(
    name="ps-app",
    version="1.0",
    packages=find_packages(where="src"),  # <- look inside src/
    package_dir={"": "src"},  # <- src is the root
    description="PS-PL Interfaces project demo in Python",
    python_requires=">=3.10",
    author="Valentín Martínez López",
    author_email="vmartinez@gradiant.org",
    license="Gradiant",
    install_requires=[
        "numpy",
        "scipy",
        "matplotlib",
        "inotify_simple",
        "gpiod",
        "pytest",
        "pylint",
        "pandas",
    ],
    extras_require={
        "dev": ["pytest", "pylint", "pandas"],
    },
)
