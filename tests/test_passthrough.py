"""Smoke tests for VITA-49 stub blocks."""

from __future__ import annotations

import pmt
import pytest

from gnuradio.vita49 import vita49_receive, vita49_transmit


def _fake_pdu() -> pmt.pmt_t:
    data = bytes([0x01, 0x02, 0x03])
    return pmt.cons(pmt.PMT_NIL, pmt.init_u8vector(len(data), data))


def test_vita49_receive_passthrough(monkeypatch: pytest.MonkeyPatch) -> None:
    block = vita49_receive.vita49_receive()
    captured: list[tuple[pmt.pmt_t, pmt.pmt_t]] = []

    def _capture(port: pmt.pmt_t, msg: pmt.pmt_t) -> None:
        captured.append((port, msg))

    monkeypatch.setattr(block, "message_port_pub", _capture)

    msg = _fake_pdu()
    block._handle_msg(msg)

    assert captured == [(block._out_port, msg)]


def test_vita49_transmit_passthrough(monkeypatch: pytest.MonkeyPatch) -> None:
    block = vita49_transmit.vita49_transmit()
    captured: list[tuple[pmt.pmt_t, pmt.pmt_t]] = []

    def _capture(port: pmt.pmt_t, msg: pmt.pmt_t) -> None:
        captured.append((port, msg))

    monkeypatch.setattr(block, "message_port_pub", _capture)

    msg = _fake_pdu()
    block._handle_msg(msg)

    assert captured == [(block._out_port, msg)]
