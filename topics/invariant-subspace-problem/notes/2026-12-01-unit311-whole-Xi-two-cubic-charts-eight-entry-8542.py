# R150 whole Xi leading and reciprocal cubic charts, read the actual JSON once, then exec the only algebra engine.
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
require(spec["schema"] == "R150-whole-Xi-two-cubics-eight-module-v1", "input schema")
require(spec["chart"] == "D(1-Z) in I+(Dcal,Xi)", "full physical chart")
require(spec["variables"] == ["z=Z","o=omega","Q=sigma-2","U^2-sigma*U+pi=0","t=o-eta_j*z","v=c3*Q or v=-(c1+c2*Q+c3*Q^2)"], "prescribed physical and two module coordinates")
require(spec["rows"] == ["whole_Xi_P2_cubic","P_constant","P_linear","N_constant","N_linear","E_constant","E_linear","whole_five_weighted"], "all eight genuine physical parents")
require(spec["support"] == ["4z","1-z","omega","P","sQ+2omega","q*sigma^2-4u","K*T","u*dN*(2b-1)*(2c-1)"], "eight charged physical heads")
require(spec["chart_order"] == [0,1] and all(type(x) is int for x in spec["chart_order"]), "leading then reciprocal chart")
require(spec["target"] == "both_S_j^(rho_j+b_j)_with_explicit_global_endpoint_powers", "complete two chart targets")
require(spec["basis"] == "per_chart_all_8_times_3d_position_first_QQ[t]_Hermite", "two complete ring-ideal modules")
require(spec["budget"] == {"seconds":900,"address_space_bytes":6442450944,"outer_seconds":960}, "one joint budget")
require(spec["platform"] == {"ubuntu":"24.04","architecture":"amd64","package":"singular","version":"1:4.3.2-p10+ds-1.1build1"}, "fixed engine package")
require(spec["engine_blob"] == "b06dd4264fe30a251a5e9262fafd5603e1bf73ae", "engine registration")
require(spec["engine_sha256"] == "97a5dd60d9ecbcadabf1c3cb2af6b52db9fc3eef87cdcca25865e2f18c214173", "registered algebra source")
require(spec["parents"] == {
    "even_profile": "50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f",
    "full_gram": "09459053b7a9176420d1ded73afd159bcf72b6c9",
    "two_half_units": "3befb7e4ebbba156ca22147c1138b3a63b82a515",
    "whole_Xi_resultant": "bfc7e99d496d41b0ce18d6114d6e1502b7150758",
    "whole_Xi_endpoint_cover": "d47dfb17f24e70c1b719ea3eb5f794d080649f75",
    "whole_Xi_eight_parent_module": "f939fd8a9d19d53a7737e94a4355de8ccd4ac195"
}, "physical and mathematical parent identities")
certificate = spec["certificate"]
require(certificate == "/tmp/R150-whole-Xi-two-cubics-all-eight-original-module-DAG.txt", "single transient certificate")
require(not os.path.lexists(certificate), "pre-existing certificate")
require(len(sys.argv) == 2, "expected the registered .sing source path")
source = Path(sys.argv[1]).read_bytes()
entry = Path(__file__).read_bytes()
require(len(source) == 29153 and git_blob(source) == spec["engine_blob"] and
        hashlib.sha256(source).hexdigest() == spec["engine_sha256"], "actual engine bytes")
require(git_blob(entry) == spec["entry_blob"] and
        hashlib.sha256(entry).hexdigest() == spec["entry_sha256"], "actual entry bytes")
row_order = spec["ordered_row_indices"]
support_order = spec["ordered_support_indices"]
require(row_order == list(range(1,9)) and all(type(x) is int for x in row_order), "fixed eight actual row indices")
require(support_order == list(range(1,9)) and all(type(x) is int for x in support_order), "fixed eight support indices")
payload_hash = hashlib.sha256(payload).hexdigest()
def singular_vec(items):
    return ",".join(str(x) for x in items)
prefix = (
    "intvec jOrder=" + singular_vec(row_order) + ";\n" +
    "intvec jSupport=" + singular_vec(support_order) + ";\n" +
    "intvec jChartOrder=" + singular_vec(spec["chart_order"]) + ";\n" +
    'string jCertificate="' + certificate + '";\n' +
    'string jIdentity="' + payload_hash + '";\n'
).encode("ascii")
with tempfile.NamedTemporaryFile(prefix="R150-whole-Xi-two-cubic-eight-",suffix=".sing",delete=False) as session:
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
                      "--flint-threads=1","--random=413108",session_path])
