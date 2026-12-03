"""Reconstruct the fixed large-amplitude comparison family and its registered meshes.

Requires NumPy and SciPy. The shoulder audit takes the original Cartesian trial
directory from artifact 15697753376. The mesh export takes the mesh directory
from artifact 15712980003. See the accompanying note for exact input hashes.
"""
import argparse
import gzip
import hashlib
import json
import math
import os
import struct
from functools import lru_cache
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.interpolate import BSpline

DEFAULT_PARAMS = Path(__file__).with_name("bbc97128_constructive_static.json")
FIELD_SHA = "6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac"
MESH_SHA = [
    "8b7c5b8bcad9cbb4f6b68dfe55636fae1093d3abc75ac43d259e79880997e41d",
    "e9f16de47094df0d4d7f5e997171a560a128802baf98c0f9f02c9b55ce4f99ca",
    "984489a7b7adf68a063922797d64c7aeb8b7136460163c5999308ea3facfc382",
    "1158a86218945a33aea91e0400c461b1f7fd54e123a124680184e3b4a2b39ddd",
    "4058cf1d1e4f304f7f155db3286e42a643769ef76de53fa20ebb93e53ed4abd5",
]


class ShoulderTrial:
    """Evaluate the old 297-cell polynomial-Fourier field in physical angles."""

    def __init__(self, folder, support):
        self.path = folder / "cartesian.trial"
        with self.path.open("rb") as stream:
            if stream.readline().strip() != b"HELD10-CARTESIAN-TRIAL-v1":
                raise ValueError("Unexpected Cartesian trial format")
            self.header = json.loads(stream.readline())
            self.offsets = []
            while word := stream.read(4):
                size, = struct.unpack("<I", word)
                self.offsets.append((stream.tell(), size))
                stream.seek(size, 1)
        if len(self.offsets) != 297 or self.header["field_sha256"] != FIELD_SHA:
            raise ValueError("Unexpected source trial")
        context = folder / self.header["context_file"]
        with gzip.open(context, "rt") as stream:
            prefix = stream.read(16000)
        self.grid = np.array(json.loads(prefix.partition('"grid":')[2].split("]", 1)[0] + "]"))
        if len(self.grid) != len(self.offsets) + 1:
            raise ValueError("Unexpected trial grid")
        self.even = np.array(self.header["parity"]) == 0
        self.chart_limit = float.fromhex(self.header["chart_end_hex"])
        self.chart_n = np.array(support["core_frequencies"])
        coeff = np.array([float.fromhex(x) for x in support["core_coefficients_hex"]])
        self.chart_coeff = (1-self.chart_n**2) * coeff / self.chart_n

    @lru_cache(8)
    def record(self, i):
        offset, size = self.offsets[i]
        with self.path.open("rb") as stream:
            stream.seek(offset)
            raw = gzip.decompress(stream.read(size))
        if struct.unpack("<II", raw[:8]) != (i, 17):
            raise ValueError("Wrong radial-cell record")
        return np.frombuffer(raw, offset=8, dtype="<f8").reshape(17, 12, 257)

    def radial(self, s):
        i = int(np.clip(self.grid.searchsorted(s)-1, 0, len(self.grid)-2))
        left, right = self.grid[i:i+2]
        tau = 16*(s-left)/(right-left)
        half = int(tau >= 8)
        tau -= 8*half
        diff = self.record(i)[8*half:8*half+9].copy()
        coeff = []
        for k in range(9):
            coeff.append(diff[0]/math.factorial(k))
            diff = np.diff(diff, axis=0)
        value = coeff[-1].copy()
        deriv = np.zeros_like(value)
        for k in range(7, -1, -1):
            deriv = deriv*(tau-k) + value
            value = value*(tau-k) + coeff[k]
        return value, deriv * (16/(right-left))

    def chart(self, s, u):
        if s >= self.chart_limit:
            return u, np.ones_like(u), np.zeros_like(u), np.zeros_like(u)
        v = s/self.chart_limit
        h = 1-v**3*(10-15*v+6*v*v)
        hs = -30*v*v*(1-v)**2/self.chart_limit
        n, c = self.chart_n, self.chart_coeff
        xi = u.copy()
        for _ in range(7):
            theta = n[:, None]*xi
            a = c @ np.sin(theta)
            J = 1+h*(c*n) @ np.cos(theta)
            xi -= (xi+h*a-u)/J
        theta = n[:, None]*xi
        a = c @ np.sin(theta)
        J = 1+h*(c*n) @ np.cos(theta)
        return xi, J, -h*(c*n*n) @ np.sin(theta), -hs*a/J

    def jets(self, s, u):
        value, dvalue = self.radial(s)
        xi, J, Jxi, xis = self.chart(s, u)
        n = np.arange(257)
        theta = n[:, None]*xi

        def fourier(c, d):
            cphase = 2*np.cos(theta+d*np.pi/2)
            sphase = -2*np.sin(theta+d*np.pi/2)
            cphase[0] *= .5
            sphase[0] = 0
            c = c*n[None, :]**d
            result = np.empty((12, len(u)))
            result[self.even] = c[self.even] @ cphase
            result[~self.even] = c[~self.even] @ sphase
            return result

        v = fourier(value, 0)
        vx = fourier(value, 1)
        vs = fourier(dvalue, 0)+vx*xis
        vu = vx/J
        vuu = fourier(value, 2)/J**2-vx*Jxi/J**3
        # The source stores its analytic meridian frame as fields 3:6.
        # Their first derivatives estimate second geometric derivatives.
        return v[:3], vs[:3], vu[:3], vs[3:6], vu[3:6], vuu[:3]


