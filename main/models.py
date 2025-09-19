from django.db import models
import uuid


class Wallet(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    balance = models.DecimalField(decimal_places=2, default=0, max_digits=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Wallet {self.id}, balance: {self.balance}"
