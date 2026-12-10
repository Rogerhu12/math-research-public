"""Restore all pre-repair scientific code words used by R1603 from their literals."""
from pathlib import Path
import hashlib
import sys

HERE=Path(__file__).resolve().parent


def put(out,key,data):
    b=data.encode()
    assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==key
    (out/(key+".py")).write_bytes(b)


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    final=(HERE/"arclength_positive_caps.py").read_text()
    prior=final.replace("where=[int(i+1),int(j)]","where=[i+1,j]").replace(
        "steps,d2,replay=None):","steps,d2):").replace(
        "for stage,t in enumerate((0.,.25,.50,.75,1.)):","for t in (0.,.25,.50,.75,1.):").replace(
        "if replay is not None:\n            y=replay[stage].copy();accepted=None\n        for k in range(steps if t and replay is None else 0):",
        "for k in range(steps if t else 0):").replace(
        "d2=[-0.03901627696657524,-0.03900946032771842,-0.039010027568788214]",
        "d2=[second_stroke(n) for n in (40,100,250)]").replace(
        'old=np.load(Path("finished")/"physical_words_4.npy") if args[-2]==4 else None\n        z=experiment(*args,d2[-1],replay=old);done.append(z)',
        'z=experiment(*args,d2[-1]);done.append(z)')
    put(out,"b7f77e1403dd602f0aa47a3215f18c382b73a006",prior)
    initial=prior[:prior.index("import two_pole_finite_support as grid_module")]+prior[
        prior.index("grid_module.RING=1.25")+len("grid_module.RING=1.25\n"):]
    put(out,"f5ea6877181167a2ac130326194f2b234efbd32e",initial)
    bound=(HERE/"polar_chord_envelope.py").read_text().replace(
        "left=max(ZERO,lo(t));right=min(ONE,hi(t))\n    v=join(val(left),val(right));d=join(speed(left),speed(right))",
        "v=join(val(lo(t)),val(hi(t)));d=join(speed(lo(t)),speed(hi(t)))").replace(
        "v=hi(peak.sin()) if peak<lo(PI2) else ONE","v=ONE if peak>=PI2 else hi(peak.sin())")
    put(out,"e3ae537a2273547925abd5efa949b9e9bc8d2568",bound)


if __name__=="__main__":
    main(Path(sys.argv[1]))
