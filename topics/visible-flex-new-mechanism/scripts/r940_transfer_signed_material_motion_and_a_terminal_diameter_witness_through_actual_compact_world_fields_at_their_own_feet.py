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
        for rec,l in zip(self.records,self.mark):
            weights=np.array([scalar(w) for w in rec['weights']],object)
            if any(not v>0 for v in weights):raise ArithmeticError('the witness weights must be positive')
            weights/=sum(weights)
            rows=W[[self.by_id[int(i)] for i in rec['labels']]]
            midpoint=np.array([arb(float(z.mid())) for z in weights@rows],object)
            # Rigid translations allow one fixed center. The variance identity gives a second valid upper bound.
            variance=sum(w*norm_up(y-midpoint)**2 for w,y in zip(weights,rows)).upper()
            pair=sum((weights[i]*weights[j]*norm_up(rows[i]-rows[j])**2 for i in range(len(weights)) for j in range(i)),arb(0)).upper()
            cost=min(variance,pair).sqrt().upper()
            costs.append((l-cost/self.initial_lower).lower())
        loss=(norm_up(W[-1]-W[-2])/2).upper()
        return costs,(self.image-loss).lower()
