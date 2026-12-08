"""Physical lower comparisons with a signed field span and positive radial Schur tests."""
import argparse,json
from pathlib import Path
import numpy as np
from material_terminal_signed_subspace import TestColumns,digest
from material_terminal_moments import Bank
from material_terminal_envelope_inertia import sweep
from material_terminal_complete_dilation import read_midpoints
from material_terminal_load_budget import field_local,radial_file,prepare

class JointColumns(TestColumns):
    def radial_data(self,mid,paths,rd):
        self.mid=mid.reshape(-1,7,3)*1.125*(1+1e-10)
        tapes=[]
        for folder in paths:
            info=json.loads((folder/"zero.json").read_text());p=folder/"zero.bin"
            if digest(p)!=info["tapeSha"]:
                raise ValueError("different zero-test receipt")
            with p.open("rb") as f:
                if f.read(8)!=b"ZTEST001":raise ValueError("wrong zero-test format")
                tapes.append(np.fromfile(f,"<f8").reshape(-1,4))
        tape=np.concatenate(sorted(tapes,key=lambda a:a[0,0]))
        if not np.array_equal(tape[:,:2],rd[:,:2]) or np.min(tape[:,2:])<0:
            raise ValueError("different radial-test cover")
        self.s=1.125*(1+1e-10)*tape[:,2:]
        self.active=[0,0,0];self.maximumExcess=0.

    def add_local_radial(self,i,w,blocks):
        # The unaltered caller has already subtracted the full H_i.
        k=np.searchsorted(self.end,i,side="right");start=0 if not k else self.end[k-1]
        q=np.concatenate((self.val[i:i+2],self.groups[k][i-start]))[:,:,[1,3]]
        mid=q.copy();mid[0]=(q[0]+q[1])*.5;mid[1]=(q[1]-q[0])*.5
        d=np.array([w*(b0+self.j2*(b2+self.j2*b4)) for b0,b2,b4 in self.mid[i]])
        z=d[:,:,None]*mid
        raw=z.copy();raw[0]=(z[0]-z[1])*.5;raw[1]=(z[0]+z[1])*.5
        g=mid.reshape(-1,2).T@z.reshape(-1,2)
        sel=np.where(np.diag(g)>1e-70)[0]
        if len(sel):
            ratio=self.s[i,sel]/np.diag(g)[sel]
            if len(sel)==2 and (abs(g[0,1])>.985*np.sqrt(g[0,0]*g[1,1]) or max(ratio)>.12):
                sel=np.array([sel[np.argmin(ratio)]])
            if len(sel)==1 and self.s[i,sel[0]]>.12*g[sel[0],sel[0]]:sel=[]
        self.active[len(sel)]+=1
        if not len(sel):return
        # Replacing a selected positive Gram by its two diagonal bounds
        # costs a factor two on a pair and one on a single trace.
        g=g[np.ix_(sel,sel)]
        norm=np.sqrt(np.diag(g));gs=g/(norm[:,None]*norm[None,:])
        s=len(sel)*self.s[i,sel]/(norm*norm)
        excess=min(.25,max(.005,np.sqrt(max(s)/max(.01,np.linalg.eigvalsh(gs)[0]))))
        self.maximumExcess=max(excess,self.maximumExcess)
        h=excess*gs+np.diag(s)
        rows=raw[:,:,sel]/norm
        chol=np.linalg.cholesky(h)
        proj=np.linalg.solve(chol,rows.reshape(-1,len(sel)).T).T.reshape(rows.shape)
        # c=1+excess. The rank addition is c(c-1) HQ[(c-1)G+S]^-1Q*H.
        # Midpoint/half jump are first transformed back to left/right height.
        n=np.arange(len(w))
        a,b=(d[0]+d[1])*.25,(d[0]-d[1])*.25
        for m in range(7):
            blocks[m][m][n,n]-=excess*(a if m<2 else d[m])
            for t in range(m,7):
                blocks[m][t]+=excess*(1+excess)*(proj[m]@proj[t].T)
        blocks[0][1][n,n]-=excess*b


def main(o):
    if not o.scale>1:raise ValueError("invalid comparison multiplier")
    if digest(o.clock)!="f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d":
        raise ValueError("wrong signed source clock")
    bank=Bank(o.bank,o.clock,o.head,None,o.low_border,o.high_border)
    table=field_local(o.local);rd=radial_file(o.radial);mid=read_midpoints(o.midpoint,rd)
    aux,weak,_=prepare(bank,table,rd)
    floors=np.array([1e-10,1e-10,1e-9])
    # These binary64 triples are the chosen diagonal field majorant K. The
    # closed original fee equals (aux-floors)/1.05 up to the roundoff of
    # computing auxiliary prices. Absolute subtrahend padding covers
    # cancellation even on near-zero fee cells.
    field=(aux-floors+1e-21)/1.05*(1+1e-9)
    if np.min(field)<=0:raise ValueError("nonpositive field allowance")
    margin=3e-10;mu=1e-9
    aux=(field*1.05+floors+mu+margin)*(1+1e-9)
    # The separately certified cubic source prices, total complement
    # charges and northern trace are the same as in the sharp-load proof.
    # The independent 1.2e-6 volume column costs its square divided by mu.
    old=np.array([.00010872881,3.4938e-7,3e-10,3e-10])
    budget=old.copy();budget[0]+=2*(1.2e-6)**2*(1/mu-1/1e-7)*(1+1e-11)
    z=JointColumns(rd,o.trace,o.inside,field,o.scale)
    z.radial_data(mid,o.zero,rd)
    correction=mid.reshape(-1,7,3)*1.125*(1+1e-10)
    nodes=np.r_[rd[:,0],rd[-1,1]];caps=np.array([.00009,.000025])
    r=sweep(bank,lambda l,h:table(l,h)[:4],o.which,(nodes,aux,correction),caps,
            midpoint_jump=True,signed_subspace=z)
    r.update(testGram=z.G.tolist(),order="eta, kappa, eight KQ, center, amplitude",
             activeRadial=z.active,maximumExcess=z.maximumExcess,scale=o.scale,extraEtaYoungEnergy=mu,borderAllowance=budget.tolist(),
             status="floating unupdated scalar field and complete signed-column factors")
    o.out.write_text(json.dumps(r)+"\n")
    print(json.dumps(r),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("clock","head","local","radial","out","trace"):p.add_argument("--"+k,type=Path,required=True)
    for k in ("bank","low-border","high-border","midpoint","inside","zero"):
        p.add_argument("--"+k,type=Path,required=True,action="append")
    p.add_argument("--scale",type=float,required=True)
    p.add_argument("--which",type=int,choices=(-1,1),required=True)
    main(p.parse_args())
