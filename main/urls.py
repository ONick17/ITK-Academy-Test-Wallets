from django.urls import path
from .views import WalletView, WalletOperationView


urlpatterns = [
    path(
            "wallets/<uuid:WALLET_UUID>",
            WalletView.as_view(),
            name="wallet"
        ),
    path(
            "wallets/<uuid:WALLET_UUID>/operation",
            WalletOperationView.as_view(),
            name="wallet-operation"
        ),
]
