"""Actual meridional root source and fixed-time field derivatives on its aligned collars."""
import json,sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table
from r508_material_inner import J
from r518_pointwise_root_body import projected,trace_coefficients,root_only,T0

def out(b):
    lo,hi=b.hull()
    return [float(np.nextafter(lo,-np.inf)),float(np.nextafter(hi,np.inf))]

def metric_row(rows,side,root,full):
    """Normalized inward Taylor coefficients; derivatives of w use log w'=u."""
    cap=rows[side][:4] if full else rows[side][:1]
    eps=1-2*side
    def hull(a):
        return Ball.endpoints(min(out(z)[0] for z in a),max(out(z)[1] for z in a))
    def val(key,j):
        delta={'u':'deltaU','k':'deltaK','kap':'deltaKap'}[key]
        return hull([Ball.endpoints(*r[key][j])+Ball.endpoints(*r[delta][j]) for r in cap])
    w=hull([Ball.endpoints(*r['w'])*(1+Ball(0.,max(r['dlogW'] for r in cap)*1.0000001)) for r in cap])
    u,up,upp=[val('u',j) for j in range(3)]
    k,kp,k2=[val('k',j) for j in range(3)]
    if not full:k=Ball(0.)
    return dict(root=root,w=[out(w),out(w*u*eps),out(w*(u*u+up)/2)],
                u=[out(u),out(eps*up),out(upp)],k=[out(k),out(eps*kp),out(k2)],
                kap=[out(val('kap',j)) for j in range(4)])

def correction(side):
    """Only first time jets of field-dependent expressions enter G."""
    w=1.724;v=1.338836e-8
    p=(1.314386e-7,9.27641e-8)[side]*w
    a=(2.146526e-8,1.364751e-8)[side]*w
    q=(4.693968e-6,1.587657e-6)[side]*w*w+.40*p
    aa=(1.656484e-7,8.672371e-8)[side]*w*w+.40*p
    pa=(7.897904e-7,3.571918e-7)[side]*w*w+.40*a
    qt=(.00694140,.01577987)[side]
    old=[2.851e-12,3.541e-11,3.071e-9,.000141]
    sizes=[[v,a,aa,9*aa],[p,pa,9*pa,81*pa],[q,9*q,81*q,729*q],[qt,9*qt,81*qt,729*qt]]
    def change(jets):
        return [tuple(f+J(Ball(0.,(sizes[k][l]+old[k]*9**l)*1.0000001),Ball(0.,(sizes[k+1][l]+old[k+1]*9**l)*1.0000001),0.)
                      for k,f in enumerate(row)) for l,row in enumerate(jets)]
    return change

def observe(z,rows,side,n,field_changes=correction):
    rr=rows[side][0];root=Ball.endpoints(*rr['root'])
    shift=rr['rootShift']+2e-14;newroot=out(root+Ball(0.,shift))
    current=metric_row(rows,side,newroot,True);ct=metric_row(rows,side,newroot,False)
    reference=root_only({'root':rr['root']},side); trace=trace_coefficients(z,root)
    tables=root_table(n);ang=np.nextafter(np.pi/n+1e-14,np.inf);tube=ang+7.54*4*T0
    result=np.zeros(6)
    for j in range(0,n,128):
        i=np.arange(j,min(n,j+128))
        G,b,m=projected(current,trace,z,side,i,n,tables,tube,(0.,T0),perturb=field_changes(side))
        Go,_,_,fo,_=projected(reference,trace,z,side,i,n,tables,ang,(0.,0.),details=True)
        _,_,_,fn,_=projected(ct,trace,z,side,i,n,tables,ang,(0.,0.),perturb=field_changes(side),details=True)
        M=float(np.max(m.mag()));B=float(np.max(b.mag()))
        if B>4 or M*T0>.1:raise ValueError('initial tube')
        E=np.sqrt(T0)*(np.max((G-Go).mag())+M*T0/(1-M*T0)*np.max(G.mag()))
        result=np.maximum(result,[E,np.max((fn-fo).mag()),M,B,np.max(G.mag()),np.max(fn.mag())])
    # In the full .000901 aligned portion, bound physical angular derivatives of the
    # old scalar. These transfer the field even if a base time knot lies between
    # the old and new material clocks. The central balanced bubble is affine here.
    lo=float(root.c)-.000902;hi=float(root.c)+.000902
    sel=np.flatnonzero((z.times[1:]>=lo)&(z.times[:-1]<=hi)); maxima=np.zeros(8)
    for i in sel:
        v,p,_,acc=z.data(i);h=Ball(z.times[i+1])-Ball(z.times[i])
        qbox=sum([Ball(t.mag()) for t in acc],Ball(0.))
        qt=sum([Ball(t.mag())*j for j,t in enumerate(acc)],Ball(0.))/h
        pbox=Ball(p.mag())+h*qbox
        if side:pbox=pbox+Ball(z.ca.mag())*(Ball(6.)-Ball(5.05))/140
        k=Ball(np.arange(len(p.c),dtype=float))
        pa=(k*pbox).sum()*7.65;paa=(k*k*pbox).sum()*7.65**2+(k*pbox).sum()*30
        qa=(k*qbox).sum()*7.65
        vals=[pbox.sum(),pa,paa,qbox.sum(),qa,qt.sum(),h,qt.sum()*1e-10]
        maxima=np.maximum(maxima,[float(np.max(x.mag())) for x in vals])
    return dict(side=side,times=len(sel),initial=(result*1.00000001+1e-12).tolist(),
                collarField=(maxima*1.00000001+1e-15).tolist())

if __name__=='__main__':
    work=Path(sys.argv[1]);rows=json.loads((work/'aligned.json').read_text())
    z=Scalar(work/'meta.json',work/'jets.bin')
    print('R556_DIRECTIONAL_ROOT '+json.dumps([observe(z,rows,side,8192) for side in (0,1)]),flush=True)
