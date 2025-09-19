from rest_framework.test import APITestCase
from rest_framework import status
from .models import Wallet
from django.urls import reverse


class WalletAPITests(APITestCase):
    def setUp(self):
        self.wallet = Wallet.objects.create(balance=100)

    def test_get_balance_okay(self):
        url = reverse("wallet", args=[self.wallet.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(str(response.data["balance"]), "100.00")

    def test_get_balance_wrong_id(self):
        url = reverse("wallet", args=["00000000-0000-0000-0000-000000000000"])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_deposit_okay(self):
        url = reverse("wallet-operation", args=[self.wallet.id])
        data = {"operation_type": "DEPOSIT", "amount": "50.00"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.wallet.refresh_from_db()
        self.assertEqual(str(self.wallet.balance), "150.00")

    def test_deposit_wrong_id(self):
        url = reverse(
                        "wallet-operation",
                        args=["00000000-0000-0000-0000-000000000000"]
                    )
        data = {"operation_type": "DEPOSIT", "amount": "50.00"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_deposit_negative_value(self):
        url = reverse("wallet-operation", args=[self.wallet.id])
        data = {"operation_type": "DEPOSIT", "amount": "-50.00"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.wallet.refresh_from_db()
        self.assertEqual(str(self.wallet.balance), "100.00")

    def test_withdraw_okay(self):
        url = reverse("wallet-operation", args=[self.wallet.id])
        data = {"operation_type": "WITHDRAW", "amount": "30.00"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.wallet.refresh_from_db()
        self.assertEqual(str(self.wallet.balance), "70.00")

    def test_withdraw_wrong_id(self):
        url = reverse(
                        "wallet-operation",
                        args=["00000000-0000-0000-0000-000000000000"]
                    )
        data = {"operation_type": "WITHDRAW", "amount": "30.00"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_withdraw_negative_value(self):
        url = reverse("wallet-operation", args=[self.wallet.id])
        data = {"operation_type": "WITHDRAW", "amount": "-30.00"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.wallet.refresh_from_db()
        self.assertEqual(str(self.wallet.balance), "100.00")

    def test_withdraw_too_much_value(self):
        url = reverse("wallet-operation", args=[self.wallet.id])
        data = {"operation_type": "WITHDRAW", "amount": "200.00"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.wallet.refresh_from_db()
        self.assertEqual(str(self.wallet.balance), "100.00")

    def test_wrong_url(self):
        url = "/api/v1/wallets/invalid-uuid/operation"
        data = {"operation_type": "DEPOSIT", "amount": "50.00"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_operation_wrong_operation_type(self):
        url = reverse("wallet-operation", args=[self.wallet.id])
        data = {"operation_type": "TRANSFER", "amount": "50.00"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.wallet.refresh_from_db()
        self.assertEqual(str(self.wallet.balance), "100.00")

    def test_operation_wrong_amount_type(self):
        url = reverse("wallet-operation", args=[self.wallet.id])
        data = {"operation_type": "DEPOSIT", "amount": "abc"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.wallet.refresh_from_db()
        self.assertEqual(str(self.wallet.balance), "100.00")
