"""Enclose the two physical endpoint two-jets at exactly the same material coordinate through both true inverse maps, all moving anchors and the final protected registration."""
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from flint import ctx,arb
from directed_terminal_point import J,a,spline,layer,offset,mob,dot,returned
from certify_full_marked_world_positions import Endpoint,inverse
from independent_registered_wide_torus import Wide,pair_radius
from coordinate_accepted_torus import inverse_map
from registered_wide_world import basis
from harmonic_world import pull
from canonical_joint_normal import report


def solve2(D,b):
    m,n=D[0];p,q=D[1];det=m*q-n*p
    if not abs(det)>0:raise ArithmeticError('unresolved chart Jacobian determinant')
    return [(q*b[0]-n*b[1])/det,(m*b[1]-p*b[0])/det]


def invjet(fun,target,seed,name):
    base=inverse(fun,[x.x for x in target],seed,name)
    cols=[fun([J(v.x,int(j==i)) for j,v in enumerate(base)]) for i in (0,1)]
    D=[[cols[i][j].d for i in range(2)] for j in range(2)]
    v=solve2(D,[x.d for x in target])
    ctrl=fun([J(x.x,w) for x,w in zip(base,v)])
    h=solve2(D,[x.h-u.h for x,u in zip(target,ctrl)])
    return [J(x.x,w,b) for x,w,b in zip(base,v,h)]


def compact(z,c,r):
    d=[]
    for v,w in zip(z,c):
        dx=v-w;dx=dx-int(np.floor(float(dx.x.mid())+.5));d.append(dx)
    # The kernel vanishes far inside the complement of its compact support,
    # so a periodic distance tie outside it cannot affect either derivative.
    if any(abs(v.x)>a(r) for v in d):return J(0),d
    b=1-dot(d,d)/(a(r)**2)
    if b.x<=0:return J(0),d
    if not b.x>0:raise ArithmeticError('positive-kernel cut meets the query box')
    q=b*b;return q*q,d


def sqrtj(x):
    q=x.x.sqrt()
    if not q>0:raise ArithmeticError('nonpositive squared secant denominator')
    return x.scalar(q,1/(2*q),-1/(4*q**3))


class Charts:
    def __init__(self,p,t,old):
        self.p=p;self.end=Endpoint(p,t);self.w=old;self.t=t;idx=0 if not t else -1
        self.a=[self.end.anchor(z) for z in self.w.a]
        self.rawc=self.w.c[idx].reshape(*self.w.shape,len(self.a))
        self.ac=self.w.base.chart[0];self.oldc=self.w.coeff[idx]
        self.germ=None;fname=p/'fixed-mark-first-jet-material-charts-on-the-fourteen-step-physical-torus.npz'
        if fname.exists():
            f=np.load(fname);cc=f['coefficients'][idx].reshape(-1,3,2);fixed=list(f['fixed'])
            for j,raw in enumerate(self.end.f.raw_marks):
                z=self.end.layers([J(x) for x in raw])
                v=spline(z,self.ac)
                fixed[j]=[(u+w).x-int(np.floor(float((u+w).x.mid()))) for u,w in zip(z,v)]
            centers=list(f['centers']);centers[:len(fixed)]=fixed
            self.germ=(fixed,centers,f['radius'],f['guards'],cc,None)
            off=[self.raw_germ([J(v) for v in y]) for y in fixed]
            self.germ=(fixed,centers,f['radius'],f['guards'],cc,off)

    def raw_germ(self,z):
        _,centers,h,_,c,_=self.germ;v=[J(0),J(0)]
        for j,(ctr,r) in enumerate(zip(centers,h)):
            if not np.any(c[j]):continue
            b,d=compact(z,ctr,r)
            for k in (0,1):v[k]+=b*(J(r)*c[j,0,k]+d[0]*c[j,1,k]+d[1]*c[j,2,k])
        return v

    def germ_map(self,z):
        fixed,_,_,r,_,off=self.germ;v=self.raw_germ(z)
        for center,h,row in zip(fixed,r,off):
            b,_=compact(z,center,h)
            for k in (0,1):v[k]-=b*row[k].x
        return [x+w for x,w in zip(z,v)]

    def protected_map(self,z):
        v=list(z)
        for x,r,c in zip(self.w.centers,self.w.width,self.oldc):
            if not np.any(c):continue
            b,_=compact(z,x,r)
            for j in (0,1):v[j]+=b*c[j]
        return v

    def eval(self,z,direction,germ):
        t=self.t;w=self.w;e=self.end.e
        target=[J(x,d) for x,d in zip(z,direction)]
        if germ and self.germ is not None:
            # Refine the lift at the current certified site without relying on a
            # priori small displacement of its defining material point.
            def seedfun(x):
                Y=[];Jac=[]
                for v in x:
                    cols=[self.germ_map([J(y,int(i==j)) for j,y in enumerate(v)]) for i in (0,1)]
                    Y.append([float(vv.x.mid()) for vv in cols[0]])
                    Jac.append([[float(cols[i][j].d.mid()) for i in (0,1)] for j in (0,1)])
                return np.array(Y),np.array(Jac),None
            init=inverse_map(np.array(z)[None],seedfun)[0]
            target=invjet(self.germ_map,target,init,'new differential registration')
        def p0(x):
            b,d=basis(x,w.centers,w.width);return x+b@self.oldc,np.eye(2)+(d@self.oldc).transpose(0,2,1),None
        mid=np.array([[float(v.x.mid()) for v in target]])
        y=invjet(self.protected_map,target,inverse_map(mid,p0)[0],'protected compact clock')
        old=lambda x:[u+b for u,b in zip(x,spline(x,self.ac))]
        mid=np.array([[float(v.x.mid()) for v in y]])
        init,_=pull(self.ac,mid);raw=invjet(old,y,init[0],'periodic comparison clock')
        return self.eval_raw(raw)

    def eval_raw(self,raw):
        """Evaluate the true physical two-jet in forward coordinates after the nineteen material layers."""
        e=self.end.e;t=self.t
        seed=self.end.f.charts(np.array([[float(v.x.mid()) for v in raw]]))[0][0]
        y=invjet(self.end.layers,raw,seed,'nineteen periodic layers')
        q=list(y)
        for j in (0,1):q[j]=q[j]+offset(q,e['material_shear'].reshape(2,13)[j])
        mid=np.array([[float(v.x.mid()) for v in q]])
        seed,_=pull(e['chart'],mid-e['shift'])
        lift=lambda x:[v+b+s for v,b,s in zip(x,spline(x,e['chart']),e['shift'])]
        x=invjet(lift,q,seed[0],'physical coordinates')
        Y=mob(spline(x,e['core']),list(map(a,e['first_mobius'])))
        Y=[v+b for v,b in zip(Y,spline(x,e['normal_field']))]
        Y=[dot(Y,e['right_matrix'][:,i]) for i in range(3)]
        Y=returned([v+b for v,b in zip(Y,spline(q,e['outer']))],e['parent_return'])
        jj=self.end.j;f=self.end.f
        Y=returned([v+b*a(f.F.h) for v,b in zip(Y,spline(q,f.F.direction['xyz'][jj]))],e['return'])
        Y=[v+b for v,b in zip(Y,spline(raw,f.P[jj]))]
        if t:
            k=self.end.patch
            for c,r,d,n in zip(k['centers'],k['widths'],k['coefficients'],k['normals']):
                b,_=compact(raw,c,r)
                Y=[v+b*a(d)*a(nn) for v,nn in zip(Y,n)]
        A=[J(0) for i in range(3)]
        for b,p in zip(spline(raw,self.rawc),self.a):
            dif=[J(m)-v for m,v in zip(p,Y)];den=sqrtj(J(1)+dot(dif,dif))
            A=[x+b*v/den for x,v in zip(A,dif)]
        return [v+b for v,b in zip(Y,A)]


