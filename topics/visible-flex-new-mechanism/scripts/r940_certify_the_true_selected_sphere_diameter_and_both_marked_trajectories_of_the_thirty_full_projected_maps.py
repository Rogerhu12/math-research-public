"""Integer diameter and directed true material displacement of the previously stored near-diameter relabeling."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib,io,json,math,time,zipfile
import numpy as np
from flint import arb,ctx
from stable_graph import signed_sharp
ctx.prec=160
R=Q(43570,100000);FAR=Q(4346153,1000000)
WIDTH=Q(1,1000000);ETA=Q(2000001,10**12)

def f(x):return Q(float(x))
def ar(q):
    q=Q(q);return arb(q.numerator)/arb(q.denominator)
def upper(q,den=10**11):
    k=math.ceil(float(q)*den)+2
    assert q<ar(Q(k,den))
    return Q(k,den)
def rootup(q):
    n=math.isqrt(q.numerator*10**22//q.denominator)+1
    return Q(n,10**11)
def rootlo(q):return Q(math.isqrt(q.numerator*10**22//q.denominator),10**11)
def sq(x):return sum(a*a for a in x)
def dist(x,y):return [a-b for a,b in zip(x,y)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def arr(ds):return [[f(v) for v in row] for row in ds]
def av(x):return [ar(a) for a in x]
def an(x):return sum(v*v for v in x).sqrt()
def zmember(file,sha,end):
    raw=Path(file).read_bytes();assert hashlib.sha256(raw).hexdigest()==sha
    z=zipfile.ZipFile(io.BytesIO(raw))
    n=next(n for n in z.namelist() if n.endswith(end))
    return np.load(io.BytesIO(z.read(n)),allow_pickle=False)

def diameter(A,pair):
    best=int(np.sum((A[pair[0]]-A[pair[1]])**2))
    nodes=[]
    def tree(ix):
        mn=A[ix].min(axis=0);mx=A[ix].max(axis=0);num=len(ix)
        j=len(nodes);nodes.append(None)
        if num<=40:children=[]
        else:
            u=int(np.argmax(mx-mn))
            ix=ix[np.argsort(A[ix,u],kind='stable')];h=num//2
            children=[tree(ix[:h]),tree(ix[h:])]
        nodes[j]=(mn,mx,ix if not children else None,children,num)
        return j
    root=tree(np.arange(len(A)));stack=[(root,root)];done=0;direct=0
    while stack:
        s,t=stack.pop();lo,hi,xi,ch,n=nodes[s];L,H,yi,cs,m=nodes[t]
        diff=np.maximum(abs(lo-H),abs(hi-L))
        if int(diff@diff)<=best:
            done+=1;continue
        if not ch and not cs:
            dx=A[xi,None]-A[None,yi]
            if int(np.sum(dx*dx,axis=2).max())>best:raise ArithmeticError('claimed pair fails actual exact diameter')
            direct+=len(xi)*len(yi)
        elif s==t:
            stack.extend([(ch[0],ch[0]),(ch[0],ch[1]),(ch[1],ch[1])])
        elif ch and (not cs or n>=m):stack.extend([(ch[0],t),(ch[1],t)])
        else:stack.extend([(s,cs[0]),(s,cs[1])])
    return best,len(nodes),done,direct

def branch_values(q,raw,A,D,want_low):
    ids=list(map(int,raw[8:8+int(raw[7])]))
    wt=[max(0,round(float(x)*10**12)) for x in raw[12:12+len(ids)]]
    if sum(wt)<=0:raise ArithmeticError('no primal mass')
    weights=[Q(a,sum(wt)) for a in wt]
    points=[[Q(int(v),D) for v in A[i]] for i in ids]
    m=[sum(weights[i]*p[k] for i,p in enumerate(points)) for k in range(3)]
    upper=sq(dist(q,m))+(sum(w*sq(p) for w,p in zip(weights,points))-sq(m))/2-Q(1,4)
    if not want_low:return upper
    # A dual affine minorant of .5|mean|^2 at any chosen mean is globally valid.
    y=[2*z-a for z,a in zip(q,m)]
    den=math.lcm(D,*[t.denominator for t in y])
    Y=np.array([int(t*den) for t in y],dtype=object)
    diff=A.astype(object)*(den//D)-Y
    dmin=min(np.sum(diff*diff,axis=1))
    low=Q(int(dmin),2*den*den)-sq(dist(q,m))-Q(1,4)
    return low

def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    z=zmember('maps.zip','74bf1f62fe59d04251405a8915708cd32ef35f90a8c7764a7443a0e62c0e0e17','all-projected-map-controls.npz')
    dat=zmember('original.zip','04ebdc1f6aa7192fcf756aeb26b082ec2cedff96b88c7e3a4b9b282bad52f5c4','true-new-physical-source-integers.npz')
    A=dat['A'].astype(np.int64);D=int(dat['Q']);pair=z['sharp_site_ids']
    assert np.max(abs(A))<4*D and np.array_equal(A/D,z['centers'])
    d2,nt,nc,direct=diameter(A,pair)
    gap=Q(d2,D*D);dl=rootlo(gap)+1;du=rootup(gap)+1
    assert du+2*WIDTH<FAR
    X=z['path'].reshape(-1,3);folder=Path('result/queries');folder.mkdir(exist_ok=True)
    with (folder/'sites').open('w') as fp:
        fp.write(str(len(A))+' .5 .5\n');np.savetxt(fp,A/D,fmt='%.17g')
    first=signed_sharp(X,folder)
    V=first[:,1:4];V/=np.linalg.norm(V,axis=1)[:,None]
    ni=np.rint(V*999999).astype(int)
    qs=arr(X);test=[];proof=[]
    for x,n in zip(qs,ni):
        v=[Q(int(k),10**6) for k in n];assert sq(v)<=1
        test.extend([[xx+sign*WIDTH*nn for xx,nn in zip(x,v)] for sign in (-1,1)])
    proposals=signed_sharp(np.array(test,float),folder)
    for j in range(len(qs)):
        u=branch_values(test[2*j],proposals[2*j],A,D,False)
        l=branch_values(test[2*j+1],proposals[2*j+1],A,D,True)
        assert u<0 and l>0,(j,float(u),float(l))
        proof.append(dict(station=j,negative_F_upper=float(u),positive_F_lower=float(l)))
    # Sharp brackets of radius WIDTH and its actual outward normal graph give a true S_epsilon point within ETA.
    ee=z['path'][0];poles=[]
    edge=[Q(int(x),D) for x in A[pair[1]]-A[pair[0]]]
    for k,id0 in enumerate(pair):
        e=[ar(a)/ar(gap).sqrt() for a in edge]
        center=[ar(Q(int(a),D)) for a in A[id0]]
        pole=[x+(-1 if k==0 else 1)*w/2 for x,w in zip(center,e)]
        poles.append(upper(an([x-ar(f(b)) for x,b in zip(pole,ee[k])]))+WIDTH)
    errs=poles.copy();steps=[]
    for j in range(len(z['O'])):
        O=arr(z['O'][j]);Oa=[av(row) for row in O]
        assert all(O[k][h]==-O[h][k] for k in range(3) for h in range(3))
        oa=(sum(a*a for row in Oa for a in row)/2).sqrt()
        ca=[av(row) for row in arr(z['coeff'][j])]
        anchors=[av(row) for row in arr(z['anchors'][j])]
        mid=av(list(map(f,z['center'][j])));tr=av(list(map(f,z['translation'][j])));sig=ar(f(z['sigma'][j]))
        csum=sum(an(v) for v in ca)
        lip=upper(oa+arb('-.5').exp()*csum/sig)
        disp=upper(an(tr)+(ar(du+2*WIDTH+ETA))*oa+csum)
        assert disp<R/2
        trans=(arb(1)-(2*ar(disp)/ar(R))**2).sqrt()-ar(lip)
        assert trans>ar(Q(1,2))
        interpolation=[]
        for k in range(2):
            x=av(list(map(f,z['path'][j,k])));y=av(list(map(f,z['path'][j+1,k])))
            w=[(-sum((t-a)**2 for t,a in zip(x,v))/(2*sig**2)).exp() for v in anchors]
            pred=[x[l]+tr[l]+sum(Oa[l][h]*(x[h]-mid[h]) for h in range(3))+
                  sum(w[h]*ca[h][l] for h in range(len(w))) for l in range(3)]
            it=upper(an([u-v for u,v in zip(y,pred)]));interpolation.append(it)
            assert it<Q(1,10**8)
            b=(1+lip)*errs[k]+it+ETA
            assert b<R/5
            errs[k]=upper(ar(b/(1-b/(2*R))+ETA))
        steps.append(dict(step=j,lip=float(lip),disp=float(disp),trans_lower=float(trans)-1e-9,
                     polynomial_and_gaussian_interpolation_upper=list(map(float,interpolation)),
                     two_actual_error_upper=list(map(float,errs))))
    end=z['path'][-1];ech=rootup(sq(dist(list(map(f,end[0])),list(map(f,end[1])))))+sum(errs)
    macro=(dl-ech)/2
    assert macro>Q(3,10)*(du+2*WIDTH)
    result=dict(runtime=time.monotonic()-tic,sites=len(A),integral_scale=D,actual_pole_ids=pair.tolist(),
      sharp_diameter_squared_site_numerator=d2,initial_outer_exact_upper=str(du+2*WIDTH),raw_diameter_lower=str(dl),
      analytic_diameter_upper=float(du+2*WIDTH),analytic_diameter_lower=float(dl),
      exact_integer_box_nodes=nt,covered_pair_blocks=nc,explicit_pair_checks=direct,
      raw_label_brackets=proof,raw_to_analytic_path_error_upper=float(ETA),steps=steps,
      true_terminal_chord_upper=float(ech),rigorous_material_lower=float(macro),actual_initial_required=.3*float(du+2*WIDTH),
      rational_final_upper=str(ech),rational_material_lower=str(macro),
      scope='One selected smooth analytic surface, only genuine relabeling: image quotient exactly zero. Finite-site diameter and raw support brackets use integer/rational arithmetic; exponential controls use Arb at 160 bits.')
    (out/'directed-true-diameter-and-registered-entire-projection-trajectory.json').write_text(json.dumps(result,indent=2)+'\n')
    print('STRICT_TRUE_IMAGE_AND_MATERIAL_SCALE',json.dumps({k:v for k,v in result.items() if k not in ('steps','raw_label_brackets')}))
if __name__=='__main__':main()
