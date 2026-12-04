from django import template
from django.templatetags.static import static

register = template.Library()

IMAGE_BY_SKU = {
    "SKU-CAFE": "cafe.svg",
    "SKU-LIVRO": "livro.svg",
    "SKU-CADERNO": "caderno.svg",
}
IMAGE_BY_CATEGORY = {
    "bebidas": "cafe.svg",
    "livros": "livro.svg",
    "acessorios": "caderno.svg",
}
LOW_STOCK_LIMIT = 5


def _file_for(product):
    sku = getattr(product, "sku", "")
    category = getattr(getattr(product, "category", None), "slug", "")
    return IMAGE_BY_SKU.get(sku) or IMAGE_BY_CATEGORY.get(category) or "generico.svg"


@register.filter
def product_image(product):
    """URL estatica da ilustracao local do produto (nunca depende de rede)."""
    return static(f"img/produtos/{_file_for(product)}")


@register.filter
def stock_label(product):
    if not getattr(product, "active", True):
        return "Indisponível"
    stock = int(getattr(product, "stock", 0))
    if stock <= 0:
        return "Sem estoque"
    if stock <= LOW_STOCK_LIMIT:
        return f"Últimas {stock} unidade{'s' if stock != 1 else ''}"
    return "Em estoque"


@register.filter
def stock_tone(product):
    if not getattr(product, "active", True) or int(getattr(product, "stock", 0)) <= 0:
        return "bad"
    return "warn" if int(product.stock) <= LOW_STOCK_LIMIT else "ok"


@register.filter
def line_total(item):
    return item.product.price_cents * item.quantity
