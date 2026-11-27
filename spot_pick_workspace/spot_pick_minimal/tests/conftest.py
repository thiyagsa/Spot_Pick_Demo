import os
import sys
import pytest

# Dynamically wire module root boundaries before executing test assertions
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
