import logging
logger = logging.getLogger("inventory.events")

def emit_inventory_event(event_type: str, product_id: str, quantity: int, request_id: str):
    logger.info("inventory_event", extra={
        "event": event_type,
        "product_id": product_id,
        "quantity": quantity,
        "request_id": request_id
    })