class Comparison:
    def __init__(self, path):
        self.data = json.loads(path.read_text())
        d = self.data
        self.end = d["end"]
        self.scale = d["cap_scale_increment"]
        self.b = d["cap_z"]
        m = d["angular_order"]
        self.fxy = np.arange(1-2*m, 2*m+2, 2)
        self.fz = np.arange(0, 2*m+1, 2)
        self.seed = np.asarray(d["waist_real_odd"])
        self.fseed = d["waist_real_odd_first_frequency"]+2*np.arange(len(self.seed))

        def make_spline(control):
            co = np.asarray(control)
            z = np.zeros((3, co.shape[1]))
            return BSpline(d["knots"], np.vstack([z, co, z]), 5)
        self.xy = make_spline(d["horizontal_control"])
        self.z = make_spline(d["vertical_control"])

    def taper(self, s):
        t = s/self.end
        return (1-t**3*(10-15*t+6*t*t), -30*t*t*(1-t)**2/self.end,
                -60*t*(1-t)*(1-2*t)/self.end**2)

    def bases(self, u):
        u = np.asarray(u)
        return tuple(np.exp(1j*n[:, None]*u) for n in (self.fseed, self.fxy, self.fz))

    def addition(self, s, angular, ds=0, du=0):
        bseed, bxy, bz = angular
        h = self.taper(s)[ds]
        p = (h*self.seed*(1j*self.fseed)**du) @ bseed
        p += (self.xy(s, ds)*(1j*self.fxy)**du) @ bxy
        z = ((self.z(s, ds)*(1j*self.fz)**du) @ bz).real
        return np.array([p.real, p.imag, z])

    def jets(self, old, s, angular, u):
        X, S, U, SS, SU, UU = old.jets(s, u)
        h, hp, hpp = self.taper(s)
        mult = 1+self.scale*(1-h)
        dz = self.scale*X.copy()
        dz[2] += self.b
        base = (X+(1-h)*dz, mult*S-hp*dz, mult*U,
                mult*SS-2*self.scale*hp*S-hpp*dz,
                mult*SU-self.scale*hp*U, mult*UU)
        orders = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
        return [v+self.addition(s, angular, i, j) for v, (i, j) in zip(base, orders)]


def audit(shape, old, nx, nu):
    # Even reflection makes the trapezoidal quarter mean a full-circle mean.
    u = np.linspace(0, np.pi/2, nu)
    angular = shape.bases(u)
    stations = np.unique(np.r_[np.linspace(0, shape.end, nx), shape.xy.t,
                               old.grid[old.grid < shape.end]])
    extrema = {}
    for s in stations:
        X, S, U, SS, SU, UU = shape.jets(old, s, angular, u)
        dot = lambda a, b: np.sum(a*b, axis=0)
        normal = np.cross(U.T, S.T).T
        normal /= np.linalg.norm(normal, axis=0)
        e, c, g = dot(S, S), dot(S, U), dot(U, U)
        det = e*g-c*c
        mean = lambda a: (a.sum()-(a[0]+a[-1])/2)/(nu-1)
        eg, gg = mean(e), mean(g)
        re, rg = e/eg-1, g/gg-1
        defect = abs((re+rg)/2)+np.hypot((re-rg)/2, c/np.sqrt(eg*gg))
        L, M, N = dot(normal, SS), dot(normal, SU), dot(normal, UU)
        gaussian = (L*N-M*M)/det
        H = (e*N+g*L-2*c*M)/(2*det)
        k = abs(H)+np.sqrt(np.maximum(0, H*H-gaussian))
        for label, arr, minimum in [
                ("relative_gram", defect, False), ("radius", np.linalg.norm(X, axis=0), False),
                ("support", dot(X, normal), True), ("abs_principal", k, False),
                ("gaussian", gaussian, False), ("gram_determinant", det, True)]:
            i = int(np.argmin(arr) if minimum else np.argmax(arr))
            v = float(arr[i])
            if label not in extrema or (v<extrema[label][0] if minimum else v>extrema[label][0]):
                extrema[label] = [v, float(s), float(u[i])]
        if s == 0:
            gap = float(X[0, 0]-X[1, -1])
    return {"waist_gap": gap, "radial_count": len(stations), "quarter_angle_count": nu,
            "extrema_value_s_u": extrema, "scope": "sampled unmarked shoulder on 0 <= s <= S"}


