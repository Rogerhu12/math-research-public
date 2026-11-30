"""Rebuild the true R371 32-span field using only its twelve selected physical directions."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys
from types import SimpleNamespace


HERE = Path(__file__).resolve().parent
TARGET = "a1b9686566539dd1d595ff96608057b969af516f55af9f0efa0e5b16e7da36e0"
WARM = "d3e20f1267d0152ed419de4f4a0f5839afbcc180baedb8f3cb187040a95af6be"
WARM_COEF = "eb9e5f3edd64ea2d65702bf7e84dbb4e2a9b789b15444cc511aedec0cf2abe8e"
ROOT = "9dc9daa7a95527cee187ff22bc1e6713c8c182b74bb37d8d304bfb2d47d38787"
ROOT_COEF = "3a762073c6ae7b2dfea55cfaef00be7cadcb00a0160c7acb2827d634db1b9295"
# Original material-grid controls from job 141580980384, including its first real 60dd field.
CONTROLS = [
    ("support-32-6-rms22", 0.0078125, "60dd3397963e69dfc93439a0f1ec464614510952aea0ddb03e5b719417f22717",
     "cf1f1d1c25c051f36482774f7680055a6337faa0946edd7960605e8fd7d04548"),
    ("support-32-6-rms22", 0.023106784567099074, "be78865820147c820a917a859c95fe6fa707889800546daf8ef47a084aac06d8",
     "027e1727e089345a3720f5d25069be848556134138fab7e1868dbe465306d52c"),
    ("support-32-6-rms22", 0.012424610273750398, "9d015a5c295712cb96646b537819967d41ec13d1929fdf57216e7ee84f5ec196",
     "2551a2b98058072cb2a26827eb636ea8a500ff8a08f825efa00542d9487bb24b"),
    ("support-32-16-rms22", 0.005238194243438626, "8822d19b7386d611b2626782665dec078de12df6a585d35d362133521be0a095",
     "ed4559959a0e1879f63630881b7185a3a0343916a7fb813fbbf51671212d88ef"),
    ("support-32-6-rms22", 0.001953125, "a81bd2d193428ec3810982bb838a5b9a5d8d15def7fb45f2438a1b96d604a1be",
     "53dbe50151de2d0eb7d28e23c536f7e0e09781dc9159e2615472ae9e163a41ca"),
    ("support-32-6-spectral", 0.015625, "04a3f82051ec24d457818b48fee63061498a1c57a9983334a89d6589694d9c38",
     "672284013d0a8e9e4c78f2519f76b2d5c3aec61b2463820aefe0faa3b69255f7"),
    ("support-32-6-rms22", 0.016284416967366825, "5dfa88fc0102c14be0aef2ec0ec6865c33feb2d6492a3c6d9923c52940a4d69a",
     "b01d18f09b56ac205cc548776a31345234513e5c12a94766c1f9775a2c54066b"),
    ("support-32-6-spectral", 0.022836195066725056, "39b51121a3fa144552f58c18abc6374ecaeabeeb20c62a61d8b61c458cb87792",
     "a51d45a36a1825b106dbe7a671ceccac2a5795c7e78fd7dbbc5944e15d52eb62"),
    ("support-32-16-spectral", 0.008738206335485508, "9c81b62c5b1f5a0e7c812959b78b077695c39a3eea9cec22078c0642afcee8bf",
     "3e8b07c63975d06fe4e74d91ea0c210ed560be30085aeab5225005554862746c"),
    ("support-32-6-spectral", 0.04782380592335637, "147419a8d34a1b880f5cdd30b7b3456f18e1e694a7d5379aa5aa6c57b4e173bd",
     "cb7f382141e5123f3b540b39b1cf71570265e389dbed3e06cc9daa7f8162a96c"),
    ("support-32-16-spectral", 0.0032225375673330474, "4f470f5050adb15b7096530d1d5f566e1d7aa82b464ea3af8fc76b8cbacb35ec",
     "4f887c498cc989385f5bde424bc05ef244726cde5a33bf0fc36e3fab3b5ae802"),
    ("support-32-6-spectral", 0.012536238936184949, "c4b3713f461de59034b6744fb7197f5af6de70c003b0f6a045341896adf3a36d",
     "3d2731f7418ef866c1a3429dcd56e4c3b8da7c49bea1af7037ab2f997a865587"),
]


class WithOverrides:
    def __init__(self, wrapped, **values):
        self._wrapped = wrapped
        self.__dict__.update(values)

    def __getattr__(self, key):
        return getattr(self._wrapped, key)


def original(scripts):
    p = scripts/"3f95_r262_ascending_quadratic_continue.py"
    spec = importlib.util.spec_from_file_location("ascending32_original", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def controls(path):
    if path:
        v = json.loads(path.read_bytes())
        if v["scheme"] != "selected-covered32-physical-controls-v1" or v["target"] != TARGET:
            raise ValueError("Different fixed material metric or reconstruction procedure")
        prior = v["root"]
        for i, r in enumerate(v["rows"], start=1):
            if r["step"] != i or r["parent"] != prior:
                raise ValueError("The physical archive chain is incomplete")
            prior = r["field"]
        rows = [(r["strategy"],r["line"],r["field"],r["coefficient"]) for r in v["rows"]]
        return (v["initial"],v["initial_coefficient"],v["root"],v["root_coefficient"]), rows
    return (WARM,WARM_COEF,ROOT,ROOT_COEF), CONTROLS


def replay(o):
    quad = original(o.scripts)
    initial, rows = controls(o.controls)
    fixed = quad.fixed
    load = fixed.load
    compact = load("3f95_r262_ascending_local_support")
    counter = [0]
    audited_direction = [False]
    emitted = quad.source.emit

    def selected(f, curvature, models, jets, obs, raw, jac, x, tracked=False):
        step = counter[0]
        name = rows[step][0]
        parts = name.split("-", 3)
        if parts[:2] != ["support","32"] or parts[2] not in ("6","16"):
            raise ValueError(("Different physical angular band", name))
        channels = 3*int(parts[2])+2
        method = parts[3]
        enabled = [False]
        def curvature_only(parent, local, local_x, observations, scaled, J, checked):
            enabled[0] = local[0]["ops"][1][0].shape[-1] == channels
            if not enabled[0] or not method.startswith("curvature"):
                return [], True
            labels = [f"curvature{k}-{s}" for k in (curvature.RESERVE,8.64) for s in (1.,.25)]
            index = labels.index(method)
            solve, seen = curvature.linprog, []
            def one(*args, **kw):
                seen.append(len(seen))
                return solve(*args,**kw) if seen[-1] == index else SimpleNamespace(success=False)
            curvature.linprog = one
            try:
                ans = curvature.directions(parent,local,local_x,observations,scaled,J,checked)
            finally:
                curvature.linprog = solve
            if len(seen) != 4:
                raise ValueError("The original signed-curvature menu changed")
            return ans
        def propose(*args):
            return f.propose(*args) if enabled[0] and method == "rms22" else None
        def exchange(*args):
            return f.exchange(*args) if enabled[0] and method == "spectral" else None
        original_curv = WithOverrides(curvature, directions=curvature_only)
        physical = WithOverrides(f, propose=propose, exchange=exchange)
        ds, audit = compact.directions(physical, original_curv, models,jets,obs,raw,jac,x,tracked=tracked)
        if len(ds) != 1 or ds[0][0] != name:
            raise ArithmeticError(("Selected physical direction could not be regenerated", step+1, name))
        audited_direction[0] = True
        return ds, audit

    def exact_trial(models,x,jets,obs,direction):
        if not audited_direction[0]:
            raise ValueError("Unrecorded continuation direction")
        a = rows[counter[0]][1]
        if not 0 < a <= 1:
            raise ValueError("Original nonlinear scalar is out of range")
        y = x+a*direction
        result = [fixed.observation(m, fixed.physical(m,y)) for m in models]
        for model, j, old, new in zip(models,jets,obs,result,strict=True):
            change = quad.delta_jets(model,direction)
            c,b,q = quad.coefficients(model,j,change)
            pred = float(fixed.op(c+a*(b+a*q)).max())
            if new["violation"] or new["gram"] >= old["gram"]*(1-quad.GAIN) or abs(new["gram"]-pred)>1e-12:
                raise ArithmeticError(("Recorded control fails the original physical criterion", counter[0]+1))
        return max(v["gram"] for v in result),a,y,result

    def trace(stage,**facts):
        if stage=="actual_direct_from_eight_to_thirtytwo":
            in_fields = tuple(facts[k] for k in ("initial_8","initial_coefficient","nested_32","nested_coefficient"))
            if in_fields != initial:
                raise ValueError(("The physical eight-span field or genuine direct transfer differs", in_fields))
        if stage=="actual_quadratic_full_grid_successor":
            i = counter[0]; name,alpha,digest,coef = rows[i]
            predecessor = rows[i-1][2] if i else initial[2]
            if ([facts[k] for k in ("step","parent","strategy","line","field","coefficient","target")] !=
                    [i+1,predecessor,name,alpha,digest,coef,TARGET]):
                raise ArithmeticError(("Recorded genuine 32-span coefficient or archive differs",i+1,facts["field"],facts["coefficient"]))
            counter[0] += 1
            audited_direction[0] = False
        emitted(stage,**facts)

    masked = WithOverrides(compact, directions=selected)
    fixed.load = lambda name: masked if name=="3f95_r262_ascending_local_support" else load(name)
    quad.source.emit, quad.trial_on_direction = trace, exact_trial
    sys.argv = [str(o.scripts/"3f95_r262_ascending_quadratic_continue.py"),"--manifest",str(o.manifest),
                "--warm",str(o.warm),"--out",str(o.out),"--direct-nesting",
                "--candidate-directions","covered-local","--steps",str(len(rows))]
    quad.main()
    if not rows or counter[0] != len(rows):
        raise ArithmeticError("Incomplete selected 32-span physical lineage")
    p = o.out/"quadratic-receipt.json"
    result = json.loads(p.read_bytes())
    result["selected_control_replay"] = dict(source=quad.digest(Path(__file__)), controls=quad.digest(o.controls) if o.controls else
        "literal-12-controls-from-141580980384", verified_steps=counter[0], field=rows[-1][2], coefficient=rows[-1][3])
    p.write_text(json.dumps(result,separators=(",",":"),allow_nan=False)+"\n")
    emitted("verified_true_32_span_compact_lineage",**result["selected_control_replay"],receipt=quad.digest(p))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("scripts","manifest","warm","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    parser.add_argument("--controls",type=Path,help="A distinct real 32-span control log, checked from its eight-span root")
    replay(parser.parse_args())
