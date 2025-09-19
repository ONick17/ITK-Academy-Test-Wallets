from django.shortcuts import get_object_or_404
from django.db import transaction
from .models import Wallet
from .serializers import WalletSerializer, WalletOperationSerializer
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response


class WalletView(APIView):
    def get(self, request, WALLET_UUID):
        wallet = get_object_or_404(Wallet, pk=WALLET_UUID)
        serializer = WalletSerializer(wallet)
        return Response(serializer.data)


class WalletOperationView(APIView):
    def post(self, request, WALLET_UUID):
        serializer = WalletOperationSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                            serializer.errors,
                            status=status.HTTP_400_BAD_REQUEST
                        )
        operation_type = serializer.validated_data["operation_type"]
        amount = serializer.validated_data["amount"]

        with transaction.atomic():
            wallet = get_object_or_404(
                                        Wallet.objects.select_for_update(),
                                        pk=WALLET_UUID
                                    )

            if operation_type == "DEPOSIT":
                wallet.balance += amount
            elif operation_type == "WITHDRAW":
                if wallet.balance < amount:
                    return Response(
                                    {"error": "Insufficient funds"},
                                    status=status.HTTP_400_BAD_REQUEST
                                )
                wallet.balance -= amount

            wallet.save()

        return Response(
                        WalletSerializer(wallet).data,
                        status=status.HTTP_200_OK
                    )
