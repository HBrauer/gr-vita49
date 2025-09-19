# gr-vita49

`gr-vita49` provides placeholder GNU Radio PDU-domain blocks for VITA-49 pipelines. The project currently only contains passthrough stubs that will later integrate with a dedicated VITA-49 library.

## Status

- `vita49_receive`: passes input PDUs through unchanged.
- `vita49_transmit`: passes input PDUs through unchanged.
- TODO: replace passthrough logic with real VITA-49 parsing/packing once the internal library is available.

## Installation

```bash
pip install -e .
```

GNU Radio (>= 3.10) and NumPy are required.

## Example flowgraphs

Each example lives under `examples/` and matches a typical wiring scenario:

1. `rx_udp_vrt_pdu.grc`: `Socket PDU (UDP server)` → `vita49_receive` → `Message Debug`
2. `tx_udp_vrt_pdu.grc`: `Message Strobe (PDU)` → `vita49_transmit` → `Socket PDU (UDP client)`
3. `roundtrip_local_zmq.grc`: `ZMQ SUB (Message)` → `vita49_receive` → `vita49_transmit` → `ZMQ PUB (Message)`

Open the files in GNU Radio Companion to inspect or run them. They are transport-agnostic and rely solely on GNU Radio's built-in message blocks.

## Python usage

```python
from gnuradio import gr
from gnuradio.vita49 import vita49_receive, vita49_transmit

# Instantiate blocks with default configuration (no parameters yet)
rx = vita49_receive.vita49_receive()
tx = vita49_transmit.vita49_transmit()

# TODO: integrate with the future common VITA-49 processing utilities
```

## Testing

```bash
pytest -q
```

The smoke tests confirm that the blocks can be instantiated and pass PDUs through untouched.

## License

MIT License. See `LICENSE` for details.
