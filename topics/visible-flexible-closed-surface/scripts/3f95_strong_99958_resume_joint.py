"""Recover just the accepted 3/4 joint LP trial of run 46305576317."""
import hashlib
from pathlib import Path
from types import SimpleNamespace
import numpy as np

S=Path(__file__).resolve().parent
OLD="39900a103b564fad4c4ccb60c956cf1b996bcfbd6e9bac831d07fdace352151c"
D1="d1a26f4b595798590327ae7218c1f29bff965d80f2bc7ed17631dc7488297b90"
F8="f8343af37d7f06d93abc1cd79de263a1a2ba47d225f155ae220bb6f9d6974c23"
W96="4fc52b2f4a92dedddfa19cf98fc9f67673baa91afab3e67875cf4967aebb31e7"

def sha(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()

def recover(inputs,out):
    if sha(inputs[-1])!=W96:raise ValueError("Actual W96 prerequisite differs")
    source=S/"3f95_strong_99958_joint_schur.py"
    if sha(source)!=OLD:raise ValueError("Historical joint implementation differs")
    p=out.with_suffix(".physical.npz");c=out.with_suffix(".chart.npz")
    if p.exists() and c.exists() and sha(p)==D1 and sha(c)==F8:return p,c
    # Execute the literal historic setup and selected joint search. Both were
    # independent of the preceding chart-only search and its weighted LS audit.
    text=source.read_text();start=text.index('    for mode in ("chart","joint"):')
    body=text[:start]+'''    mode="joint"
    x,pk=exch.search(sets,mode,base,nc,sp,mo,np.zeros(nd),say)
    x=.75*x
    C=x[:nc].reshape(sp-1,ch)
    WC=W+np.tensordot(x[nc:],ds,axes=1)
    p=o.out.with_suffix(".physical.npz")
    with p.open("xb") as f:np.savez_compressed(f,overlapC=WC,window=rg,modes=M,seedSHA=ids[3],frozenSHA=ids[2],previousSHA=ids[4],effectiveMouthSHA=tag,sourceSHA=st.digest(Path(__file__)),previousOverlaySHA=ids[5])
    c=o.out.with_suffix(".chart.npz")
    with c.open("xb") as f:np.savez_compressed(f,C=C,cap=cap,L=L,spans=sp,modes=mo,physicalSHA=st.digest(p),frozenSHA=ids[2],sourceSHA=st.digest(Path(__file__)))
    say("recovered-selected-joint",physical=st.digest(p),chart=st.digest(c),lp_peak=pk,alpha=.75)
'''
    env={"__file__":str(source),"__name__":"_recover_selected_joint"}
    exec(compile(body,str(source),"exec"),env)
    opt=SimpleNamespace(**dict(zip(("collar","port","frozen","seed","core","overlay"),inputs)),out=out,spans=20,modes=16,exchange=True)
    env["run"](opt)
    if (sha(p),sha(c))!=(D1,F8):raise ArithmeticError(("Actual selected joint identities differ",sha(p),sha(c)))
    return p,c
