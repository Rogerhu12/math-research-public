"""A directed spatial-slab proof, then new exact-metric cone test stations on the saved crown."""
import json,math,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import directed as d
import rangegate as rg
import basecloud as old
from scipy.sparse.csgraph import dijkstra
q=d.q
def proof(out):
    ob=d.Longitude(F(261125,262144));leaves=[];w=F(0)
    lower=q(F(9052,10000));minball=None
    for j,le in enumerate(ob.lengths):
        todo=[(F(0),F(1))]
        while todo:
            a,b=todo.pop();p=(a+b)/2;c,t=ob.loc(j,p);Q=d.inner(c,t);rh=le*q((b-a)/2)
            delta=(1+d.R)*rh
            rad=d.nonnegative_root(Q[0]**2+(Q[1]-d.CZ)**2)+delta
            if rad**2+lower**2<d.S**2:
                lo=rg.lo(d.nonnegative_root(d.S**2-rad**2))
                leaves.append((j,str(a),str(b),lo));w+=b-a
            else:
                if b-a<F(1,2**20):raise ArithmeticError(('actual common cylinder too short',j,p))
                todo.extend([(a,p),(p,b)])
    if w!=len(ob.lengths):raise ArithmeticError('noncovering directed leaves')
    ct=[ob.loc(1,F(1,2)),ob.loc(7,F(1))]
    z=[d.inner(c,t)[1] for c,t in ct]
    if not z[0]<d.CZ<z[1]:raise ArithmeticError('the spherical axial poles are not in the interior')
    R0=d.rr;Bt=10/(2*(d.S+d.R)-2*d.eps);B0=1/R0
    h0=q(F(4201,10000));dy=h0-q(F(38,100));U=2*R0*((dy+2*d.eps)/(2*R0)).asin()
    alpha=(B0+Bt)*U;pos=(B0+Bt)*U**2/2+2*d.eps;top=q(F(905,1000))
    horizontal=pos+(top-h0)*alpha.sin();vertical=pos+(top-h0)*(1-alpha.cos())
    total=pos+2*(top-h0)*(alpha/2).sin()
    z=dict(fixed_axis_Q=[str(x) for x in z],Dlower=str((2*(d.S+d.R)-2*d.eps).lower()),
           b_min_lower=min(x[-1] for x in leaves)/1e6,merged_measure=str(w),leaf_count=len(leaves),
           U=str(U.upper()),alpha=str(alpha.upper()),base_error=str(pos.upper()),
           horizontal=str(horizontal.upper()),vertical=str(vertical.upper()),full_position=str(total.upper()))
    (out/'directed-vertical-collar-transfer.json').write_text(json.dumps(dict(**z,leaves=leaves),indent=2))
    print('CERTIFIED_UNIFORM_CYLINDER_AND_EXACT_ISOMETRY_CONE',json.dumps(z),flush=True)
    return float(alpha.upper()),float(pos.upper())
def finite_budget(h0):
    # A purely distance-based 1ppm hinge; no assumption on Christoffel symbols.
    h=q(h0);s0=q(F(3,10));h1=q(F(4201,10000));h2=q(F(38,100));a=q(F(1,4))
    xi=d.nonnegative_root(q(F(999999,1000001)))
    r=(2*(d.S+d.R)-2*d.eps)/10
    ell=h-s0;mix=2*d.rr*((h1-h2+2*d.eps)/(2*d.rr)).asin()
    lo=xi*(ell-2*d.eps);hi=(ell+mix-(h1-h2))/xi;c=xi*(a+ell-2*d.eps)
    du=d.nonnegative_root((((a+hi)/r).cosh()-(c/r).cosh())/(2*(a/r).sinh()*(lo/r).sinh()))
    endpoint=max((hi-ell).upper(),(ell-lo).upper())+hi**2/(2*r)+2*hi*du
    return rg.hi(endpoint)/1e6,rg.hi(2*du.asin())/1e6
