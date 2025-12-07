"""Shared fixtures and utilities for tests."""

import pytest
import polars as pl
from typing import Dict, Any, List, Tuple


@pytest.fixture
def simple_schema() -> Dict[str, Any]:
    """Simple schema with basic types."""
    return {
        "name": pl.String,
        "age": pl.Int32,
        "score": pl.Float64,
    }


@pytest.fixture
def schema_with_list() -> Dict[str, Any]:
    """Schema with list field."""
    return {
        "name": pl.String,
        "tags": pl.List(pl.String),
    }


@pytest.fixture
def nested_schema() -> Dict[str, Any]:
    """Schema with nested struct."""
    return {
        "user": pl.Struct(
            [
                pl.Field("name", pl.String),
                pl.Field("age", pl.Int32),
            ]
        ),
    }


@pytest.fixture
def deeply_nested_schema() -> Dict[str, Any]:
    """Schema with deeply nested structures."""
    return {
        "level1": pl.Struct(
            [
                pl.Field(
                    "level2",
                    pl.Struct(
                        [
                            pl.Field(
                                "level3",
                                pl.Struct(
                                    [
                                        pl.Field("value", pl.String),
                                    ]
                                ),
                            ),
                        ]
                    ),
                ),
            ]
        ),
    }


@pytest.fixture
def all_primitive_types() -> List[Tuple[Any, type]]:
    """All primitive Polars to Python type mappings."""
    return [
        (pl.Int8, int),
        (pl.Int16, int),
        (pl.Int32, int),
        (pl.Int64, int),
        (pl.UInt8, int),
        (pl.UInt16, int),
        (pl.UInt32, int),
        (pl.UInt64, int),
        (pl.Float32, float),
        (pl.Float64, float),
        (pl.Boolean, bool),
        (pl.String, str),
        (pl.Utf8, str),
    ]


@pytest.fixture
def schema_formats(simple_schema):
    """All three schema formats for the same schema."""
    return {
        "dict": simple_schema,
        "pl_schema": pl.Schema(simple_schema),
        "iterable": list(simple_schema.items()),
    }


def assert_schema_equivalent(schema1: Any, schema2: Any) -> None:
    """Assert that two schemas are equivalent."""
    # Convert both to dict if needed
    if isinstance(schema1, pl.Schema):
        schema1 = dict(schema1)
    if isinstance(schema2, pl.Schema):
        schema2 = dict(schema2)

    assert schema1.keys() == schema2.keys()
    for key in schema1.keys():
        assert schema1[key] == schema2[key], (
            f"Field {key} differs: {schema1[key]} != {schema2[key]}"
        )
