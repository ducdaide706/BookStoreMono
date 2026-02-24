# cart/models.py
from django.db import models
from django.conf import settings
from books.models import Book

class Cart(models.Model):
    customer = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'cart'

    def __str__(self):
        return f"Giỏ hàng của {self.customer.email}"

    def get_total_price(self):
        """
        Tính tổng tiền của toàn bộ giỏ hàng (tổng của tất cả CartItem)
        """
        return sum(item.get_subtotal() for item in self.items.all())

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    book = models.ForeignKey('books.Book', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = 'cart_item'
        unique_together = ('cart', 'book')

    def __str__(self):
        return f"{self.quantity} x {self.book.title}"

    def get_subtotal(self):
        """
        Tính thành tiền của 1 mục trong giỏ
        """
        return self.quantity * self.book.price