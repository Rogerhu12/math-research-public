# R150 single true N self zero on D(qX), read the actual JSON once, then exec the only algebra engine.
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
require(spec["schema"] == "R150-single-N-qX-nine-module-v1", "input schema")
require(spec["chart"] == "D(qX) in I+(Dcal,Xi,n_C)", "physical chart")
require(spec["variables"] == ["z=Z","o=omega","y=U","t=o-eta*z","v=g3*U"], "fixed physical and module coordinates")
require(spec["rows"] == ["Xi_cubic","P2_quintic","P_B","P_C","N_B","N_C","E_B","E_C","five_weighted"], "all nine actual parents")
require(spec["support"] == ["4z","omega","q","P","4zX","Y","J","L","A","4zK","YA-2P","JA+2L^3"], "all twelve charged physical heads")
require(spec["target"] == "S^(generic_rank_plus_finite_torsion_bound)", "fixed support target")
require(spec["basis"] == "all_9_times_3d_products_position_first_QQ[t]_euclidean_Hermite", "complete ring-ideal module")
require(spec["budget"] == {"seconds":900,"address_space_bytes":6442450944,"outer_seconds":960}, "one fixed budget")
require(spec["platform"] == {"ubuntu":"24.04","architecture":"amd64","package":"singular","version":"1:4.3.2-p10+ds-1.1build1"}, "fixed engine package")
require(spec["engine_blob"] == "17148c07b9f13bc7ea76ebf50654611c91c52306", "engine registration")
require(spec["engine_sha256"] == "d775783dad296dd3dcc894cdfd675607ecfb021a10f7a262c4dee81a3355eb53", "registered algebra source")
require(spec["parents"] == {
    "even_profile": "50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f",
    "full_gram": "09459053b7a9176420d1ded73afd159bcf72b6c9",
    "two_half_units": "3befb7e4ebbba156ca22147c1138b3a63b82a515",
    "single_self_curve": "f9644d501aeb063e23c0240eb009d4a2a0bee653",
    "single_self_module": "2dd82412d34fcdd3894f4b5fab38dc6e56733b72"
}, "published physical and module parent identities")
certificate = spec["certificate"]
require(certificate == "/tmp/R150-single-N-qX-nine-full-ordinary-module-DAG.txt", "single transient certificate")
require(not os.path.lexists(certificate), "pre-existing certificate")
require(len(sys.argv) == 2, "expected the registered .sing source path")
source = Path(sys.argv[1]).read_bytes()
entry = Path(__file__).read_bytes()
require(len(source) == 21773 and git_blob(source) == spec["engine_blob"] and
        hashlib.sha256(source).hexdigest() == spec["engine_sha256"], "actual engine bytes")
require(git_blob(entry) == spec["entry_blob"] and
        hashlib.sha256(entry).hexdigest() == spec["entry_sha256"], "actual entry bytes")
row_order = spec["ordered_row_indices"]
support_order = spec["ordered_support_indices"]
require(row_order == list(range(1,10)) and all(type(x) is int for x in row_order), "fixed nine row indices")
require(support_order == list(range(1,13)) and all(type(x) is int for x in support_order), "fixed eight support indices")
payload_hash = hashlib.sha256(payload).hexdigest()
def singular_vec(items):
    return ",".join(str(x) for x in items)
prefix = (
    "intvec jOrder=" + singular_vec(row_order) + ";\n" +
    "intvec jSupport=" + singular_vec(support_order) + ";\n" +
    'string jCertificate="' + certificate + '";\n' +
    'string jIdentity="' + payload_hash + '";\n'
).encode("ascii")
with tempfile.NamedTemporaryFile(prefix="R150-single-N-qX-nine-",suffix=".sing",delete=False) as session:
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
                      "--flint-threads=1","--random=314905",session_path])
