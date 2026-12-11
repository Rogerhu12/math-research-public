"""Release the actual terminal hull field and permit positive changes of material area density."""
import hashlib
import json
from types import SimpleNamespace

import numpy as np
from flint import arb
from scipy.special import logsumexp
import actual_hull_and_area_preserving_material_shears as base
from selected_real_four_center_world import ID as FOUR_ID, ZIP as FOUR_ZIP
from selected_returned_four_center_material_fit import ID, ZIP

IN_REPORT=base.OUT
IN_COEFF=base.PAR
LONG=9
NS=base.NC+len(base.KEYS)*LONG
BINS=4096
POWERS=(-4.,-2.,2.,4.,8.)


class Chart(base.Chart):
    def __init__(self,anchors):
        super().__init__(anchors)
        self.gaps=[]
        for points in self.projections:
            occupied=np.zeros(BINS,bool)
            cells=np.floor(points*BINS).astype(int)%BINS
            for j in (-2,-1,0,1,2):occupied[(cells+j)%BINS]=True
            starts=np.flatnonzero(~occupied&np.roll(occupied,1))
            gaps=[]
            for a in starts:
                n=1
                while n<BINS and not occupied[(a+n)%BINS]:n+=1
                if n>=16:gaps.append((int(a),int(n)))
            self.gaps.append(gaps)

    def longitudinal(self,q,j):
        u=(q@base.KEYS[j])%1.
        B=np.zeros((len(q),LONG));D=np.zeros_like(B)
        for start,n in self.gaps[j]:
            length=n/BINS;left=start/BINS
            shift=(u-left)%1.
            ids=np.flatnonzero(shift<length)
            if not len(ids):continue
            x=shift[ids]/length
            g=x**3*(1.-x)**3
            dg=3*x**2*(1.-x)**2*(1.-2*x)
            y=2*x-1.
            center=2*np.pi*(left+.5*length)
            mu=np.array([1.,np.cos(center),np.sin(center)])
            for h in range(3):
                b=g*y**h
                derivative=dg*y**h
                if h:derivative+=2*h*g*y**(h-1)
                B[ids,3*h:3*h+3]=length*b[:,None]*mu
                D[ids,3*h:3*h+3]=derivative[:,None]*mu
        return B,D

    def terms(self,q,j):
        # Each transverse shape uses the same C2 gap profiles as the longitudinal
        # shapes. Multiplying by the gap width bounds the derivative uniformly,
        # including the narrow transition intervals adjacent to protected marks.
        return self.longitudinal(q,j)

    def directions(self,q):
        yield from super().directions(q)
        for j,k in enumerate(base.KEYS):
            B,D=self.longitudinal(q,j)
            yield len(base.KEYS)*base.MODES+j*LONG,k,k/(k@k),B,D

    def apply(self,q,coef):
        z=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
        for j,k in enumerate(base.KEYS):
            e=np.array([-k[1],k[0]]);parallel=k/(k@k)
            B,D=self.longitudinal(z,j);C,G=B,D
            wt=coef[j*base.MODES:(j+1)*base.MODES]
            i=len(base.KEYS)*base.MODES+j*LONG;wl=coef[i:i+LONG]
            df=(G@wt)[:,None]*e+(D@wl)[:,None]*parallel
            J+=(J@k)[:,:,None]*df[:,None,:]
            z+=(C@wt)[:,None]*e+(B@wl)[:,None]*parallel
        return z%1.,J


