async def test_create_item(client) -> None:
    resp = await client.post("/items", json={"name": "Widget", "price": 9.99})
    assert resp.status_code == 201
    body = resp.json()
    assert body["id"] == 1
    assert body["name"] == "Widget"


async def test_list_items_empty(client) -> None:
    resp = await client.get("/items")
    assert resp.status_code == 200
    assert resp.json() == []


async def test_get_item_missing_returns_404(client) -> None:
    resp = await client.get("/items/999")
    assert resp.status_code == 404


async def test_get_item_non_integer_id_returns_422(client) -> None:
    resp = await client.get("/items/abc")
    assert resp.status_code == 422
