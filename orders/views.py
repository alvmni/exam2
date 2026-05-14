from django.core.exceptions import PermissionDenied
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Order

def role_required(allowed_roles):
    def decorator(view_func):
        def wrap(request, *args, **kwargs):
            if request.user.is_authenticated and request.user.role in allowed_roles:
                return view_func(request, *args, **kwargs)
            raise PermissionDenied
        return wrap
    return decorator

@login_required
def order_list(request):
    if request.user.is_manager:
        orders = Order.objects.all()
    elif request.user.is_client:
        orders = Order.objects.filter(user=request.user)
    else:
        raise PermissionDenied

    return render(request, 'orders/order_list.html', {'orders': orders})

@login_required
@role_required(['client'])
def order_create(request):
    pass

@login_required
@role_required(['manager', 'admin'])
def order_update(request, pk):
    order = get_object_or_404(Order, pk=pk)
    pass

@login_required
@role_required(['admin'])
def order_delete(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        order.delete()
        return redirect('orders:order_list')
    return render(request, 'orders/order_confirm_delete.html', {'order': order})