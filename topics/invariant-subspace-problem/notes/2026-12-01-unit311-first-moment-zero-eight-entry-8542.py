# R150 whole zero first simple moment, read the actual JSON once, then exec the only algebra engine.
# The absolute timer and address-space limit survive exec in the same process.
import time
START = time.monotonic()

import signal
import resource
signal.signal(signal.SIGALRM, signal.SIG_DFL)
signal.setitimer(signal.ITIMER_REAL, max(0.001, 900.0 - (time.monotonic() - START)))
resource.setrlimit(resource.RLIMIT_AS, (6442450944, 6442450944))

import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

def require(ok, label):
    if not ok:
        raise ValueError(label)

def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()

def nonduplicated(items):
    obj = {}
    for key, value in items:
        require(key not in obj, "duplicate input key")
        obj[key] = value
    return obj

payload = sys.stdin.buffer.read()
spec = json.loads(payload, object_pairs_hook=nonduplicated)
require(spec["schema"] == "R150-qzero-finite-eight-v1", "input schema")
require(spec["chart"] == "I+(Dcal,Xi,1-Z)", "physical chart")
require(spec["variables"] == ["o=omega","P=pi","U^2-sigma*U+pi=0"], "actual parameter order")
require(spec["rows"] == ["pi_P2","P_constant","P_linear","N_constant","N_linear","E_constant","E_linear","pi_weighted"], "actual parent rows")
require(spec["support"] == ["omega","2(1-omega)","2+3omega","pi","disc","detm","T","mass_pair"], "support order")
require(spec["target"] == "S_to_twice_stripped_pure_resultant_degree", "fixed target")
require(spec["budget"] == {"seconds":900,"address_space_bytes":6442450944,"outer_seconds":960}, "one fixed budget")
require(spec["platform"] == {"ubuntu":"24.04","architecture":"amd64","package":"singular","version":"1:4.3.2-p10+ds-1.1build1"}, "fixed engine package")
require(spec["engine_blob"] == "df4fb0bbe475660b3e2f74b1ffc09383cc683182", "engine registration")
require(spec["engine_sha256"] == "48df2fb4ffb2ae7e51e7614ef35cb7c92c3ce8b02ede03b79c76b0bbfba6a2b5", "registered algebra source")
require(spec["parents"] == {
    "even_profile":"50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f",
    "full_gram":"09459053b7a9176420d1ded73afd159bcf72b6c9",
    "two_half_units":"3befb7e4ebbba156ca22147c1138b3a63b82a515",
    "whole_qzero_finite_core":"b6428ab4553c873e74a81ea2c606b35f8b3fcc7a",
}, "published physical parent identities")
certificate = spec["certificate"]
require(certificate == "/tmp/R150-first-moment-zero-eight-full-finite-certificate.txt", "single transient certificate")
require(not os.path.lexists(certificate), "pre-existing certificate")
require(len(sys.argv) == 2, "expected the registered .sing source path")
source = Path(sys.argv[1]).read_bytes()
entry = Path(__file__).read_bytes()
require(len(source) == 16856 and git_blob(source) == spec["engine_blob"] and
        hashlib.sha256(source).hexdigest() == spec["engine_sha256"], "actual engine bytes")
require(git_blob(entry) == spec["entry_blob"] and
        hashlib.sha256(entry).hexdigest() == spec["entry_sha256"], "actual entry bytes")
row_order = spec["ordered_row_indices"]
support_order = spec["ordered_support_indices"]
require(row_order == list(range(1,9)) and all(type(x) is int for x in row_order), "fixed eight row indices")
require(support_order == list(range(1,9)) and all(type(x) is int for x in support_order), "fixed eight support indices")
payload_hash = hashlib.sha256(payload).hexdigest()
def singular_vec(items):
    return ",".join(str(x) for x in items)
prefix = (
    "intvec jOrder=" + singular_vec(row_order) + ";\n" +
    "intvec jSupport=" + singular_vec(support_order) + ";\n" +
    'string jCertificate="' + certificate + '";\n' +
    'string jIdentity="' + payload_hash + '";\n'
).encode("ascii")
with tempfile.NamedTemporaryFile(prefix="R150-qzero-finite-",suffix=".sing",delete=False) as session:
    session.write(prefix)
    session.write(source)
    session_path = session.name
engine_path = "/usr/bin/Singular"
require(os.path.isfile(engine_path) and os.access(engine_path,os.X_OK), "installed engine")
print(json.dumps({"phase":"EXACT_JSON_CONSUMED_SINGLE_PID_EXEC","pid":os.getpid(),
                  "input_bytes":len(payload),"input_sha256":payload_hash,
                  "engine_sha256":spec["engine_sha256"],"entry_sha256":spec["entry_sha256"],
                  "elapsed_seconds":time.monotonic()-START},sort_keys=True),flush=True)
os.execv(engine_path,[engine_path,"-q","-t","--no-rc","--cpus=1","--threads=1",
                      "--flint-threads=1","--random=140313",session_path])
