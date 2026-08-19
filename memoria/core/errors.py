# -*- coding: utf-8 -*-
"""Exception hierarchy for memoria."""


class MemoriaError(Exception):
    """Base class for all memoria errors."""

    def __init__(self, message: str = "", code: str = "memoria_error"):
        super().__init__(message)
        self.message = message
        self.code = code


class ConfigError(MemoriaError):
    def __init__(self, message: str = ""):
        super().__init__(message, "config_error")


class GraphError(MemoriaError):
    def __init__(self, message: str = ""):
        super().__init__(message, "graph_error")


class QueryError(MemoriaError):
    def __init__(self, message: str = ""):
        super().__init__(message, "query_error")


class IngestionError(MemoriaError):
    def __init__(self, message: str = ""):
        super().__init__(message, "ingestion_error")


class ExtractionError(MemoriaError):
    def __init__(self, message: str = ""):
        super().__init__(message, "extraction_error")


class RetrievalError(MemoriaError):
    def __init__(self, message: str = ""):
        super().__init__(message, "retrieval_error")


class ProviderError(MemoriaError):
    def __init__(self, message: str = ""):
        super().__init__(message, "provider_error")
