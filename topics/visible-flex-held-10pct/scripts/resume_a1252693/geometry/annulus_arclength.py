"""Pseudo-arclength continuation at fixed physical q151 metric and deep linear port.

The continuation parameter multiples the given genuine rim height. A two-RHS
collocation Newton factorization corrects the full state and amplitude together.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from annulus_lobatto import Annulus, Q, R, fl, SOURCES, digest, physical, interpolated, assemble, condensed_step

def load_field(path):
    data=np.load(path)
    row=next(r for r in json.loads((path.parent/'history.json').read_text())
             if r['accepted'] and r['field_sha256']==digest(path))
    return data,np.column_stack((data['y'].T,data['dy'].T)),row

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('left','right','source_history','port','out'):
        parser.add_argument('--'+key.replace('_','-'),type=Path,required=True)
    parser.add_argument('--steps',type=int,default=36)
    parser.add_argument('--angles',type=int,default=256)
    parser.add_argument('--tol',type=float,default=3e-9)
    parser.add_argument('--iterations',type=int,default=10)
    args=parser.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    lo,old,_=load_field(args.left);hi,state,rrow=load_field(args.right)
    t=hi['x']; assert np.array_equal(lo['x'],t) and lo['geometry'].item()==hi['geometry'].item()
    h=json.loads(args.source_history.read_text());assert tuple(h['source_sha256'])==SOURCES
    assert all(e['metric']==hi['geometry'].item() for e in h['history'])
    fl.RO=Q(1,10**5);group=[(Q(i),Q(j),list(map(Q,c))) for i,j,c in h['geometry']];mesh=fl.numerical(group)
    ls=float(lo['scale']);s=float(hi['scale']);M=rrow['modes'];k=2*M+1
    H=hi['Hphysical']/s;assert np.max(abs(lo['Hphysical']/ls-H))<3e-16
    port=json.loads(args.port.read_text());assert port['config_sha256']==fl.CONFIG and len(port['D'])>=M
    if port['graph_sha256']!=fl.GRAPH:
        assert port['verified_prefix_graph_sha256']==fl.GRAPH and digest(args.port.with_name('graph.json.gz'))==port['graph_sha256']
    model=Annulus(mesh,H,np.array(port['D'][:M]),args.angles)
    model.qr=True
    check=Annulus(mesh,H,np.array(port['D'][:M]),max(512,2*args.angles))
    weights=np.r_[np.diff(t)[0]/2,(t[2:]-t[:-2])/2,np.diff(t)[-1]/2]/(t[-1]-t[0])
    order=2*np.arange(1,M+1)
    modeweights=np.r_[order**4,np.ones(M+1)]
    def inner(x,y):
        return float(np.einsum('r,rf,rf,f',weights,x[:,:k],y[:,:k],modeweights))
    def length(x,sl):
        return np.sqrt(sl*sl+inner(x,x))
    first=length(state-old,s-ls); target=first;rows=[]
    for idx in range(args.steps):
        tx,ts=state-old,s-ls;norm=length(tx,ts);tx/=norm;ts/=norm
        px=state+target*tx;ps=s+target*ts;x=px.copy();scale=ps
        norms=[]
        accepted=False
        for it in range(args.iterations):
            f,dom=assemble(model,t,x,scale);g=inner(tx,x-px)+ts*(scale-ps)
            current=max(np.max(abs(f)),abs(g));norms.append(float(current))
            if current<args.tol and dom>0:
                accepted=True;break
            fix,response=condensed_step(model,t,x,scale,True)
            denom=ts+inner(tx,response)
            if abs(denom)<1e-14:break
            ds=(g-inner(tx,fix))/denom; dx=fix+response*ds
            merit=f@f+g*g
            for j in range(12):
                a=2.**(-j); z=x-a*dx;v=scale-a*ds;fz,dz=assemble(model,t,z,v)
                gz=inner(tx,z-px)+ts*(v-ps)
                if dz>0 and fz@fz+gz*gz<(1-1e-4*a)*merit:
                    x,scale=z,v;break
            else:break
        row=dict(scale=float(scale),accepted=accepted,iterations=norms,predictor_ds=float(target),
                 previous_dscale_ds=float(ts),modes=M,source_sha256=SOURCES,port_sha256=digest(args.port))
        if accepted:
            y,v=np.split(x,2,axis=1);checks=[]
            for frac in (0.,.25,.5,.75,1.):
                yq,vq=interpolated(y,v,np.diff(t),frac);eq,detail=physical(check,t[:-1]+frac*np.diff(t),yq,vq)
                checks.append(dict(fraction=frac,projected=float(np.max(abs(eq))),S=float(detail[0]),D=float(detail[1]),raw=float(detail[2]),physical_Darboux=float(detail[3])))
            path=args.out/f'field-{idx:03d}.npz'
            np.savez_compressed(path,x=t,y=y.T,dy=v.T,scale=scale,Hphysical=scale*H,geometry=hi['geometry'])
            row.update(checks=checks,field_sha256=digest(path))
            ls,s=s,scale;old,state=state,x
            if len(norms)<=4:target=min(3*first,target*1.2)
            elif len(norms)>7:target*=.75
        else:target*=.48
        rows.append(row);(args.out/'history.json').write_text(json.dumps(rows,indent=2)+'\n')
        print(idx,accepted,scale,ts,norms[-1],target,flush=True)
        if target<first/50:break

if __name__=='__main__':main()
