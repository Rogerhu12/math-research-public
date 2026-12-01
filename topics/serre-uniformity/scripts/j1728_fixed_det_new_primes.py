#!/usr/bin/env python3
"""New primes only: fixed Gaussian determinant, stopping at first verified zero.
Run mathematical code ONLY in a public GitHub Actions job.
Dependency: python-flint==0.8.0 (official PyPI Linux wheel, FLINT 3.3.1).
Exact API checked against tag 0.8.0, src/flint/types/nmod_poly.pyx,
blob b54228353e54f78337717b7cdabb3976eb59ca3e.
"""
import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

WP_CPP = r"""
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using u64=std::uint64_t;
int main(int argc,char**argv) {
  if(argc!=2) return 2;
  u64 p=std::strtoull(argv[1],nullptr,10);
  if(p<=2003 || p>100003 || p%4!=3) return 3;
  for(u64 d=2;d*d<=p;++d) if(p%d==0) return 4;
  u64 k=(p-3)/4;
  std::vector<u64> iv(p), A(k+1), B(k-1);
  iv[1]=1;
  for(u64 j=2;j<p;++j) iv[j]=p-(p/j)*iv[p%j]%p;
  A[1]=p-iv[5]; B[0]=p-iv[7];
  for(u64 j=2;j<=k;++j) {
    u64 sum=0;
    for(u64 r=1;r<j;++r) sum+=A[r]*A[j-r];
    u64 den=(2*j-3)*(4*j+1)%p;
    if(!den) return 5;
    A[j]=3*(sum%p)*iv[den]%p;
  }
  for(u64 j=1;j<k-1;++j) {
    u64 sum=0;
    for(u64 r=1;r<=j;++r) sum+=A[r]*B[j-r];
    u64 den=j*(4*j+7)%p;
    if(!den) return 6;
    B[j]=3*(sum%p)*iv[den]%p;
  }
  u64 G3=A[k]*iv[p-4]%p, G7=A[k-1]*iv[p-8]%p;
  u64 D1=(p-4)*iv[3]%p*B[k-2]%p*iv[p-6]%p;
  u64 D2=(p-4)*iv[3]%p*B[k-3]%p*iv[p-10]%p;
  u64 det=(40*G3%p*D2+21*G7%p*D1)%p;
  u64 shortdet=(p-(16*A[k]%p*B[k-3]+7*A[k-1]%p*B[k-2])%p)*iv[12]%p;
  if(det!=shortdet || !G3 || !G7) return 7;
  std::cout<<p<<" "<<G3<<" "<<G7<<" "<<D1<<" "<<D2<<" "<<det<<"\n";
}
"""

COLUMNS = ["p", "beta", "g_k_plus_2", "g_k_plus_3",
           "D1", "D2", "determinant", "D1_and_D2_both_zero"]

def compact(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True,
                      separators=(",", ":"))

def emit(tag, value):
    print(tag + " " + compact(value), flush=True)

