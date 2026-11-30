"""Signed physical rows and certified original-input Gram matrices of the actual Ai source."""
import argparse, json, os, platform, sys, tempfile, threading
from fractions import Fraction as F
from importlib.metadata import version
from pathlib import Path

import fourfold_codazzi_r177_unit_disk_natural_reception as base

import fourfold_codazzi_sparse_physical_lag_reception as oldlag

TOP=base.TOP
OLD=TOP+"/notes/2026-11-30-unit-disk-natural-reception-inputs.json"
PARENT="cf0092f1c7d413a9ecc623979d2d0231761acf15"
OLD_SHA="84bb749ed2efa5a4bf585f0d87af0f107170b634ab4caee8cda8d2555d7bd762"
BASE_SHA="35e1d323ffe17faf1131a5ec8da08fc53e34ef4ad1094c8cc22f92945bc8da9e"
CUTOFFS = (24, 32, 40, 48, 64, 96)
GAINS = ("4.083652","4.039211","4.030121","4.028426","4.028063","4.028063")
DENOMS = (64,32,16)
RHO = (F(1,64),F(1,16),F(1,4),F(1),F(4),F(16),F(64))
TINY = 2.0**-760
GUARD = 2.0**-36
def upper(z):
    return z.upper().str(88)

def positive(x):
    import numpy as np
    y=np.asarray(x)
    base.require(np.isfinite(y).all() and (y>=0).all() and y.max(initial=0.)<2.0**100,"bounded nonnegative arithmetic")
    return np.nextafter(y*(1+GUARD)+TINY,np.inf)


def size(z):
    # Euclidean complex modulus is at most the sum of absolute components.
    import numpy as np
    return positive(np.abs(z.real)+np.abs(z.imag))


def disk(z,extra=0):
    import numpy as np
    from flint import acb,arb
    m=complex(float(z.real.mid()),float(z.imag.mid()))
    radius=float((abs(z-acb(m.real,m.imag))+arb(extra)).upper())
    return m,positive(radius).item()


def product(a,ar,b,br):
    m=a*b
    a0,b0=size(a),size(b)
    e=positive(ar*b0+a0*br+ar*br+GUARD*a0*b0)
    return m,e


def mm(a,ar,b,br):
    # All matrix products have length at most 2303, with bounded binary64 operands.
    import numpy as np
    base.require(a.shape[1]==b.shape[0] and a.shape[1]<=2303,"admitted contraction length")
    aa,bb=size(a),size(b)
    m=a@b
    er=positive(ar@positive(bb+br)+aa@br+GUARD*(aa@bb))
    base.require(np.isfinite(m).all(),"finite signed matrix multiplication")
    return m,er


