"""Passthrough VITA-49 receive stub."""

from __future__ import annotations

from gnuradio import gr
import pmt


class vita49_receive(gr.basic_block):
    """Minimal GNU Radio block that forwards incoming PDUs unchanged."""

    def __init__(self) -> None:
        super().__init__(
            name="vita49_receive",
            in_sig=None,
            out_sig=None,
        )
        self._in_port = pmt.intern("in")
        self._out_port = pmt.intern("out")

        self.message_port_register_in(self._in_port)
        self.message_port_register_out(self._out_port)
        self.set_msg_handler(self._in_port, self._handle_msg)

    def _handle_msg(self, msg: pmt.pmt_t) -> None:
        """Forward the PDU untouched.

        TODO: replace passthrough with real VITA-49 parsing.
        """

        # Placeholder passthrough until the VITA-49 library is integrated.
        self.message_port_pub(self._out_port, msg)
