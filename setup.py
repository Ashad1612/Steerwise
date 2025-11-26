#!/usr/bin/env python
"""
Setup script for Unified Multi-Cloud Architecture
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="unified-multi-cloud",
    version="1.0.0",
    author="Platform Engineering Team",
    description="Unified abstraction layer for AWS, Azure, and GCP",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=[
        "boto3>=1.26.0",
        "azure-identity>=1.13.0",
        "azure-mgmt-compute>=31.0.0",
        "google-cloud-compute>=1.13.0",
        "google-cloud-storage>=2.10.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.20.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
    },
)
