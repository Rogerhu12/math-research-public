"""Compare the numerical rim API with the literal R1600 initial immersion."""
import json
from pathlib import Path
import numpy as np
from interface_target import RimTarget, Frozen


def main():
    f=Frozen()
    output=[]
    for X in (3,3.25,3.5,4):
        obj=RimTarget(X)
        q=np.linspace(-.31,2*np.pi-.31,1001)
        r,rp,_,a,ap,_,b,bp,_,z,zp,_=[float(x[0]) for x in f.profile.fields(np.array([X]),f.L)]
        co,si=np.cos(q),np.sin(q)
        c,s=np.cos(2*q),np.sin(2*q)
        stack=lambda *v:np.stack(np.broadcast_arrays(*v),axis=-1)
        orig=stack(r*co+f.e*a*co**3,r*si-f.e*a*si**3,z+f.e*b*c)
        ox=stack(rp*co+f.e*ap*co**3,rp*si-f.e*ap*si**3,zp+f.e*bp*c)
        oq=stack(-r*si-3*f.e*a*co**2*si,r*co-3*f.e*a*si**2*co,-2*f.e*b*s)
        dot=lambda x,y:np.sum(x*y,axis=-1)
        size=lambda x:float(np.max(np.abs(x)))
        initial=obj.evaluate(f.e,q)
        error=[size(initial[k]-t) for k,t in zip(("F","Fx","Fq"),(orig,ox,oq))]
        gram=0.;derivative=0.;unit=0.;symmetry=0.
        for v in (.332,.331,.32,.28,.24,.16,.08,0):
            a0=obj.evaluate(v,q);xx,qq=a0["Fx"],a0["Fq"]
            if not all(np.all(np.isfinite(t)) for t in a0.values()):raise ValueError("nonfinite output")
            gram=max(gram,*(size(dot(x,y)-dot(z1,z2)) for x,y,z1,z2 in
                                 ((xx,xx,ox,ox),(xx,qq,ox,oq),(qq,qq,oq,oq))))
            unit=max(unit,size(dot(a0["up"],a0["T"])),size(dot(a0["up"],a0["inward"])),
                     size(dot(a0["up"],a0["up"])-1))
            step=8e-6
            real=(obj.evaluate(v,q+step)["F"]-obj.evaluate(v,q-step)["F"])/(2*step)
            derivative=max(derivative,size(real-qq))
            if v==0:
                rotated=np.stack((-a0["F"][:,1],a0["F"][:,0],a0["F"][:,2]),axis=-1)
                symmetry=size(obj.evaluate(v,q+np.pi/2)["F"]-rotated)
        row=dict(X=X,endpoint_error=error,all_gram_array_error=gram,
                 difference_quotient_Fq=derivative,frame=unit,quarter=symmetry)
        print("CAP_TARGET_ADAPTER_CHECK",json.dumps(row),flush=True)
        output.append(row)
        if max(error)>3e-5 or max(gram,unit,symmetry)>3e-7:raise ValueError("initial or metric check")
    Path("target_checks.json").write_text(json.dumps(output,allow_nan=False)+"\n")


if __name__=="__main__":main()
