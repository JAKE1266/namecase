import json
import os
import subprocess
import sys
from importlib import metadata
from pathlib import Path

import namecase

assert namecase.__version__ == "1.0.1"
assert metadata.version("namecase") == "1.0.1"
package_metadata = metadata.metadata("namecase")
assert package_metadata["Requires-Python"] == ">=3.9"
assert package_metadata.get_all("Requires-Dist") is None
module_path = Path(namecase.__file__).resolve()
assert "site-packages" in module_path.parts, module_path

scripts = Path(sys.executable).parent
console = next((path for path in (scripts / "namecase.exe", scripts / "namecase")
                if path.is_file()), None)
if console is not None:
    result = subprocess.run(
        [str(console), "--version"], stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, text=True, encoding="utf-8",
    )
    assert result.returncode == 0 and "1.0.1" in result.stdout, result.stdout

assert namecase.convert("HTTPServer", "snake") == "http_server"
assert namecase.convert_all("user_profile_id")["camel"] == "userProfileId"

env = os.environ.copy()
env["PYTHONPATH"] = ""
env["PYTHONIOENCODING"] = "cp1252:strict"
env["PYTHONUTF8"] = "0"
help_result = subprocess.run(
    [sys.executable, "-m", "namecase", "--help"], env=env,
    stdout=subprocess.PIPE, stderr=subprocess.PIPE,
)
assert help_result.returncode == 0, help_result.stderr.decode("utf-8", "replace")
assert "零依赖" in help_result.stdout.decode("utf-8")

result = subprocess.run(
    [sys.executable, "-m", "namecase", "HTTPServer", "--style", "snake", "--json"],
    env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    text=True, encoding="utf-8",
)
assert result.returncode == 0, result.stderr
assert json.loads(result.stdout) == {"name": "HTTPServer", "snake": "http_server"}

print("namecase 1.0.1 installed smoke OK")