def main():
    out=Path('out');out.mkdir(exist_ok=True);alpha,base=proof(out)
    z=np.load('cloud.npz');xx=z['xyz'];tag=z['part'];a0=z['p1'];v0=z['p2']
    L=old.g.PERIOD;lh=old.g.LH
    l=np.unique(np.r_[np.linspace(0,L,224,endpoint=False),lh+2.36,L-2.36,lh+3.5,L-3.5]);n=len(l)
    levels=np.array([.60,.75,.905]);ll=np.tile(l,len(levels));hh=np.repeat(levels,n)
    ref=old.g.Body(old.LAM);x=ref.eval(ll,0*ll)[0]+hh[:,None]*old.EY if hasattr(old,'EY') else ref.eval(ll,0*ll)[0]+hh[:,None]*np.array([0.,1.,0.])
    points=np.vstack((xx,x));offset=len(xx);sid=offset+np.arange(len(x))
    G=old.graph(points,128)
    # The physical receiver force is a cone on each new material station.
    # Only the horizontal plane is used for same-level pairs.
    block=12;U=[]
    for b in range(0,len(sid),block):U.extend(dijkstra(G,directed=False,indices=sid[b:b+block])[:,sid])
    U=np.array(U);e=base+2*np.maximum(hh-.4201,0)*np.sin(alpha/2)
    finite=[finite_budget(v) for v in (F(3,5),F(3,4),F(181,200))]
    ef=np.repeat(np.array([v[0] for v in finite]),n);print('MEASURED_ONE_PPM_HINGE_BOUNDS',finite,flush=True)
    result=[];keep={}
    phases=[.77,.78,.79,.80,.81,.8125,.815,.817,.82,.84,.86]
    for lam in phases:
        obj=old.g.Body(lam);C=obj.eval(ll,ll*0)[0]+hh[:,None]*[0.,1.,0.]
        ch=np.linalg.norm(C[:,None]-C[None,:],axis=2)
        gap=ch-e[:,None]-e[None,:]-U
        ij=np.triu_indices(len(x),1);best=np.argmax(gap[ij]);i,j=int(ij[0][best]),int(ij[1][best])
        row=dict(lam=lam,maximum=float(gap[i,j]),bare_gap=float(ch[i,j]-U[i,j]),i=i,j=j,l=[ll[i],ll[j]],
              heights=[hh[i],hh[j]],cone_error=[e[i],e[j]],working_chord=float(ch[i,j]),path=float(U[i,j]))
        close=ch-ef[:,None]-ef[None,:]-U*np.sqrt(1.000001/.999999)
        k1=np.argmax(close[ij]);ip,jp=int(ij[0][k1]),int(ij[1][k1]);row['finite_ppm']=dict(maximum=float(close[ip,jp]),i=ip,j=jp,l=[ll[ip],ll[jp]],h=[hh[ip],hh[jp]],chord=float(ch[ip,jp]),initial_path=float(U[ip,jp]))
        result.append(row)
        # Retain a whole candidate witness even when it has no positive excess.
        dist,pr=dijkstra(G,directed=False,indices=sid[i],return_predecessors=True)
        path=[int(sid[j])]
        while path[-1]!=sid[i]:
            path.append(int(pr[path[-1]]))
            if path[-1]<0:raise ArithmeticError('unconnected witness')
        ids=np.array(path[::-1]);tg=np.r_[tag,np.array(['wall']*len(x))];pa=np.r_[a0,ll];pb=np.r_[v0,hh]
        stem=f'{lam:.4f}';keep[stem+'_xyz']=points[ids];keep[stem+'_labels']=tg[ids]
        keep[stem+'_meridian_or_roof_x']=pa[ids];keep[stem+'_height_angle_or_roof_z']=pb[ids]
        print('TRUE_CYLINDER_CONE_NEW_HIGH_MATERIAL_PRICE',json.dumps(row),flush=True)
    np.savez_compressed(out/'high-crown-stations-and-all-comparisons.npz',initial_upper=U,raw=points[sid],l=ll,h=hh,
        errors=e,finite_errors=ef,initial_chord=np.linalg.norm(x[:,None]-x[None,:],axis=2),phase=phases,**keep)
    (out/'new-high-crown-exact-cone-window.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()
