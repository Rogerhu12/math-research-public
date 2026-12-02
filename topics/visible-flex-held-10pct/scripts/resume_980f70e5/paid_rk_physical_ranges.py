"""Read only the signed physical matrix and its source receipt from each paid native ZIP."""
import argparse
import ast
import hashlib
import io
import json
import os
import re
import zipfile
from pathlib import Path

import numpy as np
import requests

REPO = "Rogerhu12/math-research-public"
FIELD = "f51939c9c9f83bab8a58f7c5a8d73b9f006daf5ffb86827d19f1b0105cb42975"
METRIC = "7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c"
PAID = {
 256: (15598999782, "16560ba7f4c4c0c1cb04e2ba5aa1b75891512f7bf5897d4c511a1f3b2a4bfe25"),
 512: (15622250119, "2efd15384d77a3e5e5a2db1ac8e993ee42f0db6d250d49a6335c7e8eeeed9fb7"),
 1024: (15632830389, "8a0034ab897f3b0e8347d5c4c66450ff86ada98a64b60467d9252c7fd1eea0bf"),
 2048: (15659862836, "c327f2d36c18072a7bb0293147e894cc5f1836f326e5ac13211b218951d1a34b"),
}


class RemoteZip(io.RawIOBase):
    def __init__(self, artifact):
        self.session = requests.Session()
        auth = {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Accept": "application/vnd.github+json"}
        api = f"https://api.github.com/repos/{REPO}/actions/artifacts/{artifact}"
        meta = self.session.get(api, headers=auth, timeout=30)
        meta.raise_for_status()
        self.meta = meta.json()
        if self.meta["id"] != artifact or self.meta["expired"]:
            raise ValueError("Original artifact is unavailable")
        redirect = self.session.get(api + "/zip", headers=auth, allow_redirects=False, stream=True, timeout=30)
        if redirect.status_code not in (301, 302, 303, 307, 308):
            raise ValueError("Expected an expiring artifact URL")
        self.url = redirect.headers["Location"]
        redirect.close()
        self.length = self.meta["size_in_bytes"]
        self.offset = 0
        self.received = 0

    def seekable(self):
        return True

    def tell(self):
        return self.offset

    def seek(self, offset, whence=0):
        self.offset = {0: 0, 1: self.offset, 2: self.length}[whence] + offset
        if self.offset < 0:
            raise OSError("Seek before archive")
        return self.offset

    def read(self, count=-1):
        n = min(count if count >= 0 else self.length - self.offset, self.length - self.offset)
        if n <= 0:
            return b""
        if n > 2_000_000 or self.received + n > 4_000_000:
            raise OSError("ZIP request exceeded the small-member byte budget")
        start, stop = self.offset, self.offset + n - 1
        with self.session.get(self.url, headers={"Range": f"bytes={start}-{stop}", "Accept-Encoding": "identity"},
                              stream=True, timeout=45) as response:
            cr = response.headers.get("Content-Range", "")
            match = re.fullmatch(r"bytes (\d+)-(\d+)/(\d+)", cr)
            if response.status_code != 206 or not match or tuple(map(int, match.groups())) != (start, stop, self.length):
                raise OSError("Proxy did not honor the exact signed byte range")
            body = response.raw.read(n + 1)
            if len(body) != n:
                raise IOError("Incomplete ZIP byte range")
        self.received += n
        self.offset += n
        return body

    def close(self):
        self.session.close()
        super().close()


def read_matrix(steps):
    artifact, expected = PAID[steps]
    with RemoteZip(artifact) as remote:
        with zipfile.ZipFile(remote) as archive:
            candidates = [p for p in archive.namelist() if p == "physical.npz" or p.endswith(f"/steps-{steps}/physical.npz") or p == f"steps-{steps}/physical.npz"]
            if len(candidates) != 1:
                raise ValueError(("Missing or ambiguous physical matrix", candidates))
            path = candidates[0]
            parent = path[:-len("physical.npz")]
            for leaf in ("complete.json", "physical.npz"):
                if archive.getinfo(parent + leaf).file_size > 1_000_000:
                    raise ValueError("Unexpected physical member size")
            receipt = json.loads(archive.read(parent + "complete.json"))
            body = archive.read(path)
        if (receipt["steps"], receipt["field"], receipt["metric"], receipt["physical"]) != (steps, FIELD, METRIC, expected):
            raise ValueError("Physical receipt identity")
        if hashlib.sha256(body).hexdigest() != expected:
            raise ValueError("Physical matrix bytes")
        with np.load(io.BytesIO(body), allow_pickle=False) as arrays:
            mat = arrays["assembled"]
        if mat.shape != (98, 32) or not np.isfinite(mat).all() or not np.array_equal(mat[-32:], np.eye(32)):
            raise ValueError("Incomplete physical matrix")
        return mat, dict(artifact=artifact, archive_size=remote.length, archive_digest=remote.meta.get("digest"),
                         received=remote.received, member=path, physical=expected, independent_cut=receipt["independent_cut"],
                         chart=receipt["chart"], original_jets=receipt["original_jets"])


def main(out):
    if np.finfo(np.longdouble).nmant != 63:
        raise ValueError("The native assembled matrices require the x87 extended ABI")
    # Reuse the two original finite input/output projections without importing unrelated native solver dependencies.
    helper = Path(__file__).with_name("native_graph_physical.py")
    nodes = [s for s in ast.parse(helper.read_text()).body if isinstance(s, ast.FunctionDef) and s.name in ("peak", "blocks")]
    if len(nodes) != 2:
        raise ValueError("The physical row projections changed")
    namespace = {"np": np}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(helper), "exec"), namespace)
    arrays, identities = {}, {}
    for steps in PAID:
        arrays[steps], identities[steps] = read_matrix(steps)
    differences = {f"{lo}-{hi}": namespace["blocks"](arrays[lo] - arrays[hi]) for lo, hi in ((256, 512), (512, 1024), (1024, 2048), (256, 2048))}
    result = dict(field=FIELD, metric=METRIC, projection_source=hashlib.sha256(helper.read_bytes()).hexdigest(),
                  sources=identities, physical_differences=differences)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", required=True, type=Path)
    main(ap.parse_args().out)
