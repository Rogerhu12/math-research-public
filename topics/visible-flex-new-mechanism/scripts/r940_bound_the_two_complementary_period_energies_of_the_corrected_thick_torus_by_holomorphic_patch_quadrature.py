"""Make exact common knot pieces for a single complementary period at each end."""
from pathlib import Path
from fractions import Fraction as F
import itertools,json,math,os,subprocess
import numpy as np
from flint import ctx,arb
import r940_bound_the_similarity_invariant_material_gram_distortion_at_both_displacement_witnesses_of_the_continuously_thick_torus as stored
dom=stored.dom
first=dom.first

def restrict(l,r):
    rows=[]
    for k in range(6):
        v=np.eye(6,dtype=int).astype(object)
        for t in [l]*(5-k)+[r]*k:v=(1-t)*v[:-1]+t*v[1:]
        rows.append(v[0])
    return np.array(rows,object)

def bernstein_cardinal():
    return np.array([[sum(F((-1)**j*math.comb(6,j)*(3-i-j)**(5-k)*(4-i-j)**k,120)
                        for j in range(4-i)) for i in range(-2,4)] for k in range(6)],object)

def write_sources(t,P,part):
    m=first.driver.World();data=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    z=dom.Map(m,data['controls'],data['labels'],F(t));u=z.under
    scale=2**40
    def scal(x):
        if x==0:return ['0','0']
        return [str(int(y*scale)) for y in (dom.lower(x,scale),dom.upper(x,scale))]
    def flat(x):
        if isinstance(x,(list,tuple)):return sum((flat(a) for a in x),[])
        return scal(x)
    lines=[]
    def put(x):lines.append(' '.join(flat(x)))
    put(u.Aworld);put(z.lin);put(z.s);lines.append(str(len(u.one)))
    for c,b,k in u.one:put([c,b,first.imul(k,first.eye()),z.u1])
    lines.append(str(len(u.two)))
    for c,b,a in u.two:put([c,b,a,z.u2])
    lines.append(str(len(z.c)))
    for i,(p,n,k) in enumerate(zip(z.p,z.n,z.c)):put([p,n,z.inv[i%2],k])
    Path('true-world-intervals.txt').write_text('\n'.join(lines)+'\n')
    cells=sorted(set(F(i,96) for i in range(97))|set(F(i,60) for i in range(61)))
    M=bernstein_cardinal();S=2**38;D=2**40
    # The true trial is the exact rational cyclic spline after this single rounding.
    R=np.rint(P[:,:,t]*S).astype(np.int64).astype(object)
    start=part*(len(cells)-1)//4;stop=(part+1)*(len(cells)-1)//4
    with open('world-and-trial-patches.bin','wb') as f:
        for x,y in zip(cells[start:stop],cells[start+1:stop+1]):
            ix=int((x+y)*48);ic=int((x+y)*30)
            L=restrict(x*96-ix,y*96-ix);G=restrict(x*60-ic,y*60-ic)@M
            for j in range(32):
                W=u.data[ix,j].astype(object)
                Fw=np.empty((6,6,4),dtype=object)
                for l in range(3):Fw[:,:,l]=(L@W[:,:,l])*F(1,u.denom)
                ix2=(ic+np.arange(-2,4))%60;jj=(j+np.arange(-2,4))%32
                Q=G@R[ix2[:,None],jj[None,:]]@M.T*F(1,S)
                for a,b in itertools.product(range(6),repeat=2):
                    Fw[a,b,3]=Q[a,b]+(x+(y-x)*F(a,5) if t==0 else F(j*5+b,160))
                rounded=np.array([int(round(D*v)) for v in Fw.ravel()],dtype='<i8')
                if np.max(abs(rounded))>=2**52:raise OverflowError('nonexact integer to binary64')
                rounded.tofile(f)
    return stop-start

def gauss():
    nodes,w=np.polynomial.legendre.leggauss(8);q=2**50
    def L(a):
        x=first.A(a);p=arb(1);z=x
        for j in range(2,9):p,z=z,((2*j-1)*x*z-(j-1)*p)/j
        return z,p
    rows=[]
    for u in nodes:
        k=round(float(u)*q);a=F(k-2,q);b=F(k+2,q)
        if not (L(a)[0]*L(b)[0]<0):raise ArithmeticError('Legendre root signs')
        x=arb(first.A((a+b)/2),first.A((b-a)/2));v,zm=L(x)
        # These are the eight positive Gauss weights for the average on [0,1].
        d=8*(zm-x*v)/(1-x*x);w=1/((1-x*x)*d*d)
        wl=dom.lower(w,q);wh=dom.upper(w,q)
        rows.append([k-2,k+2,int(wl*q),int(wh*q)])
    Path('gauss8.txt').write_text('\n'.join(' '.join(map(str,x)) for x in rows))

def main():
    ctx.prec=140;t=int(os.environ['TRUE_END']);part=int(os.environ['TRUE_PART'])
    z=np.load(next(Path('period-trials').rglob('two-periodic-quintic-harmonic-trials-on-both-corrected-thick-torus-images.npz')))
    n=write_sources(t,z['p_'+str(t)+'_60'],part);gauss()
    src=Path(__file__).with_suffix('.cpp')
    core=next(Path('scripts').glob('r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp')).read_text()
    prefix=core[:core.index('using V=array<I,3>')]
    Path('hodge-real-balls-and-complex-discs.cpp').write_text(prefix+src.read_text())
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','hodge-real-balls-and-complex-discs.cpp','-o','hodge-patches'],check=True)
    subprocess.run(['./hodge-patches',str(t),str(part),str(n*32)],check=True)
if __name__=='__main__':main()
