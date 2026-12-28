from assets import inventory
from pathlib import Path
import tempfile,hashlib
with tempfile.TemporaryDirectory() as d:
    Path(d,"test.bin").write_bytes(b"abc")
    assert inventory(d)==[dict(path="test.bin",bytes=3,sha256=hashlib.sha256(b"abc").hexdigest())]
