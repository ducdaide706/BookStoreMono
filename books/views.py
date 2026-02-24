from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Book
from cart.models import Cart, CartItem
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from .forms import BookForm

# books/views.py
from django.shortcuts import render
from .models import Book

def book_list(request):
    books = Book.objects.all()  
    print("Số lượng sách tìm thấy:", books.count())  
    print("Danh sách sách:", list(books.values('id', 'title', 'author', 'price', 'stock')))
    
    return render(request, 'books/book_list.html', {'books': books})


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/book_detail.html', {'book': book})

@staff_member_required  # Chỉ admin (staff) mới truy cập được
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f"Đã thêm sách mới: {form.cleaned_data['title']}")
            return redirect('book_list')  # Quay về danh sách sách
    else:
        form = BookForm()
    
    return render(request, 'books/add_book.html', {'form': form})

@login_required
def add_to_cart(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    
    # Lấy hoặc tạo giỏ hàng
    cart, created = Cart.objects.get_or_create(customer=request.user)
    
    # Kiểm tra tồn kho
    if book.stock < 1:
        messages.error(request, f"Sách '{book.title}' đã hết hàng!")
        return redirect('book_list')
    
    # Thêm hoặc cập nhật CartItem
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        book=book,
        defaults={'quantity': 1}
    )
    
    if not created:
        if cart_item.quantity + 1 <= book.stock:
            cart_item.quantity += 1
            cart_item.save()
        else:
            messages.error(request, f"Không đủ số lượng sách '{book.title}' trong kho!")
            return redirect('book_detail', pk=book_id)
    
    messages.success(request, f"Đã thêm '{book.title}' vào giỏ hàng!")
    return redirect('cart_detail')