class Movie(base.Movie):
    free_terminal=True
    chart_description='four ordered anchored gap-polynomial transverse and longitudinal shears with globally bounded derivatives'

    def __init__(self,path):
        b=json.loads((path/'bound_complete_physical_parent.json').read_text())
        if b['run']!=ID or b['sha256']!=ZIP:raise ArithmeticError('different returned material program')
        class Original:
            def __truediv__(self,k):
                if k=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps(dict(run=FOUR_ID,sha256=FOUR_ZIP)))
                return path/k
            def __getattr__(self,k):return getattr(path,k)
            def __fspath__(self):return str(path)
        self.prior=base.Movie(Original())
        self.__dict__.update({k:v for k,v in self.prior.__dict__.items()})
        result=json.loads((path/IN_REPORT).read_text())
        if result['source']!=self.sha or not result['finished']:raise ArithmeticError('incomplete preceding joint fit')
        with np.load(path/IN_COEFF) as z:
            if int(z['selected'])!=int(result['selected']) or int(z['denominator'])!=base.CDEN:
                raise ArithmeticError('different prior coefficient bank')
            if not np.array_equal(z['clock'],self.prior.clock):
                raise ArithmeticError('different preceding time nodes')
            choices=np.asarray(z['physical_alternatives'],dtype=int)
            if choices.shape!=(3,) or len(np.unique(choices))!=3 or choices.min()<0 or choices.max()>=len(self.bank):
                raise ArithmeticError('invalid recorded physical alternatives')
            self.choices=choices.tolist();self.prior.choices=self.choices
            saved=int(result['selected'])
            self.priorC=z['bank'][saved].copy() if saved>=0 else np.zeros((len(self.prior.clock),base.NC),np.int64)
        if saved>=0:
            best=next(w for w in result['independent'] if w['index']==saved)
            self.hits=np.asarray(best['feet'])
        if result.get('independent'):
            missed=np.vstack([np.asarray(item['feet'])[:2] for item in result['independent']])
            self.hits=np.unique(np.vstack((self.hits,missed)),axis=0)
        self.clock=np.unique(np.r_[self.clock,self.hits[:,0]])
        if np.any(self.priorC):
            self.sha=hashlib.sha256(self.sha.encode()+self.prior.clock.astype('<f8').tobytes()+
                     np.asarray(self.choices,dtype='<i8').tobytes()+self.priorC.astype('<i8').tobytes()).hexdigest()
        self.chart=Chart(self.A.protected)
        self.zero=np.zeros(NS)
        # Every new final coefficient stays in the simplex of the actual original
        # convex-hull fields. The initial coefficient is exactly the previously selected one.
        block=self.W.group_size
        initial=int(np.max(self.bank[self.sel,0].reshape(-1,block).sum(1)))
        final=int(np.max(self.bank[:,-1].reshape(len(self.bank),-1,block).sum(2)))
        maxwidth=arb(str(self.width))*arb(float(self.A.D))*(1+arb('1e-12'))
        self.image=str((self.A.image-4*maxwidth*arb(initial+final)/base.DEN).lower())
        if not arb(self.image)>0:raise ArithmeticError('terminal unmarked displacement reserve')

    def limits(self,t):
        if t==0.:return [(0.,0.)]*NS
        return [(-.09,.09)]*(len(base.KEYS)*base.MODES)+[(-.16,.16)]*(len(base.KEYS)*LONG)+[(0.,1.)]*3

    def states(self,t,q,registered,extra=None):
        before=self.prior.coefficient(self.priorC,t)
        if registered:
            if extra is None or not np.any(extra[:-3]):
                z,J=self.prior.chart.apply(q,before)
            else:
                y,J1=self.chart.apply(q,extra)
                z,J0=self.prior.chart.apply(y,before)
                J=J1@J0
        else:z,J=q,None
        field=self.W.field(t,z,self.width,registered)
        c=self.prior.weights(t,before)
        choices=np.asarray([base.blend(self.old_time,self.bank[i],t) for i in self.choices])
        return field,c,choices,J

    def registered(self,t,q,a):
        field,c,choices,J=self.states(t,q,True,a)
        X,T,n,N=field.shape(c+a[-3:]@(choices-c))
        return X,J@T,n,J@N

    def physical(self,t,q,a):
        field,c,choices,_=self.states(t,q,False)
        return field.shape(c+a[-3:]@(choices-c))

    def raw_shapes(self,t,q,registered=True):
        field,c,choices,J=self.states(t,q,registered)
        result=[field.shape(v)[1] for v in [c,*choices]]
        return result if J is None else [J@T for T in result]

    def station_response(self):
        labels=np.unique(self.hits[:,1:],axis=0);rows=[]
        for q in labels:
            V=np.zeros((2,NS-3));J=np.zeros((4,NS-3))
            for start,k,d,B,D in self.chart.directions(q[None]):
                stop=start+B.shape[1]
                V[:,start:stop]=d[:,None]*B
                J[:,start:stop]=np.outer(k,d).reshape(-1,1)*D
            _,sigma,Q=np.linalg.svd(V,full_matrices=True)
            rank=int(np.count_nonzero(sigma>1.e-11))
            gains=np.linalg.svd(J@Q[rank:].T,compute_uv=False)
            rows.append(dict(material=q.tolist(),value_rank=rank,derivative_singular_values=gains.tolist()))
        return rows

    def moment_audit(self,charts,times):
        q=base.old.points((49,53),.219)
        grid=np.unique(np.r_[0.,1.,times[::6],self.hits[:,0]])
        ans={}
        for key,C in charts.items():
            vals=[]
            for t in grid:
                a=self.coefficient(C,t);T=self.registered(t,q,a)[1]
                logj=.5*np.linalg.slogdet(T@T.swapaxes(1,2))[1]
                vals.append([(logsumexp(p*logj)-np.log(len(q)))/p for p in POWERS])
            values=np.asarray(vals);ans[key]=np.max(abs(values-values[0]),axis=0).tolist()
        return dict(times=len(grid),grid=[49,53],exponents=POWERS,spans=ans)

    def density_rows(self,t):
        q=base.old.points((39,43),.371)
        shapes=self.raw_shapes(t,q,True);T=shapes[0];G=T@T.swapaxes(1,2)
        Ginv=np.linalg.inv(G);log_density=.5*np.linalg.slogdet(G)[1]
        grad=np.zeros((len(q),NS))
        for i,U in enumerate(shapes[1:]):
            grad[:,-3+i]=np.einsum('pij,pik,pjk->p',Ginv,T,U-T)
        # The weak response to a material velocity is (p-1)/p times its
        # divergence under the J^p probability measure. Pure transverse shears
        # have zero divergence; period rows retain independent world loads.
        div=np.zeros((len(q),NS))
        for j,k in enumerate(base.KEYS):
            start=len(base.KEYS)*base.MODES+j*LONG
            div[:,start:start+LONG]=self.chart.longitudinal(q,j)[1]
        moments=[];rows=[]
        for p in POWERS:
            x=p*log_density
            z=logsumexp(x);w=np.exp(x-z)
            moments.append((z-np.log(len(q)))/p)
            rows.append(w@(grad+(1.-1./p)*div))
        return np.asarray(moments),np.stack(rows)


def main():
    base.OUT='the_changed_terminal_convex_hull_torus_and_globally_positive_density_charts_against_its_fixed_initial_metric.json'
    base.PAR='four_longitudinal_and_transverse_charts_and_true_terminal_world_mixtures_on_the_four_center_torus.npz'
    base.main(Movie)


if __name__=='__main__':
    main()
