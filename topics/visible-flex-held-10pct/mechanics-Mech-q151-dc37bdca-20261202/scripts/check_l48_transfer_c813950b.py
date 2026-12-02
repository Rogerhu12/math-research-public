"""Check actual FreeShell.transfer on a polar mode without geometry tensors or a compact shell matrix."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from amplitude_free_spline import FreeShell,_basis


def view(n,m):
    return SimpleNamespace(n_meridian=n,n_angular=m,n=3*((n-1)*m+6)+28,n_extra=28,
                           length=1.,frame="polar_caps",family_order=24)


def check():
    a,b=view(24,32),view(48,64)
    src=np.zeros(a.n)
    # cos(u), X component, at the second clamped radial basis function.
    src[3]=1
    x=FreeShell.transfer(b,a,src)
    identity=FreeShell.transfer(a,a,src)
    if not np.array_equal(identity,src):
        raise AssertionError("same basis did not preserve coefficients")
    t=-1+2*np.array([.09,.24,.47,.63,.81,1.14,1.61])/a.n_meridian
    u=2*np.pi*(np.arange(131)+.319)/131
    def jets(view,coef):
        A=_basis(t,np.ones_like(t),np.zeros_like(t),u,view.n_meridian,view.n_angular)
        return np.stack([(v@coef[:-view.n_extra]).reshape(-1,3) for v in A],axis=1)
    da=jets(a,src);db=jets(b,x)
    errors=np.max(np.linalg.norm(da-db,axis=2),axis=0)
    if not np.all(np.isfinite(errors)) or errors[0]<=1e-12 or errors[5]<=1e-10:
        raise AssertionError("expected a measurable polar-mode transfer mismatch")
    src.fill(0.)
    src[-28:]=np.linspace(-.21,.37,28)
    enrich=FreeShell.transfer(b,a,src)
    if np.any(enrich[:-28]) or not np.array_equal(enrich[-28:],src[-28:]):
        raise AssertionError("exact common phase and rigid enrichments changed")
    return dict(status="passed",scope="actual 24x32 to 48x64 cubic transfer on a manufactured polar harmonic",
                source_coefficients=a.n,destination_coefficients=b.n,max_error_X_Xt_Xu_Xtt_Xtu_Xuu=errors.tolist(),
                common_enrichments_unchanged=True,same_basis_coefficients_identical=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path)
    a=p.parse_args();s=json.dumps(check(),indent=2)+"\n"
    if a.out:
        a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(s)
    print(s,end="")
