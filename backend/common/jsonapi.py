from typing import Any, Dict, List, Optional

JSONAPI_CONTENT_TYPE = "application/vnd.api+json"

def resource(type_: str, id_: str, attributes: Dict[str, Any], links: Optional[Dict[str, Any]] = None):
    return {
        "data": {
            "type": type_,
            "id": str(id_),
            "attributes": attributes,
            "links": links or {},
        }
    }

def collection(type_: str, items: List[Dict[str, Any]], page_number: int, page_size: int, total: int, base_url: str):
    data = []
    for item in items:
        data.append({
            "type": type_,
            "id": str(item["id"]),
            "attributes": {k: v for k, v in item.items() if k != "id"},
            "links": { "self": f"{base_url}/{item['id']}" }
        })
    meta = {
        "page": {
            "number": page_number,
            "size": page_size,
            "total": total,
            "pages": (total + page_size - 1) // page_size
        }
    }
    links = { "self": f"{base_url}?page[number]={page_number}&page[size]={page_size}" }
    return {"data": data, "links": links, "meta": meta}

def error(status: int, title: str, detail: str, pointer: Optional[str] = None):
    err = { "errors": [{ "status": str(status), "title": title, "detail": detail }] }
    if pointer:
        err["errors"][0]["source"] = {"pointer": pointer}
    return err