def source_file_sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write_meshes(shape, mesh_dir, output):
    output.mkdir(parents=True, exist_ok=True)
    report = []
    for step, expected in enumerate(MESH_SHA):
        name = f"t-{step}-of-4.ply"
        source, target = mesh_dir/name, output/name
        if source.resolve() == target.resolve():
            raise ValueError("Mesh output must be separate from the input directory")
        if source_file_sha(source) != expected:
            raise ValueError(f"Source digest mismatch for {name}")
        alpha = np.pi*step/8
        angles = 2*np.pi*np.arange(64)/64-alpha
        angular = shape.bases(angles)
        rotation = np.exp(1j*alpha)

        @lru_cache(None)
        def offset(chart, coordinate):
            active = abs(chart) in (0, 2) and coordinate <= shape.end
            sign = int(np.sign(chart))
            if active:
                t = 1-shape.taper(coordinate)[0]
                v = shape.addition(coordinate, angular)
                p = rotation*(v[0]+1j*v[1])
                z = sign*(v[2]+shape.b*t)
                return 1+shape.scale*t, p, z
            return 1+shape.scale, np.zeros(64, complex), np.full(64, sign*shape.b)

        with source.open() as src, target.open("w") as dst:
            for line in src:
                if line.startswith("comment"):
                    continue
                if line.strip() == "end_header":
                    dst.write(f"comment fixed large-amplitude metric comparison; phase {step}/4\n")
                    dst.write("comment split exact local height = z_base + marker_z_offset\n")
                    dst.write(line)
                    break
                dst.write(line)
            for i in range(14018):
                words = src.readline().split()
                x, y, _, base, mark = map(float, words[:5])
                if int(words[5]) != i:
                    raise ValueError("Unexpected material ordering")
                chart, coordinate, index = int(words[6]), float(words[7]), int(words[8])
                mult, p, z = offset(chart, coordinate)
                j = max(index, 0)
                xnew = mult*x+p[j].real
                ynew = mult*y+p[j].imag
                zbase = mult*base+z[j]
                zmark = mult*mark
                nums = " ".join(format(v, ".17g") for v in (xnew, ynew, zbase+zmark, zbase, zmark))
                dst.write(nums+" "+" ".join(words[5:])+"\n")
            faces = 0
            for line in src:
                fields = [int(word) for word in line.split()]
                if len(fields) != 4 or fields[0] != 3 or not all(0 <= i < 14018 for i in fields[1:]):
                    raise ValueError("Invalid input face")
                dst.write(line)
                faces += 1
            if faces != 28032:
                raise ValueError("Unexpected input triangle count")
        report.append({"file": name, "bytes": target.stat().st_size, "sha256": source_file_sha(target)})
    return {"vertices": 14018, "faces": 28032, "registered_meshes": report}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--params", type=Path, default=DEFAULT_PARAMS)
    commands = parser.add_subparsers(dest="mode", required=True)
    aud = commands.add_parser("audit")
    aud.add_argument("trial_dir", type=Path)
    aud.add_argument("--nx", type=int, default=441)
    aud.add_argument("--nu", type=int, default=153)
    mesh = commands.add_parser("mesh")
    mesh.add_argument("mesh_dir", type=Path)
    mesh.add_argument("output", type=Path)
    args = parser.parse_args()
    shape = Comparison(args.params)
    if args.mode == "audit":
        if args.nx < 2 or args.nu < 2:
            parser.error("Both grid counts must be at least 2")
        old = ShoulderTrial(args.trial_dir, shape.data["old_support"])
        result = audit(shape, old, args.nx, args.nu)
    else:
        result = write_meshes(shape, args.mesh_dir, args.output)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
