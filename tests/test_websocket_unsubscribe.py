import json

import pytest

from pybit._websocket_stream import _V5WebSocketManager


class _FakeWS:
    def __init__(self):
        self.sent = []

    def send(self, message):
        self.sent.append(json.loads(message))


@pytest.fixture
def manager(monkeypatch):
    manager = _V5WebSocketManager("Test WS", testnet=True)
    manager.ws = _FakeWS()
    monkeypatch.setattr(manager, "is_connected", lambda: True)
    return manager


def _reply(manager, request, success=True):
    manager._handle_incoming_message(
        {"op": request["op"], "req_id": request["req_id"], "success": success}
    )


def test_unsubscribe_keeps_other_symbols_of_the_same_subscription(manager):
    received = []
    manager.subscribe(
        "publicTrade.{symbol}", received.append, ["BTCUSDT", "ETHUSDT"]
    )

    manager.unsubscribe("publicTrade.BTCUSDT")
    request = manager.ws.sent[-1]
    assert request["op"] == "unsubscribe"
    assert request["args"] == ["publicTrade.BTCUSDT"]
    _reply(manager, request)

    # Reconnecting resubscribes from these, so only ETHUSDT may remain.
    assert manager.get_subscription_topics() == ["publicTrade.ETHUSDT"]
    message = {"topic": "publicTrade.ETHUSDT", "data": []}
    manager._handle_incoming_message(message)
    assert received == [message]

    # The topic can be subscribed to again.
    manager.subscribe("publicTrade.{symbol}", received.append, "BTCUSDT")


def test_unsubscribe_matches_the_whole_topic(manager):
    manager.subscribe("execution.fast", print, "unused")
    manager.subscribe("execution", print)

    manager.unsubscribe("execution")
    request = manager.ws.sent[-1]
    assert request["args"] == ["execution"]
    _reply(manager, request)

    assert manager.get_subscription_topics() == ["execution.fast"]
    assert list(manager.callback_directory) == ["execution.fast"]


def test_unsubscribe_from_each_symbol_before_any_reply(manager):
    topics = ["tickers.BTCUSDT", "tickers.ETHUSDT"]
    manager.subscribe("tickers.{symbol}", print, ["BTCUSDT", "ETHUSDT"])

    for topic in topics:
        manager.unsubscribe(topic)
    requests = manager.ws.sent[1:]
    assert [request["args"] for request in requests] == [[t] for t in topics]
    for request in reversed(requests):
        _reply(manager, request)

    assert manager.subscriptions == {}
    assert manager.callback_directory == {}


def test_failed_unsubscribe_keeps_the_subscription(manager):
    manager.subscribe("tickers.{symbol}", print, "BTCUSDT")

    manager.unsubscribe("tickers.BTCUSDT")
    _reply(manager, manager.ws.sent[-1], success=False)

    assert manager.get_subscription_topics() == ["tickers.BTCUSDT"]
    assert list(manager.callback_directory) == ["tickers.BTCUSDT"]


def test_unsubscribe_from_unknown_topic_sends_nothing(manager):
    manager.subscribe("tickers.{symbol}", print, "BTCUSDT")
    sent = len(manager.ws.sent)

    manager.unsubscribe("tickers.BTC")

    assert len(manager.ws.sent) == sent


def test_unsubscribe_send_failure_clears_pending_request(manager, monkeypatch):
    topic = "tickers.BTCUSDT"
    manager.subscribe("tickers.{symbol}", print, "BTCUSDT")

    def fail_send(message):
        raise OSError("socket closed")

    monkeypatch.setattr(manager.ws, "send", fail_send)
    with pytest.raises(OSError, match="socket closed"):
        manager.unsubscribe(topic)

    assert manager.pending_unsubscriptions == {}
    assert manager.get_subscription_topics() == [topic]
    assert topic in manager.callback_directory


def test_reset_discards_unacknowledged_unsubscribe(manager):
    topic = "tickers.BTCUSDT"
    manager.subscribe("tickers.{symbol}", print, "BTCUSDT")
    manager.unsubscribe(topic)
    request = manager.ws.sent[-1]

    manager._reset()
    _reply(manager, request)

    assert manager.pending_unsubscriptions == {}
    assert manager.get_subscription_topics() == [topic]
    assert topic in manager.callback_directory


def test_duplicate_unsubscribe_cannot_remove_a_new_subscription(manager):
    topic = "tickers.BTCUSDT"
    manager.subscribe("tickers.{symbol}", print, "BTCUSDT")
    manager.unsubscribe(topic)
    request = manager.ws.sent[-1]

    manager.unsubscribe(topic)
    assert [msg for msg in manager.ws.sent if msg["op"] == "unsubscribe"] == [request]

    _reply(manager, request)
    manager.subscribe("tickers.{symbol}", print, "BTCUSDT")
    _reply(manager, request)
    assert manager.get_subscription_topics() == [topic]
    assert topic in manager.callback_directory


def test_unsubscribe_removes_all_occurrences_of_a_topic(manager):
    topic = "tickers.BTCUSDT"
    manager.subscribe("tickers.{symbol}", print, ["BTCUSDT", "ETHUSDT", "BTCUSDT"])

    manager.unsubscribe(topic)
    _reply(manager, manager.ws.sent[-1])

    assert manager.get_subscription_topics() == ["tickers.ETHUSDT"]
    assert list(manager.callback_directory) == ["tickers.ETHUSDT"]
