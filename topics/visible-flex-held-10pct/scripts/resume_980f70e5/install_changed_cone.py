"""Take the whole exact outer keep cone, re-evaluate its physical material jets, and move the adjoining numerical shoulder onto those data."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
from arc_port_jet import sha,project,multiply
from shared_ruling_response import raw_port
from smallcut_c2_representative import SharedJetQuintic
from true_profile import TrueTurns,v

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('initial','shoulder','cone','raw','field','fixed','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--inside-widths',default='.42,.04,.006');p.add_argument('--edge-width',type=float,default=.06)
    p.add_argument('--m',type=int,default=768);a=p.parse_args()
    cert=json.loads(a.cone.read_bytes()); raw=json.loads(a.raw.read_bytes());assert cert['changed_raw']==sha(a.raw) and cert['physical_profile']==sha(a.fixed) and raw['source_shoulder_sha256']==sha(a.initial) and raw['source_field_sha256']==sha(a.field)
    with np.load(a.shoulder) as z:data={k:z[k] for k in z.files}
    with np.load(a.field) as z:R=z['R'].item();W=z['W'].item()
    port,_,_=raw_port(raw,4096);assert port.R==R and port.E==1+W*W; widths=[float(x) for x in a.inside_widths.split(',')];assert len(widths)==3 and min(widths)>0
    prof=TrueTurns(json.loads(a.fixed.read_bytes()),data)
    oldk=data['knots'];end=oldk[-1];warp=data['chart_warp'].item();h0=float(prof.pieces[-1]['start'].mid)
    seam=brentq(lambda s:float(prof.coordinate(v(s))[0].mid)-h0,end-.7,end,xtol=5e-15)
    physical_break=seam
    # Choose a true existing node strictly inside the constant-slope interval.
    seam=float(oldk[np.searchsorted(oldk,seam+1e-12)])
    assert float(prof.coordinate(v(seam))[0].a)>h0+5e-14
    starts=[float(oldk[np.argmin(abs(oldk-(seam-w)))]) for w in widths]
    last=float(oldk[np.argmin(abs(oldk-(end-a.edge_width)))])
    k=oldk.copy()
    oldloc=np.searchsorted(k,oldk)
    for name in ('jets','radius_jets'):
        old=data[name];rep=SharedJetQuintic(oldk,old);new=np.stack([rep(k,i) for i in range(3)]);new[:,:,oldloc]=old;data[name]=new
    knots=data['jets'];data['knots']=k
    psi=np.arange(a.m)*2*np.pi/a.m;E=1+W*W;sig=-1/np.sqrt(E)
    od,ev=data['odd'],data['even'];assert a.m>2*max(od[-1],ev[-1])
    def cone(s):
        ell,hp,hpp=[float(x.mid) for x in prof.coordinate(v(s))]
        r=float(prof.pieces[-1]['radius'].mid)+sig*(ell-h0)
        if s==end:r=R
        z=np.clip(4*s/end-3,0.,1.);eg=warp*(1-z**3*(10-15*z+6*z*z));ep=-120*warp*z*z*(1-z)**2/end;epp=-960*warp*z*(1-z)*(1-2*z)/end**2
        phi=psi-.5*eg*np.sin(2*psi);ps=-.5*ep*np.sin(2*psi);pss=-.5*epp*np.sin(2*psi)
        Y,A,T,n,m,b=port.at(r,phi);P=m*m/b
        ys=hp*A+multiply(ps,r*T)
        yss=hpp*A+hp*hp*multiply(P,n)+multiply(2*hp*ps,sig*T+multiply(r*m,n))+multiply(ps*ps,-r*sig*A+multiply(r*r*b,n))+multiply(pss,r*T)
        return np.stack([project(x,od,ev) for x in (Y,ys,yss)])
    jj=np.searchsorted(k,seam);common=cone(seam);dr=common-knots[:,:,jj];terminal=knots[:,:,-1].copy()
    zeros=np.zeros_like(dr);lifts=[]
    for b,left in enumerate(starts):
        endjets=zeros.copy();endjets[b]=dr[b];lifts.append(BPoly.from_derivatives([left,seam],[zeros,endjets]))
    lift2=BPoly.from_derivatives([last,end],[zeros,terminal-cone(end)])
    for j,s in enumerate(k):
        if s<min(starts):continue
        if s<seam:
            for left,f in zip(starts,lifts):
                if s>=left:
                    for q in range(3):knots[q,:,j]+=f(s,q)
        elif s>=seam:
            knots[:,:,j]=cone(s)
            if s>last:
                for q in range(3):knots[q,:,j]+=lift2(s,q)
    knots[:,:,-1]=terminal
    out=a.out.with_suffix('.npz');np.savez_compressed(out,**data)
    rec=json.loads(a.shoulder.with_suffix('.json').read_bytes());assert rec['arrays']==sha(a.shoulder)
    rec.update(source=sha(Path(__file__)),parent=sha(a.shoulder),arrays=sha(out),cone_sha=sha(a.cone),fixed_target=sha(a.fixed),field=sha(a.field),
               inner_end=seam,physical_break_estimate=physical_break,inner_widths=[seam-z for z in starts],changed_raw=sha(a.raw),rim_width=a.edge_width,quadrature=a.m,knots_count=len(k),
               inner_edge_correction_max=np.max(abs(dr),axis=1).tolist(),scope='Real finite two-sided conical replacement in the original material coordinates; the same terminal finite ring is clamped and the global metric must be reevaluated.')
    a.out.write_text(json.dumps(rec,indent=2)+'\n');print(rec['arrays'],len(k),rec['inner_edge_correction_max'])
if __name__=='__main__':main()
