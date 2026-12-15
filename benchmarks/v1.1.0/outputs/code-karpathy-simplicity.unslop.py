import re
import unittest

_PORT_PATTERN = re.compile(r"[0-9]+")


def parse_port(raw: str) -> int:
    """Parse a decimal TCP port number in the range 1 through 65535."""
    if not isinstance(raw, str) or _PORT_PATTERN.fullmatch(raw) is None:
        raise ValueError(f"invalid port: {raw!r}")
    port = int(raw)
    if port < 1 or port > 65535:
        raise ValueError(f"invalid port: {raw!r}")
    return port


class ParsePortTests(unittest.TestCase):
    def test_accepts_valid_ports(self):
        cases = {
            "1": 1,
            "80": 80,
            "443": 443,
            "0080": 80,
            "65535": 65535,
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(parse_port(raw), expected)

    def test_rejects_out_of_range_ports(self):
        for raw in ("0", "0000", "65536", "99999"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_port(raw)

    def test_rejects_non_decimal_strings(self):
        cases = (
            "",
            " ",
            " 80",
            "80 ",
            "80\n",
            "abc",
            "-1",
            "+80",
            "8_0",
            "80.0",
            "0x50",
            "８０",
            "٨٠",
            "²",
        )
        for raw in cases:
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_port(raw)

    def test_rejects_non_string_inputs(self):
        for raw in (None, 80, 80.0, b"80", True):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_port(raw)


if __name__ == "__main__":
    unittest.main()
