"""Measure the same signed shape change on the physical shoulder cone and the actual inner numerical shoulder."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.optimize import brentq
from arc_port_jet import sha,dot,norm,multiply,project
from compare_conical_endpoint import outer_frame
from evolve_conical_shoulder import ConePort
from readback_closed_step import eval_field
from smallcut_c2_representative import SharedJetQuintic
from true_profile import TrueTurns,v

def raw_port(raw,n):
    hx=float.fromhex;R=hx(raw['R_hex']);W=hx(raw['W_hex']);theta=np.arange(n)*2*np.pi/n
    c=[hx(x) for x in raw['x_odd_cos_hex']+raw['y_odd_sin_hex']+[raw['z_mean_hex']]+raw['z_even_cos_hex']]
    X,A,T,normal,b,C0=outer_frame(np.array(c),np.array(raw['odd']),np.array(raw['even']),R,W,theta)
    assert np.all(np.isfinite(X+A+T+normal)) and np.all(np.isfinite(b+C0))
    p=ConePort.__new__(ConePort);p.R=R;p.E=1+W*W
    mat=np.column_stack((X,A,T,normal,b,C0));p.fun=make_interp_spline(np.r_[theta,2*np.pi],np.vstack((mat,mat[0])),k=5,bc_type='periodic')
    return p,theta,b

def derivatives(port,physical,s,psi,warp,end):
    ell,hp,hpp=[float(x.mid) for x in physical.coordinate(v(s))];row=physical.pieces[-1];sig=-1/np.sqrt(port.E)
    r=float(row['radius'].mid)+sig*(ell-float(row['start'].mid))
    if s==end:r=port.R
    z=np.clip(4*s/end-3,0.,1.);e=warp*(1-z**3*(10-15*z+6*z*z));we=-120*warp*z*z*(1-z)**2/end;wee=-960*warp*z*(1-z)*(1-2*z)/end**2
    phi=psi-.5*e*np.sin(2*psi);ps=-.5*we*np.sin(2*psi);pt=1-e*np.cos(2*psi)
    pss=-.5*wee*np.sin(2*psi);pst=-we*np.cos(2*psi);ptt=2*e*np.sin(2*psi)
    Y,A,T,n,m,b=port.at(r,phi);P=m*m/b
    yll=multiply(P,n);ylp=sig*T+multiply(r*m,n);ypp=-r*sig*A+multiply(r*r*b,n)
    jets=[Y,hp*A+multiply(ps,r*T),multiply(pt,r*T),hpp*A+hp*hp*yll+multiply(2*hp*ps,ylp)+multiply(ps*ps,ypp)+multiply(pss,r*T),
          multiply(hp*pt,ylp)+multiply(ps*pt,ypp)+multiply(pst,r*T),multiply(pt**2,ypp)+multiply(ptt,r*T)]
    return jets,n,r,dict(gaussian_zero=True,curvature=float(np.max(abs(P+b))),support=float(dot(n,Y).min()),normal_z=float(n[:,2].min()))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('base','new','direction','shoulder','fixed','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--m',type=int,default=4096);a=p.parse_args();old=json.loads(a.base.read_bytes());new=json.loads(a.new.read_bytes())
    assert new['starting_raw_curve']==sha(a.base) and new['direction_sha256']==sha(a.direction)
    with np.load(a.shoulder) as z:
        k=z['knots'];end=k[-1];od=z['odd'];ev=z['even'];w=z['chart_warp'].item();p0=TrueTurns(json.loads(a.fixed.read_bytes()),z);rep=SharedJetQuintic(k,z['jets'])
    alpha=float(p0.pieces[-1]['start'].mid);s0=brentq(lambda s:float(p0.coordinate(v(s))[0].mid)-alpha,end-.7,end,xtol=5e-15)
    pbase,tt,_=raw_port(old,a.m);pnew,_,bn=raw_port(new,a.m);bp=pnew.fun(tt,1)[:,12]
    rows=[];names=('X','Xs','Xt','Xss','Xst','Xtt');tiny={}
    for s in [end,1.85,1.72,s0]:
        X,_,_,_=derivatives(pbase,p0,s,tt,w,end);Y,n,r,geom=derivatives(pnew,p0,s,tt,w,end)
        oldjets=[eval_field(rep,np.array([s]),i,tt,od,ev,False,j)[:,0] for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        change={name:float(norm(x-y).max()) for name,x,y in zip(names,X,Y)}
        toold={name:float(norm(x-y).max()) for name,x,y in zip(names,oldjets,Y)}
        u=pnew.R/r;J=1+np.sqrt(pnew.E)*(1-u/np.sqrt(1+(1-u*u)*bn*bn))/(1+bn*bn)*bp
        rows.append(dict(s=float(s),r=r,changed=change,against_finite_shoulder=toold,normalized_jac_range=[float(J.min()),float(J.max())],geometry=geom))
        if s==end or s==s0:
            pref='rim' if s==end else 'inner'
            tiny[pref+'_jets']=np.stack([project(Y[j],od,ev) for j in [0,1,3]])
    packet=a.out.with_suffix('.npz');np.savez_compressed(packet,**tiny,odd=od,even=ev)
    ans=dict(source=sha(Path(__file__)),starting=sha(a.base),new=sha(a.new),direction=sha(a.direction),shoulder=sha(a.shoulder),fixed=sha(a.fixed),
             arrays=sha(packet),samples=a.m,ruling_b_range=[float(bn.min()),float(bn.max())],rows=rows,
             scope='Full-angle numerical readback; no old interval certificate transferred to a changed curve.')
    a.out.write_text(json.dumps(ans,indent=2)+'\n');print(rows[0],rows[-1])
if __name__=='__main__':main()
