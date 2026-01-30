"""
Setup configuration for security-toolkit
"""
from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding='utf-8') if readme_file.exists() else ""

# Read version
version = {}
with open("security_toolkit/__version__.py") as f:
    exec(f.read(), version)

setup(
    name="security-toolkit",
    version=version['__version__'],
    author="Your Name",
    author_email="your.email@example.com",
    description="A simple security scanning toolkit for Python projects",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/security-toolkit",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Security",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "bandit>=1.7.0",
        "safety>=2.0.0",
        "pip-audit>=2.0.0",
    ],
    entry_points={
        'console_scripts': [
            'security-scan=security_toolkit.cli:main',
        ],
    },
)
