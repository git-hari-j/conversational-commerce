import os
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.resources import Resource
from app.core.config import settings

def setup_observability():
    if not settings.ENABLE_TRACING:
        return

    resource = Resource(attributes={
        "service.name": "agentic-commerce-backend"
    })

    trace_provider = TracerProvider(resource=resource)

    if settings.TRACE_BACKEND == "otel":
        # Configure OTLP exporter
        otlp_exporter = OTLPSpanExporter(endpoint=f"{settings.TRACE_ENDPOINT}/v1/traces")
        span_processor = BatchSpanProcessor(otlp_exporter)
        trace_provider.add_span_processor(span_processor)

    trace.set_tracer_provider(trace_provider)

def get_tracer(name: str):
    return trace.get_tracer(name)
