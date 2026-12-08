"""Integrate the matched field remainder and transfer the two nonlinear radial tests."""
import argparse
import bisect
import hashlib
import json
import mmap
import struct
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from material_terminal_wave_energy import meridian_forms, table, digest
from material_terminal_load_budget import radial_file

def checked_table(path, expected):
    if digest(path)!=expected:raise ValueError("different physical radius table")
    return table(path)

def bank_headers(root):
    tape=[]
    for part in range(24):
        folder=root/f"material-eight-shard-{part}-47927124421"
        path=folder/"rows.bin"
        expected=next(s.split()[0] for s in (folder/"hashes.txt").read_text().splitlines()
                      if s.split()[-1].lstrip("*./")=="rows.bin")
        if digest(path)!=expected:raise ValueError("changed common coefficient bank")
        with path.open("rb") as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as buf:
            if buf[:10]!=b"MTERM001\x08\x04":raise ValueError("invalid eight-field tape")
            pos=10
            while pos<len(buf):
                row=struct.unpack_from("<10d",buf,pos);pos+=80
                if not row[0]<row[1] or not all(np.isfinite(z) and z>=0 for z in row[2:]):
                    raise ValueError("invalid common-cell prices")
                tape.append(row[:6])
                for _ in range(32):
                    k=struct.unpack_from("<H",buf,pos)[0]
                    if k>709:raise ValueError("invalid bandwidth")
                    pos+=2+8*k
            if pos!=len(buf):raise ValueError("truncated coefficient bank")
    tape.sort()
    if len(tape)!=9659 or any(a[1]!=b[0] for a,b in zip(tape,tape[1:])):raise ValueError("bank cover")
    return np.array(tape)

def run(o):
    base=checked_table(o.old,"eb2144198e18b67149e8bc52e410aaf0a75a6e78c39e7145d53ba30f1aeb7fa0")
    new=checked_table(o.new,"e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848")
    rem=checked_table(o.remainder,"fda0dffbb6aed649eb169c19d2d76ae15c5e665dfeb259686325cc6b629f6183")
    bank=bank_headers(o.bank);rd=radial_file(o.radial)
    nd=o.trace/"nodes.npy";ph=o.trace/"values.npy"
    if digest(nd)!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff" or digest(ph)!="7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad":raise ValueError("different trace meridians")
    nodes=np.load(nd);height=np.load(ph,mmap_mode="r")
    if not np.array_equal(nodes,np.r_[rd[:,0],rd[-1,1]]) or (bank[0,0],bank[-1,1])!=(nodes[0],nodes[-1]):raise ValueError("different clocks")
    terms=np.zeros((3,4));zsum=np.zeros(2);max_shift=0.;previous=0;new_tests=[]
    for g in range(8):
        folder=o.inside/f"real-meridian-trial-interiors-{g}-47962796091"
        saved=json.loads((folder/"summary.json").read_text())
        wave=folder/"interiors.npy"
        if digest(wave)!=saved["interiorSha256"]:raise ValueError("different interior wave")
        interior=np.load(wave,mmap_mode="r");a=saved["first"];b=saved["end"]
        path=o.zero/f"meridian-zero-wave-pair-{g}-47980470665"/"zero.bin"
        receipt=json.loads(path.with_suffix(".json").read_text())
        if digest(path)!=receipt["tapeSha"]:raise ValueError("different radial test")
        with path.open("rb") as f:
            if f.read(8)!=b"ZTEST001":raise ValueError("radial test header")
            oldtest=np.fromfile(f,"<f8").reshape(-1,4)
        if a!=previous or not np.array_equal(oldtest[:,:2],rd[a:b,:2]):raise ValueError("noncontiguous radial tests")
        for i in range(a,b):
            l,r=nodes[i:i+2];h=Ball(r)-l;L=float(h.mag())*(1+1e-13)/11
            old=base(l,r)[:4];now=new(l,r)[:4]
            difference=np.maximum(0.,now-old)*(1+1e-12)+1e-130
            # For positivity compare the two physical states directly.
            shift=old+now
            zz=shift[0]+2*1062*L*shift[1]+(1062*L)**2*shift[2]+L**2*shift[3]
            max_shift=max(max_shift,zz*(1+1e-12)+1e-130)
            field=np.concatenate((height[i:i+2],interior[i-a]))[:,:,[1,3]]
            en=np.sqrt(np.array(meridian_forms(field,h)))*(1+1e-13)+1e-128
            td,ta,tv=en
            d,m,c,v=difference
            inc=d*td+m*ta+L*(1062*(m*td+c*ta)+v*tv)
            test=(np.sqrt(oldtest[i-a,2:])+(1+1e-10)*inc/np.sqrt(.0998))**2*(1+1e-11)+1e-148
            new_tests.append([l,r,*test])
            zsum=(zsum+test)*(1+1e-14)+1e-149
            begin=bisect.bisect_right(bank[:,1],l);end=bisect.bisect_left(bank[:,0],r)
            if begin>=end:raise ValueError("missing coefficient panel")
            cost=rem(l,r)[:4]+np.max(bank[begin:end,2:6],axis=0)
            for k,(u,w) in enumerate(((0,0),(0,1),(1,1))):
                features=np.array([td[u]*td[w],td[u]*ta[w]+ta[u]*td[w],ta[u]*ta[w],tv[u]*tv[w]])
                terms[k]=(terms[k]+features*cost)*(1+1e-13)+1e-145
        previous=b
    if previous!=len(rd):raise ValueError("incomplete material tube")
    # The original common comparison had a .09990270 strict positive margin.
    gap=.09990270-max_shift-1e-12
    if gap<=.0998:raise ArithmeticError(f"new denominator {gap} needs a separate positive comparison")
    o.output.write_bytes(b"ZTEST001"+np.asarray(new_tests,dtype="<f8").tobytes())
    result=dict(cells=len(rd),originalMinimumRetained=.09990270,positiveGapLower=gap,
      maximumZeroCoefficientChange=max_shift,zeroTestSquaredUpper=(zsum*(1+1e-11)).tolist(),
      signedRemainderAndCompressionUpper=(np.sum(terms,axis=1)*(1+1e-11)).tolist(),
      contributions=terms.tolist(),tapeSha256=digest(o.output),meridianPairs=[[1,1],[1,3],[3,3]])
    print(json.dumps(result),flush=True)
    o.output.with_suffix(".json").write_text(json.dumps(result)+"\n")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("old","new","remainder","radial","bank","trace","inside","zero","output"):
        p.add_argument("--"+name,type=Path,required=True)
    run(p.parse_args())
