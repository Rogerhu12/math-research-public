"""Directed sparse endpoint estimates for compact terminal fields on the registered product torus."""
import numpy as np
from flint import arb
from certify_complete_areas_and_material_motion import a as scalar
from endpoint_conformal_proof import mapped_endpoint,transformed,at,DEN,BDEN
from joint_period_physical_torus_step import points


def enclosure(lo,hi):
    lo,hi=lo.lower(),hi.upper()
    return (lo+hi)/2+arb(0,((hi-lo)/2).upper())


def norm_up(x):
    return sum(abs(v).upper()**2 for v in x).sqrt().upper()


def displacements(Y,centers,center_den,R,coefs,den):
    R=arb(float(R));outputs=[]
    for row in Y:
        v=np.array([arb(0),arb(0),arb(0)],object)
        for center,coef in zip(centers,coefs):
            if not np.any(coef):continue
            c=np.array([arb(int(q))/center_den for q in center],object);delta=row-c
            z=1-sum(vv**2 for vv in delta)/R**2
            upper=z.upper()
            if upper<=0:continue
            lower=z.lower();eta=enclosure(lower if lower>0 else arb(0),upper)**4
            a,b,d,h,k,l=[arb(int(q))/den for q in coef]
            B=np.array([[a,h,k],[h,b,l],[k,l,d]],object)
            v+=(delta@B)*eta
        outputs.append(v)
    return np.array(outputs,object)


def signed_support(matrix,sign):
    """Upper bound the three-dimensional orthogonal support, also at repeated singular values."""
    C=matrix.copy();C[-1]*=int(sign)
    tr=C.trace();v=[C[1,2]-C[2,1],C[2,0]-C[0,2],C[0,1]-C[1,0]]
    K=np.zeros((4,4),object);K[0,0]=tr;K[0,1:]=v;K[1:,0]=v
    K[1:,1:]=C+C.T-np.eye(3,dtype=object)*tr
    _,u=np.linalg.eigh(np.array([[float(q.mid()) for q in row] for row in K],dtype=float))
    U=np.array([[arb(float(q)) for q in row] for row in u],object)
    H=U.T@K@U;G=U.T@U
    upper=max((H[i,i]+sum(abs(H[i,j]) for j in range(4) if i!=j)).upper() for i in range(4))
    lower=min((G[i,i]-sum(abs(G[i,j]) for j in range(4) if i!=j)).lower() for i in range(4))
    if not lower>0:raise ArithmeticError('singular quaternion coordinate enclosure')
    return (max(arb(0),upper)/lower).upper()


def dot(x,y):return sum((a*b for a,b in zip(x,y)),arb(0))


class Anchors:
    def __init__(self,actual,terminal_scales,mark,image,initial_lower,stored_error=0):
        # actual is the retained integer quintic carrier before its terminal positive similarities.
        proof=actual.proof;g=actual.g;K=actual.K[-1]
        self.mark=list(map(arb,mark));self.image=arb(image);self.initial_lower=arb(initial_lower)
        self.records=proof['signed']
        ids=sorted({int(i) for row in self.records for i in row['labels']})
        if not set(ids).issubset(g['locks'].labels):raise ArithmeticError('some signed labels move under an added material shear')
        self.by_id={v:i for i,v in enumerate(ids)}
        labels=points((25,29))[ids]
        C=g['c'];chart=g['chart'];maps=g['maps']
        mats=[layer[-1] for layer in chart['layers']]+[C['chart'][g['ix']][-1]]
        den=[int(chart['denominator'])]*len(chart['layers'])+[int(C['chart_denominator'])]
        if int(maps['denominator'])!=BDEN:raise ArithmeticError('different conformal map denominator')
        b=[arb(int(v))/BDEN for v in maps['centers'][-1]]
        mats0=[layer[0] for layer in chart['layers']]+[C['chart'][g['ix']][0]]
        b0=[arb(int(v))/BDEN for v in maps['centers'][0]]
        self.initial_upper=arb(proof['initial_physical_diameter']).upper()
        x0=[transformed(mapped_endpoint(actual.K[0],q,mats0,den,g['f']['registered_shift'][0]),b0) for q in labels]
        sl0,su0=map(arb,proof['physical_s0']);self.X=np.array(x0,object)*enclosure(sl0,su0)
        self.raw=[transformed(mapped_endpoint(K,q,mats,den,g['f']['registered_shift'][-1]),b) for q in labels]
        self.raw.extend(transformed(at(K,q,DEN),b) for q in proof['terminal_chord_labels'])
        low,high=map(arb,proof['physical_s0']);left,right=map(arb,proof['relative_scales'])
        scale=enclosure(low*left,high*right)
        for ticks,div in terminal_scales:
            if int(ticks[0])!=0:raise ArithmeticError('the interval coordinates assume a terminal similarity')
            scale*=arb(int(ticks[1]))/int(div)
        self.Y=np.array(self.raw,object)*scale
        err=arb(stored_error).upper()
        if not err>=0:raise ArithmeticError('bad previous displacement')
        if err>0:
            self.Y=np.array([[x+arb(0,err) for x in y] for y in self.Y],object)

    def bounds(self,centers,center_den,radius,ticks,den):
        W=displacements(self.Y,centers,center_den,radius,ticks,den)
        costs=[]
        for sign,rec,l in zip((1,-1),self.records,self.mark):
            weights=np.array([scalar(w) for w in rec['weights']],object)
            if any(not v>0 for v in weights):raise ArithmeticError('the witness weights must be positive')
            weights/=sum(weights)
            rows=W[[self.by_id[int(i)] for i in rec['labels']]]
            midpoint=np.array([arb(float(z.mid())) for z in weights@rows],object)
            # Rigid translations allow one fixed center. The variance identity gives a second valid upper bound.
            variance=sum(w*norm_up(y-midpoint)**2 for w,y in zip(weights,rows)).upper()
            pair=sum((weights[i]*weights[j]*norm_up(rows[i]-rows[j])**2 for i in range(len(weights)) for j in range(i)),arb(0)).upper()
            cost=min(variance,pair).sqrt().upper()
            index=[self.by_id[int(i)] for i in rec['labels']]
            X=self.X[index];Y=self.Y[index];cov=np.full((3,3),arb(0),dtype=object)
            energy=arb(0)
            for i in range(len(index)):
                for j in range(i):
                    dw=rows[i]-rows[j];w=weights[i]*weights[j]
                    energy+=w*(2*dot(Y[i]-Y[j],dw)+dot(dw,dw))
                    cov+=np.outer(X[i]-X[j],dw)*w
            gain=(energy-2*signed_support(cov,sign)).lower()
            scale=self.initial_upper if gain>0 else self.initial_lower
            improved=(l*l+gain/(scale*scale)).lower()
            direct=improved.sqrt().lower() if improved>0 else arb(0)
            costs.append(max((l-cost/self.initial_lower).lower(),direct))
        loss=(norm_up(W[-1]-W[-2])/2).upper()
        chord=self.Y[-1]+W[-1]-self.Y[-2]-W[-2]
        direct=(sum((max(arb(0),abs(q).lower())**2 for q in chord),arb(0)).sqrt()-self.initial_upper)/2
        return costs,max((self.image-loss).lower(),direct.lower())
