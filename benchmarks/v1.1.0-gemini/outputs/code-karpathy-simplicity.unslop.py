import unittest

def parse_port(raw: str) -> int:
    """Parse a TCP port (1-65535) and raise ValueError on invalid input."""
    try:
        port = int(raw)
    except (TypeError, ValueError) as e:
        raise ValueError(f"Invalid port: {raw!r}") from e

    if not (1 <= port <= 65535):
        raise ValueError(f"Port out of range (1-65535): {port}")
    return port

class TestParsePort(unittest.TestCase):
    def test_valid_port(self):
        self.assertEqual(parse_port("8080"), 8080)
        self.assertEqual(parse_port("1"), 1)
        self.assertEqual(parse_port("65535"), 65535)

    def test_non_numeric(self):
        with self.assertRaises(ValueError):
            parse_port("abc")
        with self.assertRaises(ValueError):
            parse_port("")
        with self.assertRaises(ValueError):
            parse_port("80.5")

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            parse_port("0")
        with self.assertRaises(ValueError):
            parse_port("65536")
        with self.assertRaises(ValueError):
            parse_port("-1")

if __name__ == "__main__":
    unittest.main()
