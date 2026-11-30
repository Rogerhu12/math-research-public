"""Run the frozen marked-length diagnostic with its one-key generator contract."""
import hashlib
import inspect
from pathlib import Path


ORIGINAL = "1d1f0024a05ba0b505ca70e1b9b462081f258991cf8a608f44c5ae8807747be6"
CALLS = (
    "loc.extension(F.br,*F.core,t[z],starts,key,F.L)",
    'loc.extension(F.br,F.meta["window"],F.M,W,t[z],starts,key,F.L)',
)


def install(step):
    marks = step.marks
    if getattr(marks.diagnostic, "_single_key_iterated", False):
        return
    if hashlib.sha256(Path(marks.__file__).read_bytes()).hexdigest() != ORIGINAL:
        raise ValueError("The marked-length formula has changed")
    source = inspect.getsource(marks.diagnostic)
    for call in CALLS:
        before = call + "[0]"
        if source.count(before) != 1:
            raise ValueError(("Unexpected single-jet call", before))
        source = source.replace(before, "next(iter(" + call + "))")
    scope = dict(marks.__dict__)
    exec(compile(source, __file__, "exec"), scope)
    marks.diagnostic = scope["diagnostic"]
    marks.diagnostic._single_key_iterated = True


def fixture(step):
    """Run the real locator, Gauss quadrature and repaired length diagnostic."""
    import numpy as np
    from types import SimpleNamespace

    class Basis:
        @staticmethod
        def radial(t, n, derivative):
            assert derivative == 1
            return np.ones((len(t), n - 1))

        @staticmethod
        def angular(modes, u, derivative):
            assert modes == [(0, 0), (2, 0)] and derivative == 0
            A = np.zeros((len(u), 3, 2))
            A[:, 2, 1] = 1.
            return A

    class Replay:
        def __init__(self, br, ends, angles):
            self.angles = angles

        def jets(self, seed, t, keys):
            assert keys == ((1, 0),)
            v = np.zeros((len(t), len(self.angles), 3))
            v[:, :, 2] = 1.
            return [v]

    chart = SimpleNamespace(fixed_metric=lambda ref, frozen, t: np.ones((len(t), 2)))
    local = np.array([[0., .03]])
    overlay = np.array([[0., .02]])
    f = SimpleNamespace(W=overlay, M=0, chart=chart, br=Basis(), rp=SimpleNamespace(Replay=Replay),
                        ends=None, ref=None, seed=(1., 5), frozen=(1., 5), core=((0., 1.), 0, local),
                        meta={"window": (0., 1.)}, L=1.)
    install(step)
    result = step.marks.diagnostic(f, overlay, 3, 7, (0.,), 1, gradient=False)
    row, = result["profile"]
    if (abs(row["minimum_trial"] - 1.05) > 3e-14 or abs(row["maximum_trial"] - 1.05) > 3e-14
            or abs(row["max_signed_lower"] + .1025) > 8e-14):
        raise ArithmeticError(("Actual one-key extension failed on a known marked length", row))
    return row
