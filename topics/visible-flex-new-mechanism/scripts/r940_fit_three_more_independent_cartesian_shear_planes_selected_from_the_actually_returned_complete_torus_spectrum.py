"""Select three rational shear planes on the genuine retained three-shear torus."""
from pathlib import Path
import numpy as np
from flint import arb
import maintained_triangular_shear_host as host
from new_three_shear_torus_before_recomputing_all_active_directions import ID,ZIP

SOURCE_OUT='three_nested_planar_world_shears_on_the_attained_frame_sixteen_torus.json'
SOURCE_PAR='retained_three_planar_world_fields_on_the_physical_frame_sixteen_torus.npz'
OUT='six_successive_physical_transverse_shears_on_the_actual_returned_frame_sixteen_torus.json'
PAR='selected_second_set_of_three_physical_world_shears_on_the_returned_registered_torus.npz'


class Returned:
    def __init__(self,d,mix,gain,frame,frs,old_source):
        rec=d.read(SOURCE_OUT);k=rec['selected']
        if not rec['finished'] or k is None or rec['parent']!=old_source:raise ArithmeticError('the earlier three-shear step was not attained')
        with np.load(d.previous/SOURCE_PAR,allow_pickle=False) as z:
            if int(z['world'])!=old_source or int(z['parent_gain'])!=gain or int(z['parent_frame'])!=frame or str(z['target'].item())!=d.view['reference_sha']:
                raise ArithmeticError('different material tensor or physical parent')
            self.C=z['weights'].copy();self.knots=z['knots'].copy();self.den=int(z['denominator'])
            if not np.array_equal(z['axes'],[x for x,_ in frs]) or not np.array_equal(z['axis_denominators'],[y for _,y in frs]) or self.den!=host.DEN:raise ArithmeticError('different old rational planes')
        self.sides=np.array(rec['trials'][k]['sides']);self.chosen=int(k);self.mix=mix;self.frs=frs;self.axes=[a/d for a,d in frs]

    def tangents(self,t,x,T):return host.three.move(x,T,self.axes,self.mix(t,self.C,self.knots)/self.den)

    def jets(self,t,W):return host.three.jets(W,self.axes,self.mix(t,self.C,self.knots)/self.den)

    def endpoints(self,cap,marks,ends):
        def apply(x,k):
            for fr,c in zip(self.frs,self.C[k]):x=host.win.directed_point(x,c,self.den,fr)
            return x
        osc=sum((arb(max(0,int(c.max()))-min(0,int(c.min())))/self.den for c in self.C[0]),arb(0))
        return (cap+osc).upper(),[[apply(x,k) for x in marks[k]] for k in (0,-1)],[apply(x,-1) for x in ends]


def select_frames(X,T):
    stride=max(1,len(X)//39)
    sampled_times=list(range(0,len(X),stride))
    ix=sorted(set(sampled_times+[len(X)-1]));xs=[];u=[]
    for j in ix:
        e,V=np.linalg.eigh(T[j]@T[j].swapaxes(1,2))
        for k,sg in ((0,-1),(1,1)):
            q=np.argsort(sg*(e[:,k]-1))[-4:]
            vel=np.einsum('ni,nij->nj',V[q,:,k],T[j][q])
            xs.extend(X[j][q]);u.extend(vel)
    x=np.asarray(xs);u=np.asarray(u);norm=np.sum(u*u,axis=1)
    bank=[];scores=[];seen=set()
    for fr in host.physical.old.FRAMES:
        for M,den in host.three.frames(fr):
            R=M/den;key=tuple(R.ravel())
            if key in seen:continue
            seen.add(key);g=host.three.op.basis(x,R[1:],1)[:,1:3]
            response=2*(u@R[0])[:,None]*np.einsum('ni,nij->nj',u@R[1:].T,g)
            bank.append((M,den));scores.append(np.sum(response*response,axis=1)/norm**2)
    totals=np.zeros(len(x));chosen=[]
    for _ in range(3):
        avail=[i for i in range(len(bank)) if all(abs((bank[i][0][0]/bank[i][1])@(bank[k][0][0]/bank[k][1]))<.99 for k in chosen)]
        def rank(i):
            a=np.sqrt(totals+scores[i])
            return (float(np.quantile(a,.08))+.10*float(a.mean()),float(a.min()))
        ix=max(avail,key=rank);chosen.append(ix);totals+=scores[ix]
    return [bank[i] for i in chosen]


if __name__=='__main__':
    import sys
    host.one.ID,host.one.ZIP=ID,ZIP
    host.OUT,host.PAR=OUT,PAR
    host.one.main(joint=lambda d:host.solve(d,sys.modules[__name__]),only_inputs=True)
