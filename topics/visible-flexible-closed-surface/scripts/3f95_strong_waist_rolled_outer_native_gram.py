"""Finish unmarked outer-wall rows using signed Rayleigh Bernstein norming in true angle."""
from fractions import Fraction as Q
from pathlib import Path
import argparse,hashlib,importlib.util,json
import numpy as np

def load(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
X=load('3f95_strong_waist_rolled_child_gram')
M,B,I=X.M,X.B,X.M.I

def exact_nodes(n,ks):
    j=np.arange(n)
    def trig(k,co):
        return M.E.trig(n,j,int(k),co,False)
    c0=[trig(k,True) for k in ks];s0=[trig(k,False) for k in ks]
    one=I(np.ones(n));zero=I(np.zeros(n))
    phi0=B.T.stack([one]+c0+s0)
    phi1=B.T.stack([zero]+[-s*int(k) for s,k in zip(s0,ks)]+[c*int(k) for c,k in zip(c0,ks)])
    return trig(1,True),trig(1,False),trig(3,True),trig(3,False),(phi0,phi1)

def finish(seed,archive,prior,nangles,narc,split):
    old=json.loads(Path(prior).read_text())
    ident=old['identity']
    expected=[X.digest(z.__file__) for z in (M,B,B.T,M.T,M.E,M.B,M.S)]+[X.digest(X.__file__)]
    if not (ident['sources']==expected and X.digest(seed)==M.E.expected==ident['seed'] and X.digest(archive)==ident['archive']):raise ValueError('source or archive identity')
    with np.load(archive,allow_pickle=False) as d:
        c=d['c'];ks=d['ks'];n=int(d['spans'])
        assert str(d['target'])=='R395-original-angular-mean-and-original-inner-marks' and str(d['physics'])==M.E.expected
        assert str(d['radial'])=='clamped-two-bands' and int(d['equator_multiplicity'])==3
    assert np.array_equal(ks,np.arange(1,len(ks)+1)) and c.dtype==np.float64 and np.isfinite(c).all() and hashlib.sha256(c.tobytes()).hexdigest()==ident['field']
    assert nangles%6==0 and split>=1 and narc>0
    rows=[(Q(a),Q(b)) for k,a,b in old['unresolved'] if k=='outer']
    assert len(rows)==len(old['unresolved'])
    assert Q(old['paid_width'])+sum((b-a for a,b in rows),Q(0))==Q(old['total_width'])
    parent_digest=X.digest(prior)
    if 'norming_source' in old and old['norming_source']!=X.digest(__file__):raise ValueError('changed finishing proof')
    field=B.Band(c.reshape(2,n+1,2*len(ks)+1,3)[0],n,ks,B.NativeArc(True,narc))
    co,sn,ct,st,phi=exact_nodes(nangles,ks)
    degree=2*max(3,1+int(ks[-1]))
    den=1-(M.E.PI*degree/nangles).square()/2
    assert den.l>.9
    root=M.S.F.Bound();bad=[];peak=0.;paid=old['accepted_upper'];threshold=old['threshold']
    maxrow=None
    for l,r in rows:
        for sj in range(split):
            a=l+(r-l)*Q(sj,split);b=l+(r-l)*Q(sj+1,split)
            p,native=M.T.radial_root([(a,b)],'outer',root,b<=M.S.d)
            assert a>=Q(21,100) and native[0].l>M.rat(M.T.outside).h
            assert all(not (a<k<b) for k in (Q(706,1000),Q(906,1000)))
            rho,rv,_,z,zv,_,bc,bv,_,cc,cv,_=native
            eps=M.rat(M.S.eps)
            V=M.T.add([rv,I(0),zv],[-3*eps*bv*ct,eps*bv*st,eps*cv*ct])
            U=[8*eps*bc*st,rho,-3*eps*cc*st]
            # The three linear pure-native strains vanish identically by its ODE.
            # Its exact quadratic parts share the same frozen angular means.
            half=M.rat(Q(1,2))
            olde=eps.square()*(8*bv.square()+cv.square())*(ct.square()-half)
            oldf=eps.square()*(-24*bv*bc-3*cv*cc)*ct*st
            oldg=eps.square()*(64*bc.square()+9*cc.square())*(st.square()-half)
            metric=(rv.square()+zv.square()+eps.square()*half*(10*bv.square()+cv.square()),rho.square()+eps.square()*half*(64*bc.square()+9*cc.square()))
            dr=dv=I(0)
            if a>=Q(706,1000) and b<=Q(906,1000):
                t=(p-M.rat(Q(806,1000)))/M.rat(Q(1,10));w=1-t.square()
                dr=M.rat(Q(1,2000))*w*w*w;dv=M.rat(Q(-3,100))*t*w.square()
            row=0.
            for upper in (True,False):
                val,d,_=field.factors('outer',upper,(a,b),native,True)
                jets=[]
                for table,e in ((d,0),(val,1)):
                    x,y,z=B.T.series(table,phi[e]);jets.append([x*co+y*sn,-x*sn+y*co,z if upper else -z])
                dV=M.T.add(jets[0],[dv,I(0),I(0)])
                dU=M.T.add(jets[1],[I(0),dr,I(0)])
                err=(olde+2*M.S.dot(V,dV)+M.S.norm2(dV),oldf+M.S.dot(U,dV)+M.S.dot(V,dU)+M.S.dot(dV,dU),oldg+2*M.S.dot(U,dU)+M.S.norm2(dU))
                row=max(row,float(np.max((I(M.score(err,metric))/den).h)))
            if row>peak:peak=row;maxrow=(str(a),str(b))
            if row<threshold:paid=max(paid,row)
            else:bad.append(('outer',str(a),str(b)))
    width=Q(old['total_width'])-sum((Q(b)-Q(a) for _,a,b in bad),Q(0))
    return dict(identity=ident,field=ident['seed'],parent_receipt=parent_digest,norming_source=X.digest(__file__),
                angular=nangles,angular_degree=degree,arc=narc,threshold=threshold,upper=peak,worst=maxrow,
                accepted_upper=paid,total_width=old['total_width'],paid_width=str(width),
                rows=len(rows)*split,unresolved=bad,complete=not bad)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('seed');p.add_argument('child');p.add_argument('previous')
    p.add_argument('--angles',type=int,default=768);p.add_argument('--arc',type=int,default=262144)
    p.add_argument('--split',type=int,default=1);p.add_argument('--out',required=True)
    a=p.parse_args();z=finish(a.seed,a.child,a.previous,a.angles,a.arc,a.split)
    Path(a.out).write_text(json.dumps(z)+'\n');print(json.dumps({**z,'unresolved':len(z['unresolved'])}),flush=True)