def primes_in_interval(lo, hi):
    sieve = bytearray(b"\x01")*(hi+1)
    sieve[0:2] = b"\x00\x00"
    for q in range(2, int(hi**0.5)+1):
        if sieve[q]:
            start = q*q
            sieve[start:hi+1:q] = b"\x00"*((hi-start)//q+1)
    return [p for p in range(lo, hi+1) if p % 4 == 3 and sieve[p]]

def batch_inverse(values, p):
    pref = [1]
    for a in values:
        if not a % p:
            raise ArithmeticError(("zero_denominator", p, a))
        pref.append(pref[-1]*a % p)
    inverse = pow(pref[-1], -1, p)
    result = [0]*len(values)
    for j in range(len(values)-1, -1, -1):
        result[j] = inverse*pref[j] % p
        inverse = inverse*values[j] % p
    return result

def short_row(p, nmod_poly):
    k, m = (p-3)//4, (p-1)//2
    length = k+4
    denominators = [j*(4*j+1) % p for j in range(1, length)]
    inverses = batch_inverse(denominators, p)
    f = [1]
    for j in range(1, length):
        f.append(f[-1]*(m-j+1)*(4*j-3)*inverses[j-1] % p)
    beta = -2*f[k] % p
    if not beta:
        raise ArithmeticError(("beta_zero", p))
    F = nmod_poly(f, p)
    G = F.inverse_series_trunc(length)
    if not (F*G).truncate(length).is_one():
        raise ArithmeticError(("inverse_certificate_failed", p))
    gs, gs1 = int(G[k+2]), int(G[k+3])
    ibeta = pow(beta, -1, p)
    D1 = -120*pow(ibeta, 4, p)*gs % p
    D2 = -362880*pow(ibeta, 8, p)*(gs1+2*pow(5, -1, p)*gs) % p
    det = 16*362880*pow(ibeta, 11, p)*(gs1+19*pow(48, -1, p)*gs) % p
    G3 = -2*pow(5, -1, p)*pow(ibeta, 3, p) % p
    G7 = 48*pow(5, -1, p)*pow(ibeta, 7, p) % p
    if det != (40*G3*D2+21*G7*D1) % p:
        raise ArithmeticError(("det_normalization_failed", p))
    return [p, beta, gs, gs1, D1, D2, det, int(D1 == D2 == 0)], [p,G3,G7,D1,D2,det]

def main():
    if os.environ.get("GITHUB_ACTIONS") != "true":
        raise SystemExit("Mathematical execution is restricted to public GitHub Actions.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--params", required=True)
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--outdir", required=True)
    args = parser.parse_args()
    raw_params = Path(args.params).read_bytes()
    params = json.loads(raw_params)
    if params["min_p"] != 2004 or params["max_p"] != 100003:
        raise SystemExit("This registered probe covers exactly 2003 < p <= 100003.")
    if not params["stop_at_first_verified_zero"]:
        raise SystemExit("Stop-at-first-zero is required.")
    if params["python_flint_version"] != "0.8.0":
        raise SystemExit("Unexpected dependency version.")
    actual_version = importlib.metadata.version("python-flint")
    if actual_version != "0.8.0":
        raise SystemExit("Install exactly python-flint==0.8.0.")
    from flint import nmod_poly

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    source = {
        "request_id": params["request_id"],
        "source_commit": args.source_commit,
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "params_sha256": hashlib.sha256(raw_params).hexdigest(),
        "cpp_sha256": hashlib.sha256(WP_CPP.encode()).hexdigest(),
        "python_flint_version": actual_version,
        "python": sys.version,
        "github_run_id": os.environ.get("GITHUB_RUN_ID"),
        "github_job": os.environ.get("GITHUB_JOB"),
        "scope": params["scope"],
        "columns": COLUMNS,
    }
    emit("SERRE_J1728_EXT_SOURCE", source)
    (outdir/"source.json").write_text(compact(source)+"\n")
    started = time.monotonic()
    scan_deadline = started+params["scan_seconds"]
    total_hash = hashlib.sha256()
    pages, pending = [], []
    page_size = 2
    processed = []
    confirmations = []
    stop_reason = "range_completed"
    candidate = None
    failure = None
    cpp_file, verifier = outdir/"verify_original_wp.cpp", outdir/"verify_original_wp"
    cpp_file.write_text(WP_CPP)
    subprocess.run(["g++", "-O3", "-std=c++17", str(cpp_file), "-o", str(verifier)],
                   check=True, timeout=params["compile_seconds"])
    # The direct sums are < 2.6e14 at p <= 100003; uint64_t cannot overflow.
    def verify(expected):
        result = subprocess.run([str(verifier.resolve()), str(expected[0])],
                                check=True, text=True, capture_output=True,
                                timeout=params["verification_seconds"])
        got = [int(x) for x in result.stdout.split()]
        if got != expected:
            raise ArithmeticError(("original_wp_disagrees", expected, got))
        confirmation = {"p": expected[0], "fields": ["p","G_p_minus_3",
                        "G_p_minus_7","D1","D2","determinant"], "values": got,
                        "method": "Original wp/partial_b wp quadratic recurrences; no reciprocal-series input."}
        confirmations.append(confirmation)
        emit("SERRE_J1728_EXT_VERIFIED", confirmation)

    def flush_page():
        nonlocal pending, page_size
        if not pending:
            return
        number = len(pages)+1
        payload = {"request_id": params["request_id"], "page": number,
                   "columns": COLUMNS, "rows": pending}
        encoded = (compact(payload)+"\n").encode()
        if len(encoded) > 80000:
            raise RuntimeError("Page exceeds 80 KB.")
        filename = f"page-{number:03d}.json"
        (outdir/filename).write_bytes(encoded)
        record = {"file": filename, "page": number, "bytes": len(encoded),
                  "row_count": len(pending), "first_p": pending[0][0],
                  "last_p": pending[-1][0],
                  "sha256": hashlib.sha256(encoded).hexdigest()}
        pages.append(record)
        emit("SERRE_J1728_EXT_PAGE_BEGIN", record)
        # Every raw row remains recoverable from the public log, as well as page files.
        print(encoded.decode(), end="", flush=True)
        emit("SERRE_J1728_EXT_PAGE_END", {"page": number, "sha256": record["sha256"]})
        pending = []
        page_size = 2

    def alarm(signum, frame):
        raise TimeoutError("Registered total runtime limit reached.")
    signal.signal(signal.SIGALRM, alarm)
    signal.alarm(max(1, int(params["total_seconds"]-(time.monotonic()-started))))
    try:
        primes = primes_in_interval(params["min_p"], params["max_p"])
        for p in primes:
            if time.monotonic() >= scan_deadline:
                stop_reason = "scan_time_limit"
                break
            row, expected = short_row(p, nmod_poly)
            raw_row = (compact(row)+"\n").encode()
            total_hash.update(raw_row)
            if page_size+len(raw_row)+1000 > params["page_payload_bytes"]:
                flush_page()
            pending.append(row)
            page_size += len(raw_row)
            processed.append(p)
            # One new prime checks implementation normalization; no old p is recomputed.
            if len(processed) == 1 or row[6] == 0:
                flush_page()
                verify(expected)
            if row[6] == 0:
                candidate = p
                stop_reason = "first_zero_verified"
                break
    except Exception as exc:
        stop_reason = "error"
        failure = {"type": type(exc).__name__, "message": str(exc)}
    finally:
        signal.alarm(0)
        flush_page()
        summary = {"request_id": params["request_id"],
                   "stop_reason": stop_reason,
                   "processed_count": len(processed),
                   "first_p": processed[0] if processed else None,
                   "last_p": processed[-1] if processed else None,
                   "first_verified_zero": candidate,
                   "elapsed_seconds": round(time.monotonic()-started, 3),
                   "raw_rows_sha256": total_hash.hexdigest(),
                   "raw_rows_encoding": "concatenated compact JSON row arrays, each followed by LF",
                   "pages": pages, "confirmations": confirmations,
                   "failure": failure,
                   "scope": "Only the fixed determinant on new primes. Nonzero finite output does not prove all-p nonvanishing; no Bernoulli or whole-root test."}
        (outdir/"summary.json").write_text(compact(summary)+"\n")
        emit("SERRE_J1728_EXT_SUMMARY", summary)
    if failure:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
