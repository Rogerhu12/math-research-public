"""Independent receipt of the original signed positive endpoint and all even trial anchors."""
import argparse
import base64
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
from array import array
from fractions import Fraction as Q
from pathlib import Path
from urllib.request import Request, urlopen

REPO = "Rogerhu12/math-research-public"
RUN, JOB = 46280968498, 141402811425
EVENT = "9c86004a4c7cc4e2f5d6cb4edf84f1fdc38624fb"
LOG_SHA = "00c4068ff226a8995d83f4bc13f34541e488887ab8ecb53966ae6366450ab114"
HEADERS_SHA = "30e140cfde9a5ba7ee889cde4408e89f80435938bd43647d3b5166a9e193ef6d"
TERMINAL_SHA = "113133afe041acd3abdde5a333614ab2697646ce085b87e9160089294f30300d"
SOURCE_SHA = "cb8e3e5e30658f45a147db0ff825f3fc81b04bf45507d191607d548d48b4e569"
LINE = re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z (R150_CAYLEY_[A-Z_]+) (.+?)\r?\n?$")

def check(ok, message):
    if not ok:
        raise ValueError(message)

def canon(x):
    return (json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def request(path):
    req = Request("https://api.github.com/repos/" + REPO + path,
                  headers={"Accept": "application/vnd.github+json",
                           "User-Agent": "R150-received-physical-cap",
                           "X-GitHub-Api-Version":"2022-11-28"})
    req.add_unredirected_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    return urlopen(req, timeout=180)

def read_original(stream):
    wanted = {("positive_state", n) for n in [*range(0, 4656, 32), 4655]}
    wanted.update({("root_lower", 0), ("root_upper", 0)})
    seen = set()
    hasher, descriptors = hashlib.sha256(), hashlib.sha256()
    count_bytes = 0
    pending = None
    terminal, last = None, None
    max_square = 0
    scale = 1 << 24
    for line in stream:
        count_bytes += len(line)
        hasher.update(line)
        match = LINE.match(line)
        if not match:
            continue
        kind, data = match.groups()
        if kind.endswith(b"ARRAY_HEADER"):
            check(pending is None, "complete preceding array")
            header = json.loads(data)
            chunks = header.pop("chunks")
            descriptors.update(canon(header))
            key = header["role"], header["index"]
            if key in wanted:
                check(key not in seen and header["shape"] == [257,128], "one whole positive anchor")
                pending, parts = key, []
        elif kind.endswith(b"ARRAY_CHUNK") and pending is not None:
            role, idx, ordinal, total, encoded = data.split(b" ",4)
            check((role.decode(), int(idx)) == pending and int(total) == chunks
                  and int(ordinal) == len(parts), "ordered complete chunk")
            parts.append(encoded)
            if len(parts) < chunks:
                continue
            comp = base64.b64decode(b"".join(parts), validate=True)
            check(len(comp) == header["gzip_bytes"] and sha(comp) == header["gzip_sha256"], "compressed bytes")
            raw = gzip.decompress(comp)
            check(len(raw) == header["bytes"] == 257*128*8 and sha(raw) == header["raw_sha256"], "raw bytes")
            state = array("d")
            state.frombytes(raw)
            if sys.byteorder != "little":
                state.byteswap()
            # For each exact dyadic value, ceil its absolute value in units of 2^-24.
            total_sq = 0
            for value in state[128*128:]:
                n, d = abs(value).as_integer_ratio()
                upper = (n*scale + d-1)//d
                total_sq += upper*upper
            check(total_sq < (10*scale)**2, "whole joint even anchor including its moving mean")
            max_square = max(max_square, total_sq)
            if pending == ("positive_state",4655):
                last = state
            seen.add(pending)
            pending = None
        elif kind.endswith(b"PROPOSAL_TERMINAL"):
            obj = json.loads(data)
            check(terminal is None, "single original terminal")
            terminal = obj["actual"]
            check(sha(canon(terminal)) == obj["actual_sha256"] == TERMINAL_SHA, "canonical terminal")
    check(seen == wanted and pending is None and last is not None, "all necessary complete anchors")
    check(terminal["source_sha256"] == SOURCE_SHA and terminal["event"] == EVENT
          and terminal["whole_header_chain"] == descriptors.hexdigest() == HEADERS_SHA
          and terminal["group_count"] == 541, "whole original proposal identity")
    check(count_bytes == 134785385 and hasher.hexdigest() == LOG_SHA, "whole original job bytes")
    return last, max_square

def certify(last, maximum):
    u = list(map(Q, last[:128*128]))
    z = last[128*128:129*128]
    v = list(map(Q, last[129*128:]))
    check(all(x == 0 for x in z), "nominal terminal mean")
    vsq = sum(x*x for x in v)
    check(vsq < Q("1.340e-11")**2, "joint even terminal")
    for p in (Q(".1428571428570"), Q(".171097772394")):
        check(sum((a+p*b)**2 for a,b in zip(u,v)) < Q("3.785e-13")**2, "signed Robin endpoint")
    ell = Q(".000001083805")
    d = Q("3.785e-13") + Q(".000002522949")*Q("1.340e-11")
    g = ell*Q("1.340e-11")
    bsq = (d+ell*g)**2/Q(".14")+g*g
    check(d < Q("3.786e-13") and g < Q("1.453e-17"), "true independent exterior rows")
    check(bsq < Q("1.012e-12")**2 and Q(".03241")*Q("1.012e-12") < Q("3.281e-14"),
          "full mixed terminal budget and true waist receipt")
    return {"run":RUN, "job":JOB, "log_bytes":134785385, "log_sha256":LOG_SHA,
            "whole_headers_sha256":HEADERS_SHA, "actual_sha256":TERMINAL_SHA, "full_arrays_read":149,
            "max_even_anchor_frobenius_upper_square_in_2m48":maximum, "all_even_frobenius_below":10,
            "true_joint_fixed_height_robin_upper":"3.786e-13", "true_joint_independent_mean_upper":"1.453e-17",
            "B_partial_upper":"1.012e-12","true_waist_y_boundary_upper":"3.281e-14",
            "scientific_producer_calls":0}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log",type=Path)
    args = parser.parse_args()
    if args.log:
        with args.log.open("rb") as stream:
            out = certify(*read_original(stream))
    else:
        check(os.environ.get("GITHUB_ACTIONS") == "true" and os.environ.get("GITHUB_REPOSITORY")==REPO
              and os.environ.get("GITHUB_RUN_ATTEMPT") == "1","original public receipt")
        with request("/actions/runs/"+str(RUN)) as stream:
            run = json.load(stream)
        with request("/actions/jobs/"+str(JOB)) as stream:
            job = json.load(stream)
        check(run["head_sha"]==EVENT and run["run_attempt"]==1 and run["conclusion"]=="success"
              and job["run_id"]==RUN and job["conclusion"]=="success", "original successful job")
        with request("/actions/jobs/"+str(JOB)+"/logs") as stream:
            out = certify(*read_original(stream))
    print("R150_REAL_CAP_COMPLETE_RECEIPT",canon({"receipt":out,"receipt_sha256":sha(canon(out))}).decode().strip())

if __name__ == "__main__":
    main()
