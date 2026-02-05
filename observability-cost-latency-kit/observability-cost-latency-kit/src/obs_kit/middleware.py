from __future__ import annotations

from contextlib import contextmanager
from typing import Any, Dict, Iterator, Optional

from .tracing import JsonlTraceExporter, Span


@contextmanager
def traced_step(
    exporter: JsonlTraceExporter,
    name: str,
    trace_id: Optional[str] = None,
    parent_span_id: Optional[str] = None,
    attributes: Optional[Dict[str, Any]] = None,
) -> Iterator[Span]:
    span = Span(name=name, trace_id=trace_id or Span(name=name).trace_id, parent_span_id=parent_span_id)
    if attributes:
        span.attributes.update(attributes)
    try:
        yield span
        span.finish(status="ok")
    except Exception as e:
        span.finish(status="error", error={"message": str(e)})
        raise
    finally:
        exporter.export(span)
