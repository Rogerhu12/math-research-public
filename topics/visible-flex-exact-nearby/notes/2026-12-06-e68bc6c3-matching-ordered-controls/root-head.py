"""Two changed characteristic comparisons for the whole near-root R367 class."""
import hashlib
import pathlib

own = pathlib.Path(__file__).resolve().parent
original = own.parent / "2026-12-06-e68bc6c3-matching-interior-volume" / "run.py"
raw = original.read_bytes()
if hashlib.sha256(raw).hexdigest() != "77189b2dc2ecc9d4b031cb008eaa5dbd9dfe5f954e6a9caa350234ecad80c679":
    raise ValueError("the paid interior selection or left weight changed")
s = raw.decode()


def replace(needle, new):
    global s
    if s.count(needle) != 1:
        raise ValueError("ambiguous prior root observer hook")
    s = s.replace(needle, new)


# The interval pipeline first bounds the central radial polynomial and then
# all departures. The new metric departures are uniform on the whole cell,
# including endpoints and rings smaller than the generating grid.
start = 'for name in ("common.mjs","inner-check.mjs","root-check.mjs","join.mjs"):'
replace(start, """patch("root-check.mjs","const coeff=Object.fromEntries(ap),geom=",
      'if(ar.y<.001953125){const radius={a:8e-13,v:1.6e-9,K:1.34e-6};for(const [k,p]of ap)p.e+=radius[k];}const coeff=Object.fromEntries(ap),geom=')
"""+start)
replace('    print(run("join.mjs",work),flush=True)\n    jobs([("inner-check.mjs",(work,"annulus",r,4,0,cut_leaf)) for r in range(4)])',
        '''    jobs([("root-check.mjs",(work,sg)) for sg in (-1,1)])
    print("NEW_CLASS_ROOTS",json.dumps({sg:json.loads((work/("hj-"+str(sg)+".json")).read_text()) for sg in (-1,1)}),flush=True)
    print(run("join.mjs",work),flush=True)''')
if not (original.parent / "prior.json").is_file() or not (original.parent / "joined.json").is_file():
    raise ValueError("missing original selection and successful annular receipts")
exec(compile(s,str(original),"exec"),{"__file__":str(original),"__name__":"__main__"})
