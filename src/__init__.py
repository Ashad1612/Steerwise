"""
Package initialization
"""

__version__ = "1.0.0"
__author__ = "Platform Engineering Team"
__description__ = "Unified Multi-Cloud Architecture for AWS, Azure, and GCP"

import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