def original(grid,g,clock):
    from flint import acb,arb
    import numpy as np
    J=list(range(97,1024));N=8192
    ids=[k for k in g if not g[k]<=arb(1)/max(DENOMS)]
    K=np.zeros((len(J),2*len(ids)),dtype=complex);E=np.zeros(K.shape)
    ej=[(arb(j)/64).exp() for j in J]
    for t,k in enumerate(ids):
        transform=acb.dft([acb(0,4*k*x).exp() for x in grid])
        alias=2*((-arb(N)+arb("1.026")*k)/64).exp()/(1-(-arb(N)/64).exp())
        for i,(j,e) in enumerate(zip(J,ej)):
            m,r=disk((transform[j]/N)*g[k],alias*e*g[k])
            K[i,t],K[i,len(ids)+t]=m,m.conjugate()
            E[i,t]=E[i,len(ids)+t]=r
        clock()
    masks={d:[i for i in range(2*len(ids)) if not g[ids[i%len(ids)]]<=arb(1)/d] for d in DENOMS}
    base.require([len(masks[d])//2 for d in DENOMS]==[37,15,8],"actual original exceptional domains")
    return ids,K,E,masks


def physical_rows(O,c,geom,levels):
    from flint import arb,acb
    import numpy as np
    J=np.arange(97,1024);col=np.arange(len(J));P=1151
    V=np.zeros((2*P+1,len(J)),dtype=complex);E=np.zeros(V.shape)
    mean,_=geom["chi"].separated_mean()
    base.require(mean.imag.contains(0),"the finite mean of the original real terminal phase")
    carriers={};coefs={}
    for sign in (1,-1):
        phase=[disk(acb(0,sign*4*int(j)*mean.real).exp()*(arb(4*int(j))**(arb(7)/6))/2) for j in J]
        carriers[sign]=(np.array([x for x,e in phase]),np.array([e for x,e in phase]))
        coefs[sign]=(np.zeros((257,len(J)),dtype=complex),np.zeros((257,len(J))))
    for lo,hi in levels:
        fields,_=O.T.rows(geom,c,lo,hi)
        for sign,values in zip((1,-1),fields):
            vs,es=coefs[sign]
            cent=[disk(values[0].coeff(h)) for h in range(-128,129)]
            vs[:,lo-97:hi-96]=np.array([x for x,e in cent])[:,None]
            es[:,lo-97:hi-96]=np.array([e for x,e in cent])[:,None]
    for sign in (1,-1):
        vals,ers=coefs[sign]; z,ze=carriers[sign]
        for h in range(-128,129):
            row=sign*J+h+P
            term,err=product(vals[h+128],ers[h+128],z,ze)
            old=V[row,col].copy()
            V[row,col]=old+term
            E[row,col]=positive(E[row,col]+err+GUARD*(size(old)+size(term)))
    V[P]=0;E[P]=0
    return V,E


def error_norm(e):
    import numpy as np
    if not e.size:return 0.
    hs=np.sqrt(positive(np.sum(positive(e*e))))
    sch=np.sqrt(positive(positive(np.sum(e,axis=1)).max()*positive(np.sum(e,axis=0)).max()))
    return positive(min(hs,sch)).item()


def gram(m,e,rows,w):
    import numpy as np
    a=m[rows];er=e[rows]
    scalar=w[rows,None]
    # Each weight is a positive upper dyadic; using it on a row only increases that weighted Hilbert norm.
    y,ye=product(a,er,scalar,np.zeros(scalar.shape))
    zero=np.zeros(y.shape)
    g,ge=mm(y.conj().T,zero.T,y,zero)
    return g,ge,error_norm(ye)


def eigen_upper(g,ge):
    import numpy as np
    n=g.shape[0];z=np.zeros(g.shape)
    # The eigenvectors only propose a change of coordinates. Its true lower singular value is verified.
    _,q=np.linalg.eigh((g+g.conj().T)*.5)
    orth,oe=mm(q.conj().T,z,q,z)
    defect=positive(size(orth-np.eye(n))+oe+GUARD*(size(orth)+1))
    eps=positive(np.sum(defect,axis=1)).max()
    base.require(eps<.01,"actual approximate change of basis is invertible")
    left,lr=mm(q.conj().T,z,g,ge);r,dr=mm(left,lr,q,z)
    bound=positive(np.sum(positive(size(r)+dr),axis=1)).max()
    return positive(np.sqrt(positive(bound/(1-eps)))).item()


def local(G,H,rho):
    import numpy as np
    # rho is dyadic, as are both exact normalized quadratic weights.
    a,b=float(1+rho),float(1+1/rho)
    x,xe,errx=G;y,ye,erry=H
    g=a*x+b*y
    e=positive(a*xe+b*ye+GUARD*(a*size(x)+b*size(y)))
    center=eigen_upper(g,e)
    err=positive(np.sqrt(positive(a*errx**2+b*erry**2))).item()
    return positive(center+err).item(),center,err


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("repo",type=Path);ap.add_argument("manifest",type=Path);ap.add_argument("manifest_sha")
    a=ap.parse_args();repo=a.repo.resolve()
    raw=a.manifest.read_bytes();cfg=json.loads(raw)
    base.require(base.sha(raw)==a.manifest_sha and base.sha(Path(__file__).read_bytes())==cfg["source_sha256"] and
        base.sha(Path(base.__file__).read_bytes())==BASE_SHA and base.sha(Path(oldlag.__file__).read_bytes())=="2d46ef0561d1efc608063889a894f9629fa398026c7e7c9371ff56c1e7cf12ee","entire new configuration and frozen admission/transport")
    base.require(os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public"
        and os.environ.get("GITHUB_RUN_ATTEMPT")=="1" and os.environ.get("GITHUB_ACTIONS")=="true","first original public entry")
    base.require(platform.python_version()=="3.12.14" and {k:version(k) for k in ("python-flint","numpy","scipy")}==
                 {"python-flint":"0.9.0","numpy":"2.3.5","scipy":"1.17.0"},"pinned directed runtime")
    event=os.environ["GITHUB_SHA"]
    own_path=Path(__file__).resolve().relative_to(repo).as_posix()
    manifest_path=a.manifest.resolve().relative_to(repo).as_posix()
    proof_path=TOP+"/notes/2026-11-30-signed-physical-row-gram.md"
    workflow=".github/workflows/visible-exact-signed-physical-row-gram.yml"
    tracked=[own_path,manifest_path,proof_path,workflow,base.SOURCE,Path(oldlag.__file__).resolve().relative_to(repo).as_posix(),
             TOP+"/results/R209-sparse-physical-lags-on-the-full-original-input.md",
             TOP+"/results/R211-three-original-input-windows-for-the-high-natural-bands.md",
             TOP+"/results/R199-lower-physical-cutoffs-in-the-negative-scalar-receiver.md",
             TOP+"/results/R203-unrestricted-projected-physical-pre-J-receiver.md"]
    base.require(cfg["source_path"]==own_path and base.sha((repo/proof_path).read_bytes())==cfg["contract_sha256"],
                 "complete entry source, definition, and actual executed manifest")
    entry_blobs={p:base.git(repo,"rev-parse",event+":"+p).decode().strip() for p in tracked}
    def pull():
        before=base.git(repo,"rev-parse","HEAD").decode().strip()
        h=base.pull(repo)
        actual={p:base.git(repo,"rev-parse",h+":"+p).decode().strip() for p in tracked}
        base.require(actual==entry_blobs,"event-matched complete science, inputs, contract, workflow and physical receipts")
        print("GRAM_ACTUAL_PULL_HEAD",before,h,json.dumps(actual,sort_keys=True),flush=True)
        return h
    head=pull()
    failed=[];wake=threading.Event()
    def govern():
        while not wake.wait(1500):
            try:pull()
            except BaseException as err:
                failed.append(str(err));wake.set();return
    threading.Thread(target=govern,daemon=True).start()
    def clock():
        base.require(not failed,"live repository rule check: "+" ".join(failed))
    folder=Path(tempfile.mkdtemp(prefix="signed-physical-row-gram-",dir=os.environ["RUNNER_TEMP"]))
    inputs=folder/"inputs";private=folder/"private";private.mkdir()
    aglw=base.read(repo,PARENT,TOP+"/notes/genuine_collar_laurent_ci/run-46146513475-1/whole-scientific-conclusion.json",{head})
    base.require(len(aglw)==1830 and base.sha(aglw)=="034c7d25da0149f16dd5270d4daf1a3a11c052976b2bc2e3427fdddf851ea260","authentic complete original GLW scalar receipt")
    ag=json.loads(aglw)
    base.require(ag["proved"] and ag["complete"] and ag["completed_subpieces"]==656 and ag["finite_inputs"]==[97,1048576]
        and ag["physical_output_zero_exactly_removed"] and ag["reference_columns"][0]=="terminal_Ai_only"
        and F(ag["full_completed_slab_integral_L1"][0])<F("2.936765"),"whole terminal Ai joint integral and original projected scalar")
    oldraw=base.read(repo,PARENT,OLD,{head});base.require(base.sha(oldraw)==OLD_SHA,"old immutable parent as admission only")
    m=json.loads(oldraw);base.stage(repo,inputs,m,head)
    own={s["role"]:s for s in m["files"]}
    cfc=base.load(inputs/own["cfc"]["path"],"_sparse_source_input")
    parent=cfc.completed_parent(inputs,m["DCP"])
    base.require(parent["actual"]["identity"]["run_id"]=="46124617641" and parent["actual"]["saved_record_count"]==18,"all18 original inputs")
    data=parent["owner"].admit_complete_inputs(parent["contents"],parent["specs"],parent["manifest"],parent["paths"])
    sys.path.insert(0,str(inputs/TOP/"scripts"))
    from flint import arb,ctx
    import numpy as np
    import fourfold_codazzi_collar_laurent_owner as O
    ctx.prec,ctx.cap=320,9
    grid,g=oldlag.carrier(data,private);clock()
    ids,K,Ke,masks=original(grid,g,clock)
    known={head,PARENT}
    c,arr,major,num,tail,outer,source_ids=O.receive(lambda co,p:base.read(repo,co,p,known))
    base.require(len(source_ids)==112 and O.DEGREE==128 and O.RAD==16,"entire genuine source input")
    lo_root,hi_root=map(F,O.ROOT);step=O.exact((hi_root-O.CUT)/16)
    levels=[x for x in O.bands() if x[1]<=1023]
    base.require([j for a,b in levels for j in range(a,b+1)]==list(range(97,1024)),"complete original shell cover")
    P=np.abs(np.arange(-1151,1152))
    ws=np.array([positive(float((arb(1+16*int(j)**2)**(-arb(1)/3)*arb(".0262")).upper())).item() for j in P])
    w=np.array([positive(float((arb(1+16*int(j)**2)**(-arb(5)/6)).upper())).item() for j in P])
    sinks={(m,d):arb(0) for m in CUTOFFS for d in DENOMS}
    errsum={(m,d):arb(0) for m in CUTOFFS for d in DENOMS}
    centsum={(m,d):arb(0) for m in CUTOFFS for d in DENOMS}
    cumulative=base.sha(b"");rowlist=[]
    for r in range(16):
        clock()
        rho=O.exact((lo_root-O.CUT)*F(r,16)).union(O.exact((hi_root-O.CUT)*F(r+1,16)))
        geom=O.T.geometry(arr,major,num,tail[O.WIDTH],outer,rho)
        V,E=physical_rows(O,c,geom,levels)
        M,er=mm(V,E,K,Ke);del V,E
        reports=[]
        for cut,gain in zip(CUTOFFS,GAINS):
            low=(P>0)&(P<cut);high=P>=cut
            gain_w=positive(w*float(arb(gain).upper())*(1+GUARD))
            for d in DENOMS:
                ix=masks[d];ms=M[:,ix];es=er[:,ix]
                G,H=gram(ms,es,low,ws),gram(ms,es,high,gain_w)
                estimates=[(local(G,H,q),q) for q in RHO]
                out,q=min(estimates,key=lambda t:t[0][0])
                key=cut,d
                sinks[key]=(sinks[key]+step*O.exact(F(out[0]))).upper()
                centsum[key]=(centsum[key]+step*O.exact(F(out[1]))).upper()
                errsum[key]=(errsum[key]+step*O.exact(F(out[2]))).upper()
                reports.append([cut,d,str(q),*[v.hex() for v in out]])
        rec=dict(index=r,native_count=len(ids),tests=reports)
        raw=base.encode(rec)
        cumulative=base.sha(cumulative.encode()+raw)
        rowlist.append(cumulative)
        print("SIGNED_PHYSICAL_ROW_GRAM_SLAB",len(raw),base.sha(raw),cumulative,raw.decode().rstrip(),flush=True)
    B=arb("2.936765")*arb("4.394308");w0=arb(388)**(-arb(1)/3)
    remainder=arb("0.000000003099335239487")
    fee=arb(".041542169460820")
    finals=[]
    for m in CUTOFFS:
        for d in DENOMS:
            cj=sinks[m,d]
            norm=B*w0*arb("1.013")/d
            danger=cj+remainder*arb("4.394308")*w0*arb("1.013")*arb(".573")
            finite=(arb("10.611")*(norm**2+danger**2).sqrt()+fee).upper()
            finals.append((finite,m,d))
    best,m,d=min(finals,key=lambda x:float(x[0]))
    high=arb("1.151452957")
    terminal=pull();clock()
    actual=dict(run=os.environ["GITHUB_RUN_ID"],event=event,head=head,terminal_head=terminal,source_sha256=cfg["source_sha256"],
        manifest_sha256=a.manifest_sha,complete=True,old_scientific_targets_repeated=0,old_full_source_norm_targets_repeated=0,
        signed_original_indices=ids,number_full_slabs=16,slab_chain=cumulative,all_tested_finite=[[m0,d0,upper(b0)] for b0,m0,d0 in finals],
        selected_cut=m,selected_denominator=d,integrated_gram_center_bound=upper(centsum[m,d]),integrated_gram_uncertainty_bound=upper(errsum[m,d]),
        integrated_gram_whole_bound=upper(sinks[m,d]),finite=upper(best),original_high_and_infinite="1.151452957",whole_local_bound=upper(best+high),
        local_below_5p5=bool(best+high<arb("5.5")),other_sources_and_infinite_graph_paid=False)
    compact=base.encode(actual)
    print("SIGNED_PHYSICAL_ROW_GRAM_ACTUAL",len(compact),base.sha(compact),compact.decode().rstrip(),flush=True)
    wake.set()


if __name__=="__main__":
    main()
