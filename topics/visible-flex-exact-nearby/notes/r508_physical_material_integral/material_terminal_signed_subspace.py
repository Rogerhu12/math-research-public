"""Rank-test columns on the complete P6 material space (numerical counting factors)."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from material_terminal_moments import Bank
from material_terminal_envelope_inertia import sweep
from material_terminal_complete_dilation import read_midpoints
from material_terminal_load_budget import field_local,radial_file,prepare
from material_terminal_small_interiors import masses


def digest(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


class TestColumns:
    def __init__(self,rd,raw,paths,field_price,c):
        self.cols=8;self.c=c;self.base=field_price
        nodes=raw/"nodes.npy";val=raw/"values.npy"
        if digest(nodes)!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff" or digest(val)!="7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad":
            raise ValueError("different reference trace")
        if not np.array_equal(np.load(nodes),np.r_[rd[:,0],rd[-1,1]]):
            raise ValueError("different full radial clock")
        self.val=np.load(val,mmap_mode="r");self.groups=[];self.end=[]
        hashes=["21c7061eeb499b05e27398f5ae2251f95f035d70718b7196d305b93676003cf6","7f23e9a83c9115e425c6d9871d9e193a14b82bfa967eaf74fd84f0e5239032a3","8cdcff0e0bd799de28c018996f87c584abdbd222c97246e2b0acf745d85af842","afacbad32e67d04456d6f9d9bfb3ecff099aa6f39cfd830dc7113e573d83fb6e","f205be6209691054933c4b6c59c4dba12dd03d014641ff7bfa242c5831b60c4e","8af432feee43807b772d99060daf1544f1e51dad3913c4e08e4e3e4bce3249cc","49cb08d85356d318122ed425f25aa00b4a50727b4a936b48d7e1a60265a85a4c","e9d897dbfa50d762ad07dc9bca0a7ad25cb27784ec7797421ae6fc1fcb728554"]
        parts=sorted([(json.loads((p/"summary.json").read_text()),p) for p in paths],key=lambda x:x[0]["first"])
        if len(parts)!=8:raise ValueError("incomplete interior frames")
        for k,(v,p) in enumerate(parts):
            f=p/"interiors.npy"
            if digest(f)!=hashes[k] or v["first"]!=(0 if k==0 else self.end[-1]):
                raise ValueError("wrong interior set")
            self.end.append(v["end"]);self.groups.append(np.load(f,mmap_mode="r"))
        if self.end[-1]!=len(rd):raise ValueError("incomplete interior cover")
        self.mv,self.md=masses();self.j2=(3*np.arange(355))**2
        self.G=np.zeros((self.cols,self.cols))

    def adjust(self,i,radial,angular,potential):
        return np.array([radial,angular,potential])+(self.c-1)*self.base[i]

    def local_sources(self,i,h,w):
        k=np.searchsorted(self.end,i,side="right");start=0 if not k else self.end[k-1]
        u=np.concatenate((self.val[i:i+2],self.groups[k][i-start]))
        d,a,p=self.base[i]
        x=u.reshape(7,-1)
        row=(self.md@x).reshape(u.shape)*(d/h*w)[None,:,None]
        row+=(self.mv@x).reshape(u.shape)*((p+a*self.j2)*w*h)[None,:,None]
        self.G+=u.reshape(-1,self.cols).T@row.reshape(-1,self.cols)
        return row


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
    z=TestColumns(rd,o.trace,o.inside,field,o.scale)
    correction=mid.reshape(-1,7,3)*1.125*(1+1e-10)
    nodes=np.r_[rd[:,0],rd[-1,1]];caps=np.array([.00009,.000025])
    r=sweep(bank,lambda l,h:table(l,h)[:4],o.which,(nodes,aux,correction),caps,
            midpoint_jump=True,signed_subspace=z)
    r.update(testGram=z.G.tolist(),order="eta, kappa, eight KQ, center, amplitude",
             scale=o.scale,extraEtaYoungEnergy=mu,borderAllowance=budget.tolist(),
             status="floating unupdated scalar field and complete signed-column factors")
    o.out.write_text(json.dumps(r)+"\n")
    print(json.dumps(r),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("clock","head","local","radial","out","trace"):p.add_argument("--"+k,type=Path,required=True)
    for k in ("bank","low-border","high-border","midpoint","inside"):
        p.add_argument("--"+k,type=Path,required=True,action="append")
    p.add_argument("--scale",type=float,required=True)
    p.add_argument("--which",type=int,choices=(-1,1),required=True)
    main(p.parse_args())
