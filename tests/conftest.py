# -*- coding: utf-8 -*-
"""Shared fixtures."""
import pytest

from memoria.core.config import load_config
from memoria.graph import get_store
from memoria.memory.hub import MemoryHub


@pytest.fixture
def store():
    s = get_store(load_config())
    yield s
    s.clear()


@pytest.fixture
def hub(store):
    return MemoryHub(store)
