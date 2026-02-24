# books/forms.py (tạo file mới nếu chưa có)
from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'price', 'stock']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tên sách'}),
            'author': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tác giả'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Giá (VND)'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Số lượng tồn kho'}),
        }