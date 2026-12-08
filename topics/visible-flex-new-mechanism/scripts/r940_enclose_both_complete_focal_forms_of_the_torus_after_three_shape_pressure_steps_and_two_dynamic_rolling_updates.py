"""Full three-layer differential on the returned physical movie. The scale
of the first map enters the two later Hessian terms. The native tangent pair
is orthonormal only before the first physical layer."""
import json,os,pathlib,time,math
from functools import lru_cache
from fractions import Fraction
import numpy as np
import r940_check_both_curvature_forms_of_the_new_five_step_torus_through_its_two_composed_ambient_maps as base
import r940_cover_the_entire_repaired_torus_focal_inequalities_in_time_and_two_material_variables_without_revisiting_closed_boxes as dy
fc,ar,five,mark,proof=base.fc,base.ar,base.five,base.mark,base.proof
A,I=fc.A,ar.I;Q=fc.Q;R=ar.ai(A(19)/20)

def blend_coefficients(controls,j,den):
    # Restrict each Bernstein polynomial by exact rational de Casteljau.
    # All original loaded binary64 coefficients have exact dyadic fractions.
    k=int(math.log2(den));assert 2**k==den
    V=controls
    for bit in reversed(range(k)):
        levels=[V]
        for _ in range(len(V)-1):levels.append((levels[-1][1:]+levels[-1][:-1])/2)
        V=np.asarray([z[-1] for z in levels[::-1]] if (j>>bit)&1 else [z[0] for z in levels],dtype=object)
    res=[]
    for column in V.reshape(len(V),-1).T:
        l,h=min(column),max(column)
        al=A(l.numerator)/l.denominator;ah=A(h.numerator)/h.denominator
        res.append(ar.ai((al+ah+(ah-al)*mark.ball)/2))
    return res

