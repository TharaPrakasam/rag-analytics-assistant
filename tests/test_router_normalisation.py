def normalise_route(value: str) -> str:
    route = value.strip().upper()
    return route if route in {"SQL", "RAG", "HYBRID"} else "HYBRID"


def test_router_normalisation():
    assert normalise_route(" sql ") == "SQL"
    assert normalise_route("rag") == "RAG"
    assert normalise_route("HYBRID") == "HYBRID"
    assert normalise_route("I think SQL") == "HYBRID"