def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    f=np.load(p/'wide-two-ended-physical-and-registered-torus-after-held-contact-and-metric-exchange.npz')
    data=f['actual_metrics'];score=[pair_radius(q)[0] for q in data.transpose(1,0,2,3)]
    index=int(np.argmax(score));z=f['common_labels'][index];ph=f['phase'];ends=[int(np.argmin(ph)),int(np.argmax(ph))]
    w=Wide(p);charts=[Charts(p,i,w) for i in (0,1)]
    runs=[False,True] if charts[0].germ is not None else [False];record=[]
    for germ in runs:
        G=[]
        for j,model in enumerate(charts):
            Y=[model.eval(z,d,germ) for d in ([1,0],[0,1])]
            T=[[u.d for u in row] for row in Y]
            g=np.array([[sum(x*y for x,y in zip(row,col)) for col in T] for row in T],dtype=object)
            if not germ:
                diff=max(abs(float(v.mid())-b) for v,b in zip(g.flat,data[ends[j],index].flat))
                if diff>1e-7:raise ArithmeticError(('different endpoint coordinates',j,diff))
            G.append(g)
        vals=[]
        for hi,lo in ((0,1),(1,0)):
            D=[np.array([[float(v.mid()) for v in row] for row in g]) for g in G]
            ev,V=eigh(D[hi],D[lo]);u=[a(np.rint(x*2**36)/2**36) for x in V[:,-1]]
            E=[sum(u[i]*u[j]*g[i,j] for i in (0,1) for j in (0,1)) for g in G]
            vals.append((E[hi]-E[lo])/(E[hi]+E[lo]))
        rec=dict(new_first_jet_registration=germ,lower=[str(v) for v in vals],
                 world_grams=[[[str(v) for v in row] for row in g] for g in G])
        record.append(rec)
    ans=dict(material_label=z.tolist(),endpoint_times=[0,1],evaluations=record)
    report(out,'two-directed-registered-endpoint-first-forms-and-the-common-metric-lower-bound.json',ans)
    print('directed physical endpoint Gram conflict at the very same exact material point',record,flush=True)
    from intrinsic_torus_length_gates import measure
    ans['complete_target_intrinsic_length_tests']=measure(w)
    report(out,'two-directed-registered-endpoint-first-forms-and-the-common-metric-lower-bound.json',ans)
    u=ans['complete_target_intrinsic_length_tests'];print('full target intrinsic length tests',u['global_length_lower'],u['measured_area_modulus_upper'],[x['held_length'] for x in u['candidates']],flush=True)


if __name__=='__main__':main()
