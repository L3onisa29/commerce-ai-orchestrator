from __future__ import annotations

from uuid import uuid4

from rest_framework import serializers, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .graph import product_workflow


class ProductIngestRequestSerializer(serializers.Serializer):
    source = serializers.CharField(max_length=120)
    raw_payload = serializers.JSONField()
    trigger = serializers.CharField(max_length=120)


class ProductIngestWorkflowView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = ProductIngestRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        workflow_state = product_workflow.invoke(serializer.validated_data)
        return Response(
            {
                "workflow_id": str(uuid4()),
                "status": "accepted",
                "result": workflow_state,
            },
            status=status.HTTP_202_ACCEPTED,
        )
