"""Reproduce the original positive power/exp arithmetic without AVX512 dispatch.

The pinned NumPy SVML instruction streams define the arithmetic, not a table of
field corrections. Generated C, libraries, upstream sources and receipts belong
in the run output. Existing field hashes remain mandatory independent checks.
"""
import argparse
import ast
import builtins
import ctypes
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import time
import urllib.request

REVISION = "3a713b13018325451c1b939d3914ceff5ec68e19"
SOURCES = {
    "pow": ("linux/avx512/svml_z0_pow_d_ha.s", "24282a2d15f708249486a519a47e11a8d2696c14c6437115b0613e21cbf71e01"),
    "exp": ("linux/avx512/svml_z0_exp_d_ha.s", "fd6538e25d5f689e34e35b136d3bda0d09b78142e468e15e6b895a889f5b0b60"),
    "LICENSE": ("LICENSE", "c17011467b4fe6e20fbfbeda4df09e58c2bca5480a063e55735a4000a379aad9"),
}
_library = None
_installed = False


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def translate(kind, source):
    """Translate the normal finite branch, including each explicit IEEE mode."""
    marker = f"__svml_d{kind}_ha_data_internal_avx512:"
    data = source.split(marker, 1)[1]
    words = list(map(int, re.findall(r"\.long\s+(\d+)", data)))[:640 if kind == "pow" else 272]
    assert len(words) == (640 if kind == "pow" else 272)
    values = struct.unpack("<" + "Q" * (len(words) // 2), struct.pack("<" + "I" * len(words), *words))
    body = re.split(r"jne\s+\.LBL_1_3", source.split(f"__svml_{kind}8_ha:", 1)[1], 1)[0]
    constants = ",".join(f"UINT64_C(0x{x:016x})" for x in values)
    guard = ("if(x==1.0)return 1.0; if(x==0.0 && y>0.0)return 0.0; "
             "if(!(x>0.0)||!isfinite(x)||!isfinite(y)||fabs(y*log2(x))>1000.0)return pow(x,y);"
             if kind == "pow" else "if(!isfinite(x)||fabs(x)>700.0)return exp(x);")
    lines = [f"static double scalar_{kind}(double x" + (",double y" if kind == "pow" else "") + "){",
             guard, f"static const uint64_t U[]={{ {constants} }};",
             "double z[16]={x" + (",y" if kind == "pow" else "") + "}; int ep=0,k1=0,k2=0;"]
    table = {}
    for line in body.splitlines():
        line = line.strip()
        if not line.startswith("v"):
            continue
        op = line.split()[0]
        reg = list(map(int, re.findall(r"%zmm(\d+)", line)))
        if not reg:
            raise ValueError("Unsupported instruction: " + line)
        dest = reg[-1]
        z = lambda i: f"z[{i}]"
        offset_match = re.search(r"(?:(\d+)\+)?__svml_", line)
        offset = int(offset_match.group(1) or 0) if offset_match else None
        if op == "vmovups":
            assert offset is not None
            statement = f"{z(dest)}=d(U[{offset // 8}]);"; table[dest] = offset
        elif op == "vmovaps":
            statement = f"{z(dest)}={z(reg[0])};"
        elif op == "vgetmantpd":
            assert "$10" in line
            statement = f"{z(dest)}=frexp({z(reg[0])},&ep);"
        elif op == "vgetexppd":
            statement = f"frexp({z(reg[0])},&ep); {z(dest)}=(double)(ep-1);"
        elif op == "vrcp14pd":
            # Only the subsequent 5-fraction-bit selector enters this branch.
            # The unchanged full-field SHA checks bind all actual selections.
            statement = f"{z(dest)}=1.0/{z(reg[0])};"
        elif op == "vrndscalepd":
            assert "$88" in line
            statement = f"{z(dest)}=nearbyint({z(reg[0])}*32.0)/32.0;"
        elif op in ("vpsrlq", "vpsllq"):
            shift = int(re.search(r"\$(\d+)", line).group(1))
            statement = f"{z(dest)}=d(u({z(reg[0])}){'>>' if op == 'vpsrlq' else '<<'}{shift});"
        elif op == "vpmovq2m":
            statement = f"k2=(int)(u({z(reg[0])})>>63);"
        elif op == "vpermt2pd":
            start = table.pop(dest)
            assert offset == start + 64
            statement = f"{z(dest)}=d(U[{start // 8}+(u({z(reg[0])})&15)]);"
        elif op == "vcmppd":
            if "%k1" not in line:
                continue
            assert "$17" in line
            statement = f"k1={z(reg[1])}<{z(reg[0])};"
        elif op == "vfpclasspd":
            continue  # Explicit scalar guards cover the branch domain.
        elif op == "vblendmpd":
            statement = f"{z(dest)}=k2?{z(reg[0])}:{z(reg[1])};"
        elif op in ("vaddpd", "vsubpd", "vmulpd"):
            symbol = {"vaddpd": "+", "vsubpd": "-", "vmulpd": "*"}[op]
            statement = f"{z(dest)}={z(reg[1])}{symbol}{z(reg[0])};"
            if "{%k1}" in line:
                statement = "if(k1){" + statement + "}"
        elif re.fullmatch(r"vf(?:madd|msub|nmadd)(?:213|231)pd", op):
            if "213" in op:
                a, b, c = z(dest), z(reg[1]), z(reg[0])
            else:
                a, b, c = z(reg[1]), z(reg[0]), z(dest)
            if op.startswith("vfmsub"):
                c = "-" + c
            if op.startswith("vfnmadd"):
                a = "-" + a
            statement = f"{z(dest)}=fma({a},{b},{c});"
        elif op == "vreducepd":
            assert "$65" in line
            statement = f"{z(dest)}={z(reg[0])}-floor({z(reg[0])}*16.0)/16.0;"
        elif op == "vandpd":
            assert offset is not None
            statement = f"{z(dest)}=d(u({z(reg[0])})&U[{offset // 8}]);"
        elif op == "vscalefpd":
            statement = f"{z(dest)}=ldexp({z(reg[1])},(int)floor({z(reg[0])}));"
        else:
            raise ValueError("Unsupported instruction: " + line)
        mode = "FE_TOWARDZERO" if "{rz-sae}" in line else "FE_DOWNWARD" if "{rd-sae}" in line else None
        if mode:
            statement = f"fesetround({mode}); {statement} fesetround(FE_TONEAREST);"
        lines.append(statement)
    lines += [f"return z[{1 if kind == 'pow' else 0}];", "}"]
    return "\n".join(lines)


def build(userbase, cached=None):
    site = userbase / "lib" / f"python{sys.version_info.major}.{sys.version_info.minor}" / "site-packages"
    data = site / "held10_svml"
    data.mkdir(parents=True, exist_ok=True)
    for key, (relative, expected) in SOURCES.items():
        dest = data / (key + ".s" if key in ("pow", "exp") else key)
        supplied = cached / dest.name if cached else None
        if supplied is not None and supplied.exists():
            shutil.copyfile(supplied, dest)
        elif not dest.exists():
            url = f"https://raw.githubusercontent.com/numpy/SVML/{REVISION}/{relative}"
            for attempt in range(5):
                try:
                    with urllib.request.urlopen(url, timeout=45) as response:
                        dest.write_bytes(response.read())
                    break
                except OSError:
                    if attempt == 4:
                        raise
                    time.sleep(min(20, 2 ** attempt))
        assert sha(dest) == expected, (key, "Upstream source SHA mismatch")
    source = "/* Copyright 1996-2023 Intel Corporation. See adjacent upstream sources and LICENSE. */\n"
    source += "#include <stdint.h>\n#include <stddef.h>\n#include <math.h>\n#include <fenv.h>\n#include <string.h>\n#pragma STDC FENV_ACCESS ON\n"
    source += "static double d(uint64_t v){double a;memcpy(&a,&v,8);return a;}\nstatic uint64_t u(double v){uint64_t a;memcpy(&a,&v,8);return a;}\n"
    source += "\n".join(translate(kind, (data / (kind + ".s")).read_text()) for kind in ("pow", "exp"))
    source += "\nvoid held10_power(const double*x,double e,double*y,size_t n){int m=fegetround();fesetround(FE_TONEAREST);for(size_t i=0;i<n;i++)y[i]=scalar_pow(x[i],e);fesetround(m);}\n"
    source += "void held10_exp(const double*x,double*y,size_t n){int m=fegetround();fesetround(FE_TONEAREST);for(size_t i=0;i<n;i++)y[i]=scalar_exp(x[i]);fesetround(m);}\n"
    cfile = data / "scalar.c"; cfile.write_text(source)
    library = data / "scalar.so"
    flags = ["-O0", "-fPIC", "-shared", "-frounding-math", "-ffp-contract=off", "-fno-fast-math", "-mfma"]
    subprocess.run([os.environ.get("CC", "cc"), *flags, str(cfile), "-o", str(library), "-lm"], check=True)
    for name in ("held10_portable_math.py", "held10_portable_main.py"):
        shutil.copyfile(Path(__file__).with_name(name), site / name)
    (site / "usercustomize.py").write_text("import os\nif os.environ.get('HELD10_CANONICAL_MATH') == '1':\n    from held10_portable_math import install\n    install()\n")
    report = dict(svml_revision=REVISION, upstream={k: v[1] for k, v in SOURCES.items()},
                  compiler_flags=flags, scalar_c=sha(cfile), library=sha(library),
                  builder=sha(Path(__file__)), runner=sha(Path(__file__).with_name("held10_portable_main.py")),
                  scope="Original-field hash checks remain mandatory; no field-specific value corrections.")
    (userbase / "manifest.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report), flush=True)


def library():
    global _library
    if _library is None:
        # PYTHONPATH may select this source module ahead of the installed copy.
        site = Path(os.environ["PYTHONUSERBASE"]) / "lib" / f"python{sys.version_info.major}.{sys.version_info.minor}" / "site-packages"
        _library = ctypes.CDLL(str(site / "held10_svml/scalar.so"))
        ptr = ctypes.POINTER(ctypes.c_double)
        _library.held10_power.argtypes = [ptr, ctypes.c_double, ptr, ctypes.c_size_t]
        _library.held10_exp.argtypes = [ptr, ptr, ctypes.c_size_t]
        _library.held10_power.restype = _library.held10_exp.restype = None
    return _library


def power(a, exponent):
    import numpy as np
    if not (isinstance(a, np.ndarray) and a.dtype == np.dtype("float64") and
            isinstance(exponent, (int, float, np.integer, np.floating)) and exponent not in (0, 1, 2, .5)):
        return a ** exponent
    source = np.ascontiguousarray(a)
    out = np.empty_like(source)
    ptr = ctypes.POINTER(ctypes.c_double)
    library().held10_power(source.ctypes.data_as(ptr), float(exponent), out.ctypes.data_as(ptr), source.size)
    return out


def install():
    global _installed
    if _installed or os.environ.get("HELD10_CANONICAL_MATH") != "1":
        return
    import numpy as np
    original_exp = np.exp
    original_compile = builtins.compile

    def exponential(value, *args, **kwargs):
        if args or kwargs or not isinstance(value, np.ndarray) or value.dtype != np.dtype("float64"):
            return original_exp(value, *args, **kwargs)
        source = np.ascontiguousarray(value); out = np.empty_like(source)
        ptr = ctypes.POINTER(ctypes.c_double)
        library().held10_exp(source.ctypes.data_as(ptr), out.ctypes.data_as(ptr), source.size)
        return out

    class Powers(ast.NodeTransformer):
        changed = False
        def visit_BinOp(self, node):
            node = self.generic_visit(node)
            if isinstance(node.op, ast.Pow):
                self.changed = True
                return ast.copy_location(ast.Call(ast.Name("__held10_power__", ast.Load()), [node.left, node.right], []), node)
            return node

    def compile_original(source, filename, mode, flags=0, dont_inherit=False, optimize=-1, **kwargs):
        targeted = any(part in str(filename) for part in (
            "visible-flex-held-10pct/scripts/", "visible-flexible-closed-surface/scripts/"))
        if targeted and mode == "exec" and isinstance(source, (str, bytes)) and not flags & ast.PyCF_ONLY_AST:
            tree = original_compile(source, filename, mode, flags | ast.PyCF_ONLY_AST, dont_inherit, optimize, **kwargs)
            visitor = Powers(); tree = visitor.visit(tree)
            if visitor.changed:
                i = 0
                if tree.body and isinstance(tree.body[0], ast.Expr) and isinstance(tree.body[0].value, ast.Constant) and isinstance(tree.body[0].value.value, str):
                    i = 1
                while i < len(tree.body) and isinstance(tree.body[i], ast.ImportFrom) and tree.body[i].module == "__future__":
                    i += 1
                tree.body.insert(i, ast.ImportFrom("held10_portable_math", [ast.alias("power", "__held10_power__")], 0))
                source = ast.fix_missing_locations(tree)
        return original_compile(source, filename, mode, flags, dont_inherit, optimize, **kwargs)

    library()
    np.exp = exponential
    builtins.compile = compile_original
    _installed = True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--userbase", type=Path, required=True)
    parser.add_argument("--upstream-cache", type=Path)
    args = parser.parse_args()
    build(args.userbase.resolve(), args.upstream_cache)
