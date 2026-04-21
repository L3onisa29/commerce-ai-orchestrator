from __future__ import annotations

from typing import Any
from typing_extensions import TypedDict

from langgraph.graph import END, START, StateGraph


class ProductWorkflowState(TypedDict, total=False):
    source: str
    raw_payload: dict[str, Any]
    trigger: str
    extracted_fields: dict[str, Any]
    seo_copy: str
    order_status: str


def extract_fields(state: ProductWorkflowState) -> ProductWorkflowState:
    payload = state.get("raw_payload", {})
    title = payload.get("title", "Untitled product")
    return {
        **state,
        "extracted_fields": {
            "title": title,
            "sku": payload.get("sku", "SKU-BOOTSTRAP"),
            "category": payload.get("category", "general"),
        },
    }


def generate_copy(state: ProductWorkflowState) -> ProductWorkflowState:
    fields = state.get("extracted_fields", {})
    title = fields.get("title", "Product")
    category = fields.get("category", "general")
    return {
        **state,
        "seo_copy": f"{title} ready for {category} campaigns and merchant review.",
    }


def update_order_status(state: ProductWorkflowState) -> ProductWorkflowState:
    return {
        **state,
        "order_status": "catalog_enriched",
    }


graph_builder = StateGraph(ProductWorkflowState)
graph_builder.add_node("extract_fields", extract_fields)
graph_builder.add_node("generate_copy", generate_copy)
graph_builder.add_node("update_order_status", update_order_status)
graph_builder.add_edge(START, "extract_fields")
graph_builder.add_edge("extract_fields", "generate_copy")
graph_builder.add_edge("generate_copy", "update_order_status")
graph_builder.add_edge("update_order_status", END)

product_workflow = graph_builder.compile()
