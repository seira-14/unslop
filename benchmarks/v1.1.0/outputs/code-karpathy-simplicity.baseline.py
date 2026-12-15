import unittest


def parse_port(raw: str) -> int:
    """Parse a TCP port number from a string.

    Accepts a base-10 integer in the range 1-65535, with optional surrounding
    whitespace. Raises ValueError for anything else.
    """
    if not isinstance(raw, str):
        raise ValueError(f"port must be a string, got {type(raw).__name__}")

    value = raw.strip()
    if not value or not value.isascii() or not value.isdigit():
        raise ValueError(f"invalid port: {raw!r}")

    port = int(value)
    if not 1 <= port <= 65535:
        raise ValueError(f"port out of range (1-65535): {raw!r}")

    return port


class TestParsePort(unittest.TestCase):
    def test_valid_ports(self):
        cases = {
            "1": 1,
            "80": 80,
            "443": 443,
            "8080": 8080,
            "65535": 65535,
            " 80 ": 80,
            "\t443\n": 443,
            "00080": 80,
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(parse_port(raw), expected)
                self.assertIs(type(parse_port(raw)), int)

    def test_out_of_range(self):
        for raw in ("0", "00000", "65536", "999999999999999999999", "-1"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_port(raw)

    def test_malformed_strings(self):
        invalid = [
            "",
            "   ",
            "abc",
            "80a",
            "8 0",
            "80.0",
            "1e3",
            "+80",
            "-80",
            "8_0",
            "0x50",
            "٨٠",       # Arabic-Indic digits
            "８０",     # Full-width digits
            "²",
        ]
        for raw in invalid:
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_port(raw)

    def test_non_string_inputs(self):
        for raw in (None, 80, 80.0, b"80", ["80"]):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_port(raw)


if __name__ == "__main__":
    unittest.main()