def AddJac(C,D):
    return [[C[i][j]+D[i][j]+sum(D[i][k]*C[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def Jmv(D,V):return ar.add(V,ar.mv(D,V))

class Triple(base.Enclosure):
    def __init__(self,book,field,controls,j,den,n,model):
        super().__init__(book,j,j+1,den,n,model)
        self.cc3=blend_coefficients(controls,j,den)
        x=self.x;old=fc.geom.polynomial(model,book['parent'],x)
        factor=1-mark.r(book['blend'])*(1-x)**2
        old=[q*factor if i<39 else q for i,q in enumerate(old)]
        l=sum(i*mark.r(k) for i,k in zip(fc.rep.Hphi(x),book['scale']))
        def first(t,u):return [l*q for q in self.b.marked(Fraction(float(t)),2*mark.pi*mark.r(u),old)]
        layer=five.Layer(book,x)
        layer.center=[first(t,u) for t,u,_ in book['sites']]
        self.third_centers=[[ar.ai(q) for q in layer.point(first(t,u))] for t,u in field['site']]
        self.third_width=[ar.ai(mark.r(s)) for s in field['width']]

    def test(self,octant,ids,nx,nu,cot,sit):
        ix,iu=ids.T
        x,t,k=([ar.quant(l[ix,j],h[ix,j],q) for j in range(3)] for l,h,q in self.ranges(nx))
        e=ar.normalized(ar.cross(t,[I(1),I(0),I(0)]));f=ar.cross(t,e)
        co=ar.quant(cot[iu,0],cot[iu,1],Q);si=ar.quant(sit[iu,0],sit[iu,1],Q)
        n=ar.add(ar.mul(e,co),ar.mul(f,si));v=ar.sub(ar.mul(f,co),ar.mul(e,si))
        tr=lambda z:mark.transform(z,octant%2,octant//2,False)
        c=ar.dot(k,n);principal=[c/(1-c),I(-1)]
        Y=ar.add(tr(x),tr(n));N=tr(n);T=[tr(t),tr(v)];V=T
        z0=[[I(0) for _ in range(3)] for _ in range(3)];C=z0;records=[]
        setup=[(self.c,self.centers,[ar.ai(A(21)/10)]*10),(self.cc,self.new_centers,self.widths),
               (self.cc3,self.third_centers,self.third_width)]
        pairs=[(0,0),(0,1),(1,1)]
        for h,(cf,parts,widths) in enumerate(setup):
            D=[[cf[3*j+i]/4 for j in range(3)] for i in range(3)];disp=ar.mv(D,Y)
            terms=[];delta=[ar.mv(C,b) for b in T]
            metric=[I(int(i==j))+ar.dot(T[i],delta[j])+ar.dot(T[j],delta[i])+ar.dot(delta[i],delta[j]) for i,j in pairs]
            for i,(p,w) in enumerate(zip(parts,widths)):
                wi=w*w;d=ar.sub(Y,p);g=ar.gauss(ar.ss(d)/(2*wi));b=ar.mul(d,-g/wi);z=cf[9+3*i:12+3*i]
                if h<2:disp=ar.add(disp,ar.mul(z,g))
                D=[[D[j][k]+z[j]*b[k] for k in range(3)] for j in range(3)]
                terms.append((z,g,wi,[ar.dot(d,t) for t in V]))
            if h<2:
                Y=ar.add(Y,disp)
                if h==0:Y=ar.mul(Y,self.scale)
            C=AddJac(C,D) if h else D
            V=[Jmv(C,t) for t in T];records.append((D,terms,metric))
        cof=ar.cof(C);trace=sum(C[j][j] for j in range(3));eye=fc.matrix_seed()
        dcof=[[trace*eye[i][j]-C[j][i]+cof[i][j] for j in range(3)] for i in range(3)]
        dn=ar.mv(dcof,N);W=ar.add(N,dn);sig=(1+2*ar.dot(N,dn)+ar.ss(dn)).sqrt()
        det=1+trace+sum(cof[i][i] for i in range(3))+ar.dot(C[0],cof[0])
        v=ar.mv(ar.mt(C),W);sd=-(2*ar.dot(W,v)+ar.ss(v))/(sig+det)
        dv=[ar.mv(C,b) for b in T];sums=[I(0) for _ in pairs];back=W
        for h in reversed(range(3)):
            D,terms,G=records[h]
            for z,g,w,dot in terms:
                weight=ar.dot(back,z)*g*(self.scale if h else I(1))
                for l,(i,j) in enumerate(pairs):
                    sums[l]+=weight*(dot[i]*dot[j]/(w*w)-G[l]/w)
            back=Jmv(ar.mt(D),back)
        delta=[ar.dot(T[i],dv[j])+ar.dot(T[j],dv[i])+ar.dot(dv[i],dv[j]) for i,j in pairs]
        good=np.ones(len(ix),bool);low=[]
        for s in (-1,1):
            b=[]
            for l,k in ((0,0),(2,1)):
                v=principal[k]
                b.append((self.scale+s*R*v)*sig-s*R*v*sd+self.scale*sig*delta[l]+s*R*sums[l])
            h=self.scale*sig*delta[1]+s*R*sums[1];minor=b[0]*b[1]-h.sq()
            good&=(b[0].l>0)&(b[1].l>0)&(minor.l>0);low.append(float(minor.l.min()))
        return good,low

angular=dy.angular;volume=dy.volume
def main():
    data=np.load(next(pathlib.Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    field=np.load(next(pathlib.Path('.').rglob('whole-torus-coupled-period-pressure-and-rolling-update.npz')))
    assert np.array_equal(field['original_world'],data['final'])
    controls=np.vectorize(lambda x:Fraction(float(x)),otypes=[object])(field['controls'])
    v=data['parent'];blend=mark.r(data['blend']);sc=[mark.r(x) for x in data['scale']]
    P=fc.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([fc.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    part=int(os.environ['TIME_PART']);npiece=8;budget=float(os.environ.get('BUDGET','1050'))
    root=np.indices((8,16)).reshape(2,-1).T;initial={k:root for k in range(8)}
    work=[(j,32,8,16,initial) for j in range(4*part,4*part+4)]
    closed=Fraction();stats=[];remaining=[];t0=time.monotonic()
    while work and time.monotonic()-t0<budget:
        j,den,nx,nu,octs=work.pop();n=2048 if den<=64 else (4096 if den<=128 else 8192)
        if den>1024:n=16384
        try:src=Triple(data,field,controls,j,den,n,model)
        except ArithmeticError:
            if den>=4096:remaining.append((j,den,nx,nu,octs))
            else:work.extend((2*j+a,2*den,nx,nu,octs) for a in (0,1))
            continue
        while octs:
            co,si=angular(nu);open_={};passed=0;cnt=sum(map(len,octs.values()))
            for oc,rows in octs.items():
                bad=[]
                for sub in np.array_split(rows,max(1,(len(rows)+4095)//4096)):
                    try:ok,_=src.test(oc,sub,nx,nu,co,si)
                    except ArithmeticError:ok=np.zeros(len(sub),dtype=bool)
                    passed+=int(ok.sum())
                    if (~ok).any():bad.append(sub[~ok])
                if bad:open_[oc]=np.concatenate(bad)
            closed+=Fraction(passed,den*8*nx*nu);un=cnt-passed
            stats.append([j,den,n,nx,nu,cnt,passed,un])
            if not open_:break
            if nx>=min(1024,max(16,den//2)) or (un*4>450000):
                if den>=4096:
                    remaining.append((j,den,nx,nu,open_));break
                for a in (0,1):work.append((2*j+a,2*den,nx,nu,open_))
                break
            if time.monotonic()-t0>=budget:
                remaining.append((j,den,nx,nu,open_));break
            nx*=2;nu*=2
            octs={oc:np.concatenate([2*rows+[a,b] for a in (0,1) for b in (0,1)]) for oc,rows in open_.items()}
        if len(stats)%23<4:print('PROGRESS',part,j,den,len(stats),float(closed*npiece),len(work),time.monotonic()-t0,flush=True)
    remaining+=work;pending=sum((volume(x) for x in remaining),Fraction())
    assert closed+pending==Fraction(1,npiece)
    blocks=[];tags=[];start=0
    for j,den,nx,nu,octs in remaining:
        for oc,rows in octs.items():
            tags.append([j,den,nx,nu,oc,start,len(rows)]);blocks.append(rows.astype(np.int32));start+=len(rows)
    np.savez_compressed('dynamic-pressure-torus-focal-residual-%d.npz'%part,metadata=np.array(tags,dtype=np.int64).reshape(-1,7),
                material=np.concatenate(blocks) if blocks else np.empty((0,2),dtype=np.int32),stats=np.array(stats,dtype=np.int64))
    report=dict(radius="19/20",part=part,of=npiece,closed=str(closed),remaining=str(pending),remaining_boxes=start,tests=sum(k[5] for k in stats),
                closed_boxes=sum(k[6] for k in stats),time_intervals=len(set((k[0],k[1]) for k in stats)),elapsed=time.monotonic()-t0)
    with open('dynamic-pressure-torus-three-dimensional-focal-price-%d.json'%part,'w') as f:json.dump(report,f)
    print('RESULT '+json.dumps(report,separators=(',',':')))
if __name__=='__main__':main()
