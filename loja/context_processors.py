from django.db import OperationalError, ProgrammingError
from django.db.models import Sum


def store_context(request):
    """Quantidade de itens no carrinho, para o indicador de status da loja."""
    user = getattr(request, "user", None)
    if not user or not user.is_authenticated:
        return {}
    try:
        from loja.models import CartItem

        total = CartItem.objects.filter(cart__owner=user).aggregate(total=Sum("quantity"))["total"] or 0
    except (OperationalError, ProgrammingError):
        return {}
    return {"cart_count": total}
