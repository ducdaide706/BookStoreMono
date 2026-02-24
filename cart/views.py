from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem
from books.models import Book

@login_required
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(customer=request.user)
    cart_items = cart.items.select_related('book').all()
    
    total = cart.get_total_price()
    
    context = {
        'cart': cart,
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'cart/cart_detail.html', context)


@login_required
def update_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__customer=request.user)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 0))
        
        if quantity > 0:
            if quantity <= cart_item.book.stock:
                cart_item.quantity = quantity
                cart_item.save()
                messages.success(request, "Cập nhật số lượng thành công!")
            else:
                messages.error(request, "Số lượng vượt quá tồn kho!")
        else:
            cart_item.delete()
            messages.info(request, "Đã xóa sản phẩm khỏi giỏ hàng.")
    
    return redirect('cart_detail')


@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__customer=request.user)
    cart_item.delete()
    messages.info(request, "Đã xóa sản phẩm khỏi giỏ hàng.")
    return redirect('cart_detail')