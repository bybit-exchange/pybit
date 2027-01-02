from pybit._websocket_stream import _V5WebSocketManager


def test_ticker_callback_keeps_previous_snapshot():
    manager = _V5WebSocketManager("Test WS", testnet=True)
    topic = "tickers.BTCUSDT"
    received = []
    manager._set_callback(topic, received.append)
    manager._process_normal_message(
        {
            "topic": topic,
            "type": "snapshot",
            "data": {"lastPrice": "10", "symbol": "BTCUSDT"},
        }
    )
    manager._process_normal_message(
        {"topic": topic, "type": "delta", "data": {"lastPrice": "11"}}
    )

    assert received[0]["data"]["lastPrice"] == "10"
    assert received[1]["data"] == {"lastPrice": "11", "symbol": "BTCUSDT"}
    assert received[1]["type"] == "snapshot"


def test_orderbook_callback_cannot_change_cached_levels():
    manager = _V5WebSocketManager("Test WS", testnet=True)
    topic = "orderbook.50.BTCUSDT"
    received = []
    manager._set_callback(topic, received.append)
    manager._process_normal_message(
        {
            "topic": topic,
            "type": "snapshot",
            "data": {"b": [["10", "3"]], "a": [], "u": 1, "seq": 1},
        }
    )
    received[0]["data"]["b"][0][1] = "0"
    manager._process_normal_message(
        {
            "topic": topic,
            "type": "delta",
            "data": {"b": [], "a": [["11", "2"]], "u": 2, "seq": 2},
        }
    )

    assert received[1]["data"]["b"] == [["10", "3"]]
    assert received[0]["data"]["a"] == []
    assert received[0]["data"]["u"] == 1
