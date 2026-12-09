"""Use the certified curvature counterpoints and a dense continuous-extremum exchange on the same exact moment fibers."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.ndimage import maximum_filter
from canonical_joint_normal import report
from complete_fixed_moment_area import Fit,features


class Repair(Fit):
    def __init__(self,p):
        super().__init__(p)
        self.params=p
        data=json.loads((p/'directed-continuum-certificates-of-prescribed-harmonic-area-measures-and-physical-torus-tensors.json').read_text())
        self.bad=[x['certificate'].get('point_counter') for x in data]
        self.zfine=(np.indices((179,191)).reshape(2,-1).T+(.197,.371))/(179,191)
        self.zfine=np.vstack([self.zfine,*[np.array(b['numerators'])/b['denominator'] for b in self.bad if b]])
        self.fine_features=self.tensors(self.zfine)
        self.must=set(range(179*191,len(self.zfine)))

    def tensors(self,z):
        p=features(z,self.k);cs,sn=np.split(p,2,axis=1);v=np.column_stack((-sn,cs))
        k=np.vstack((self.k,self.k));w=(2*np.pi)**2*np.einsum('ki,ij,kj->k',k,self.h,k)
        return p,v*(2*np.pi*k[:,0]),v*(2*np.pi*k[:,1]),p*w

    def fields(self,c,index=None,jac=False):
        if index is None:p,x,y,lap=self.fine_features
        else:p,x,y,lap=[q[index] for q in self.fine_features]
        w=1+p@c;P=lap@c;wx=x@c;wy=y@c;grad=np.c_[wx,wy]@self.h
        num=w*P+grad[:,0]*wx+grad[:,1]*wy
        K=self.factor*num/w**3
        if not jac:return w,K
        J=(w[:,None]*lap+(P-3*num/w)[:,None]*p+2*(grad[:,0,None]*x+grad[:,1,None]*y))*((self.factor/w**3)[:,None])
        return w,K,J[:,self.ids]

    def run(self,i,out):
        q=np.load(self.params/f'positive-linear-density-with-all-forty-harmonic-moments-{i}.npz');c=q['c'].copy()
        e0=self.data(c,True)[0];baseline=float(np.max(abs(self.fields(c)[1])))
        history=[];rad=.0018
        for it in range(22):
            w,k=self.fields(c);current=float(max(abs(k)));absK=abs(k[:179*191]).reshape(179,191)
            peaks=np.flatnonzero((absK>=maximum_filter(absK,size=5,mode='wrap')) & (absK>.60))
            ids=np.unique(np.r_[np.argpartition(abs(k),-1400)[-1400:],peaks,np.array(sorted(self.must),dtype=int)])
            _,K,J=self.fields(c,ids,True)
            rows=[np.c_[np.sign(K[:,None])*J,-np.ones(len(ids))]];rhs=[-abs(K)]
            e,ww,l,h=self.data(c);lim=e0+.003
            for vals,sg,lam in ((l,1.,self.lam[:,0]),(h,-1.,self.lam[:,1])):
                v=vals.reshape(93,-1);ix=np.argpartition(v,-16,axis=1)[:,-16:]+np.arange(93)[:,None]*v.shape[1]
                ix=np.unique(np.r_[ix.ravel(),np.argpartition(vals,-650)[-650:]])
                D=sg*self.E[ix][:,self.ids]*(lam[ix]/ww[ix]**2)[:,None]
                rows.append(np.c_[D,np.zeros(len(ix))]);rhs.append(lim-vals[ix])
            iw=np.argpartition(w,350)[:350]
            rows.append(np.c_[-self.fine_features[0][iw][:,self.ids],np.zeros(len(iw))]);rhs.append(w[iw]-.26)
            lp=linprog(np.r_[np.zeros(len(self.ids)),1.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
                bounds=[(-rad,rad)]*len(self.ids)+[(0.,2.)],method='highs',options=dict(time_limit=120.))
            if not lp.success:
                history.append([it,0,current,e]);break
            best=None
            for hstep in (1.,.5,.25,.125,.0625):
                coef=c.copy();coef[self.ids]+=hstep*lp.x[:-1]
                W,KK=self.fields(coef);ee=self.data(coef)[0];kk=float(np.max(abs(KK)))
                if W.min()<=.235 or ee>lim+2e-5 or kk>=current-1.e-6:continue
                if best is None or kk<best[0]:best=kk,hstep,coef,ee,int(np.argmax(abs(KK)))
            if best is None:
                rad*=.55
                if rad<8e-6:break
                continue
            kk,hstep,c,ee,ip=best;self.must.add(ip);history.append([it,hstep,kk,ee])
            print('repairing the true missed curvature points without changing harmonic moments',i,history[-1],flush=True)
            if kk<.895:break
        w,k=self.fields(c);end=[self.data(c,True)[0],float(np.max(abs(k))),float(np.min(w))]
        np.savez_compressed(out/f'repaired-positive-linear-density-with-all-forty-harmonic-moments-{i}.npz',k=self.k,c=c,H=self.h,
            area=self.A,r=self.r,fixed_k=q['fixed_k'],target=q['target'],terminal_marks=self.terminal,history=history,final=end)
        return dict(label=i,initial=[e0,baseline],final=end,events=history,forced_integer_counterpoints=self.bad)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);m=Repair(p);rows=[]
    for i in (1,3,4):
        rows.append(m.run(i,out))
        print('new exact physical forty-moment density after full missed-point repair',i,rows[-1]['final'],flush=True)
        report(out,'curvature-repaired-area-density-torus-targets-at-fixed-forty-physical-harmonics.json',rows)


if __name__=='__main__':main()
