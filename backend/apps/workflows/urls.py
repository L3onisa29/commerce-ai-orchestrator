from django.urls import path

from .views import ProductIngestWorkflowView

urlpatterns = [
    path("product-ingest/", ProductIngestWorkflowView.as_view(), name="product-ingest"),
]
