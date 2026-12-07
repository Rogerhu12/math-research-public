"""Construct both ordered scalar Schur forms on the original meridian nodes with one quadratic jet per cell."""
import json
import math
import os
from pathlib import Path
import runpy
import sys
import tempfile

here=Path(__file__).resolve().parent
prefix="2026-12-07-e68bc6c3-"
base=runpy.run_path(str(here/(prefix+"R575-intermediate-local-inertia.py")))
edit=base["edit"]

def insert(src):
    src=edit(src,"    for st in range(0,nt,16):","""    fees=np.array(json.loads((d/'r571-local.json').read_text()))
    side=int(__import__('os').environ['MATERIAL_COMPARISON'])
    actual_sign=-side
    for st in range(0,nt,16):""")
    src=edit(src,"        H=b.plus(G,V); St=b.transpose(S)","""        H=b.plus(G,V); St=b.transpose(S)
        diag=b.plain(np.diag(nu)[None,:,:])
        rad,ang,pot=[b.plain(z[:,None,None]) for z in fees[cell].T]
        D=b.plus(D,b.times(diag,rad),actual_sign)
        H=b.plus(H,b.times(diag,b.plus(pot,b.scale(ang,(9*j*j)[None,None,:]))),actual_sign)
        s=b.plus(b.scale(a,2.),b.plain(1.),-1)
        phi=b.times(b.scale(b.extend(width(mr-ml)),.25),b.plus(b.times(s,s),b.plain(1.),-1))
        Pbase=cat([b.plus(D,b.times(t,S)),S])
        Qbase=cat([b.plus(St,b.times(t,H)),H])
        Pb=b.plus(b.times(s,D),b.times(phi,S))
        Qb=b.plus(b.times(s,St),b.times(phi,H))
        coupling=b.plus(b.times(s,Pbase),b.times(phi,Qbase))
        stiffness=b.plus(b.times(s,Pb),b.times(phi,Qb))""")
    src=edit(src,"        def blocks(uu,uv,vv):","""        gc,ge=moments(coupling)
        bc,be=moments(stiffness)
        # Any chosen matrix gives a valid lift. Its dyadic entries are frozen.
        trial=-np.linalg.solve(bc,gc)
        if not np.all(np.isfinite(trial)):raise ValueError("non-finite bubble trial")
        tm=b.Ball([trial],np.zeros_like(trial))
        cm=b.Ball([gc],ge);bm=b.Ball([bc],be)
        update=b.plus(b.mm(b.transpose(cm),tm),b.mm(b.transpose(tm),b.plus(cm,b.mm(bm,tm))))
        for k,aa,bb in [(0,slice(0,e),slice(0,e)),(1,slice(0,e),slice(e,2*e)),(2,slice(e,2*e),slice(e,2*e))]:
            old=centers[k]
            center=update.c[0][:,aa,bb]
            centers[k]=old+center
            errors[k]=errors[k]+update.e[:,aa,bb]+FEE*(np.abs(old)+np.abs(center)+TINY)
        def blocks(uu,uv,vv):""")
    src=edit(src,"        P=cat([b.plus(D,b.times(t,S)),S,pe,b.scale(kw,0.)])\n        Q=cat([b.plus(St,b.times(t,H)),H,qe,kw])",
    """        tf=b.plain(trial[idx])
        P=cat([b.plus(Pbase,b.mm(Pb,tf)),pe,b.scale(kw,0.)])
        Q=cat([b.plus(Qbase,b.mm(Qb,tf)),qe,kw])""")
    return src

def make_envelopes(area,m,do):
    # generate the exact same model adapters; only the compared scalar forms and their lifts differ.
    fees=json.loads((area/'r571-local.json').read_text())
    if max(kr+(ka*9*m*m+kv)/4549.86**2 for kr,ka,kv in fees)>=.00012799:
        raise ValueError("ordered zero-node lower bound exhausted")
    saved=base["moments"].__globals__["run_source"]
    def payload(s,suffix,cmd,args):
        s=insert(s)
        saved(s,suffix,cmd,args)
    base["moments"].__globals__["run_source"]=payload
    try:
        for sign,name in [(-1,"lo"),(1,"hi")]:
            os.environ['MATERIAL_COMPARISON']=str(sign)
            base["moments"](area,m,do)
            (area/'certified-moments.bin').replace(area/('comparison-'+name+'.bin'))
            (area/'moment-inertia.json').replace(area/('comparison-'+name+'.json'))
    finally:base["moments"].__globals__["run_source"]=saved

def paired_assembly(source,side):
    if "const local=JSON.parse" not in source:return source
    k=source.index('const [kr,ka,kv]=local[c]')
    l=source.index('for(let i=0;i<e;i++){',k)
    source=source[:k]+source[l:]
    k=source.index('const val0=add(mul(ka,')
    l=source.index('if(sg<0)',k)
    source=source[:k]+"""const dir=mul(di,bound?add(direct[i],bubble[i]):direct[i]),val=quarter(mul(vi,bound?add(direct[e+i],bubble[e+i]):direct[e+i]));
     dd=add(dir,val);dc=sub(val,dir);"""+source[l:]
    source=edit(source,"'certified-moments.bin'",repr("comparison-"+side+".bin"))
    source=edit(source,"{output(name,b.a);output(name+'e',b.error);}","{if(name!="+repr('lo' if side=='hi' else 'hi')+"){output(name,b.a);output(name+'e',b.error);}}")
    return source

if __name__=='__main__':
    area=Path(sys.argv[1]).resolve();m=int(sys.argv[2]);q=1/4549.86
    d0=math.floor((.1004-2*.437*math.sqrt(.1004)*3*m*q-16.4*(3*m*q)**2-39*q*q-1e-10)*1e7)/1e7
    lower=math.floor((d0-.000128*(1+(1+9*m*m)*q*q)-1e-10)*1e7)/1e7
    meta=json.loads((area/'matched-intermediate-counts.json').read_text())['moments']
    (area/'moment-inertia.json').write_text(json.dumps(meta))
    retained=(area/'moment-inertia.json').read_text()
    normal=base["inertia"].__globals__["run_source"]
    def wrapper(s,suffix,cmd,args):
        if suffix=='.py' and 'local_boxes()' in s:
            module="runpy.run_path("+repr(str(Path(__file__).resolve()))+")"
            hook="import runpy\ncomp="+module+"\n"
            s=edit(s,"local_boxes()\nassemble()",hook+"local_boxes()\ncomp['make_envelopes'](area,"+str(m)+","+repr(lower)+")\n(area/'moment-inertia.json').write_text("+repr(retained)+")\norig_execute=execute\nfor side in ['lo','hi']:\n    execute=lambda text:orig_execute(comp['paired_assembly'](text,side))\n    assemble()\n")
            token="with tempfile.NamedTemporaryFile(suffix='.cpp',mode='w') as p:"
            audit=str(here/(prefix+"R575-weighted-arrow-audit.py"))
            s=edit(s,token,"cpp=runpy.run_path("+repr(audit)+")['edit_cpp'](cpp)\n"+token)
            a=s.index('results=[]\nfor units,young in ');b=s.index(':\n    r=subprocess.run',a)
            pairs=[(8,20),(18,20),(35,20),(70,20),(125,20),(182,19),(265,19),(380,19),
                   (5,22),(12,22),(25,21),(2,21),(4,19),(75,19),(145,18),(260,18)]
            s=s[:a]+"results=[]\nfor units,young in "+repr(pairs)+s[b:]
        normal(s,suffix,cmd,args)
    base["inertia"].__globals__["run_source"]=wrapper
    base["inertia"](area,m,d0)
