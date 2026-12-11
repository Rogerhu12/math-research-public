"""A later start on the certified path changes the actual diameter budget, while every new terminal interpolation is retained."""
import sys,json
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_test_the_full_tube_of_the_actual_terminal_spherical_shape_changes_over_their_complete_interpolation as previous
import r940_enclose_the_two_endpoint_diameters_and_signed_rigid_witnesses_for_the_new_595_segment_thick_spherical_motion as spare
cert=previous.cert;mass=previous.mass

def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    get=lambda name:np.load(next(root.rglob(name)))
    data=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz');old=get('all-focal-and-radial-support-cells-on-the-continued-physical-sphere.npz')
    c,s,d,axes=[data[k] for k in ('coeff','s','d','axes')];xr=mass.build_samples(axes,c);R=arb(str(q['radius']));dy=mass.dy
    oldlist=old['remaining'];assert float(old['radius'])>.81528 and min(oldlist[:,0])>=14
    I96=mass.WorldGrid.axes(None,192,False,False);rules={};left=[];summary=[]
    for j in np.unique(oldlist[:,0]):
        j=int(j);base=xr[:,:,j];v=xr[:,:,j+1]-base
        parts=oldlist[oldlist[:,0]==j]
        for i in np.unique(parts[:,1]):
            rr=parts[parts[:,1]==i];n0=int(rr[0,2]);assert np.all(rr[:,2]==n0)
            cells=np.unique(np.concatenate([np.arange(z[3],z[3]+z[4]) for z in rr]))
            # Group the saved failed leaves in coarser parents. This enlarges the set that is proved.
            n=q['levels'][0];assert n0%n==0;k=n0//n
            parents=np.unique((cells//(2*n0)//k)*2*n+(cells%(2*n0)//k))
            for sub in range(q['splitmore']):
                ts=[(i+(sub+x)/q['splitmore'])/6 for x in (0,1)];verts=[base+t*v for t in ts]
                St=[(1-dy(t))*dy(s[j])+dy(t)*dy(s[j+1]) for t in ts];Dt=[(1-dy(t))*dy(d[j])+dy(t)*dy(d[j+1]) for t in ts]
                L=float(min(((x-R)/y).lower() for x,y in zip(Dt,St)))-2e-9;H=float(max(((x+R)/y).upper() for x,y in zip(Dt,St)))+2e-9
                ms=np.max([mass.bounds(mass.grid(z,I96),96) for z in verts],axis=0)+2e-7
                keep=parents.copy()
                for lev,n in enumerate(q['levels']):
                    if not len(keep):break
                    if lev:
                        aa=2*(keep//n);bb=2*(keep%n);keep=np.stack([(aa+a)*2*n+bb+b for a in (0,1) for b in (0,1)],1).ravel()
                    if n not in rules:rules[n]=mass.WorldGrid.axes(None,2*n,False,False)
                    aa=keep//(2*n);bb=keep%(2*n)
                    vv,ind=np.unique(np.stack([(aa+a)*2*n+(bb+b)%(2*n) for a in (0,1) for b in (0,1)],1).ravel(),return_inverse=True)
                    xyz=np.array([cert.sample.sparse_grid(rules[n],vv,z,n) for z in verts])
                    bad,mar=previous.region(xyz,ind.reshape(-1,4),ms,L,H,n);summary.append([j,i,sub,n,len(keep),len(bad),*mar]);keep=keep[bad]
                if len(keep):
                    keep=np.sort(keep);st=np.r_[0,np.flatnonzero(np.diff(keep)!=1)+1];ed=np.r_[st[1:],len(keep)]
                    left.extend([j,i,sub,n,int(keep[a]),int(b-a)] for a,b in zip(st,ed))
        print('SMALLER TRUE INITIAL DIAMETER AND REMAINING TUBE CELLS',j,sum(z[-1] for z in left if z[0]==j),flush=True)
        np.savez_compressed(out/'smaller-initial-diameter-complete-physical-tube.npz',remaining=left,history=summary,radius=q['radius'])
    marks=get('physical-shortcut-exchange-on-the-terminal-three-integral-sphere.npz')['terminal_directions'][[0,5]]
    e=spare.e;ax=[[dy(x) for x in row] for row in axes];C=[dy(v) for v in c[-1]];positions=[]
    for raw in marks:
        v=e.unit([dy(x) for x in raw]);U,g=e.sphere_field(v,ax,C);w=(U*U+sum(x*x for x in g)).sqrt()
        positions.append([dy(s[-1])*x/U+dy(d[-1])*(U*x+y)/w for x,y in zip(v,g)])
    chord=sum((a-b)**2 for a,b in zip(*positions)).sqrt()
    diameter,H=spare.raw_diam(xr[:,:,-1],q['diameter_n']);diameter=dy(s[-1])*diameter+2*dy(d[-1])
    D=arb('8.06') if diameter.lower()>arb('8.07') else arb('8.08')
    sep=max(arb(0),diameter.lower()-D,D-diameter.upper())/2
    print('TERMINAL CHORD AND DIAMETER AFTER THE FORTY-TWO TRUE CHANGES',str(chord),str(diameter),str(D),str(sep),str((D-chord)/2),str(R),sum(z[-1] for z in left),flush=True)
    (out/'actual-terminal-chord-and-diameter-for-the-smaller-start.json').write_text(json.dumps(dict(chord=str(chord),diameter=str(diameter),selected_initial=str(D),image_gap=str(sep),macro=str((D-chord)/2),raw_second=H,remaining=sum(z[-1] for z in left))))
if __name__=='__main__':main()
