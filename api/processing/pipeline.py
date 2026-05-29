import threading

from .standard import StandardProcessor


PROCESSOR_REGISTRY = {
    'standard': StandardProcessor,
}


def get_order_processor(order):
    from api.models import Product
    items = order.to_dict().get('items') or []
    product_ids = [item.get('productId') for item in items if isinstance(item, dict)]
    pro_types = set()
    if product_ids:
        products = Product.query.filter(Product.id.in_(product_ids)).all()
        pro_types = set(p.product_type or 'standard' for p in products)
    if 'professional' in pro_types:
        return None
    return StandardProcessor()


def run_processing(app, order_id):
    from api.models import Order
    from app import db
    with app.app_context():
        db.session.expire_on_commit = False
        order = Order.query.filter_by(id=order_id).first()
        if not order:
            return
        processor = get_order_processor(order)
        if processor is None:
            return
        processor.process(order)
