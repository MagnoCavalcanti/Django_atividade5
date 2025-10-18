from django.shortcuts import render
from django.db.models import Count, Sum, Q
from .models import Client, Order
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST


def get_clients(request):
    # Consultas avançadas: contar pedidos e somar totais por cliente
    clients = (
        Client.objects
        .annotate(order_count=Count('orders', filter=Q(orders__is_deleted=False)))
        .annotate(total_spent=Sum('orders__total', filter=Q(orders__is_deleted=False)))
    )

    # garantir que total_spent nunca seja None
    for c in clients:
        if c.total_spent is None:
            c.total_spent = 0

    return render(request, 'clients.html', {'clients': clients})


@require_POST
def delete_client(request, pk):
    """Soft delete a client by PK."""
    client = get_object_or_404(Client.objects.all_with_deleted() if hasattr(Client.objects, 'all_with_deleted') else Client._default_manager, pk=pk)
    client.delete()
    # retornar para a lista
    return redirect('get_clients')
