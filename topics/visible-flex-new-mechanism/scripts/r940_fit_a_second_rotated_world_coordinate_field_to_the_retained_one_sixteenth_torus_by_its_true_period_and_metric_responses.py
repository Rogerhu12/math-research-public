"""Use the actual retained first coordinate movie as input to a second, differently oriented physical world map."""
from pathlib import Path
import json
import numpy as np
from flint import arb
import three_positive_physical_coordinate_profiles as base
from selected_actual_axis_profiles_for_whole_torus_geometry import ID, ZIP, CHOICE, COEFFICIENTS
from signed_directed_quaternion_support import quadratic

INPUT=base.OUT
OUT='two_differently_oriented_physical_coordinate_layers_on_the_selected_quarter_torus.json'
PAR='second_rotated_physical_profiles_of_the_registered_torus.npz'


class FirstLayer:
    def deformed(self,t,F):
        c=sum(w*self.c[j] for j,w in base.affine.interpolate(float(t),self.knots))
        if F.shape[1]>=6:return base.deform(F,c)
        Y=F.copy()
        for a in range(3):
            x=F[:,0,a];Y[:,0,a]=base.primitive(x,c[a])
            Y[:,1:3,a]*=np.sqrt(base.evaluate(x,c[a])[0])[:,None]
        return Y

    def install(self,t,F):
        return self.deformed(t,F)@self.R.T

    def bind(self,p,model,view,ep,qrec):
        rec=json.loads((p/INPUT).read_text());idx=rec[CHOICE];item=rec['rows'][idx];self.ep=ep
        if not rec['finished'] or qrec['world']!=rec['world'] or not item['macro']['valid']:
            raise ArithmeticError('incomplete first spatial layer')
        with np.load(p/COEFFICIENTS) as z:
            self.knots=z['knots'].copy();self.ticks=z['coefficients'].copy()
            if str(z['source'])!=rec['world'] or int(z['denominator'])!=base.DEN or not np.array_equal(z['registered_sides'],item['sides']):
                raise ArithmeticError('different retained physical coefficients')
        self.c=self.ticks/base.DEN
        self.initial_upper=item['macro']['initial_diameter_upper']
        self.expansion=(1+arb(max(0,int(self.ticks[0].max())))/base.DEN).sqrt()
        self.labels,self.marks,_=base.areas.endpoints(model,ep)
        tail=[arb(int(v))/int(model.g['maps']['denominator']) for v in model.g['maps']['centers'][-1]]
        self.ends=[base.areas.epcheck.transformed(base.areas.epcheck.at(model.K[-1],q,base.reg.DEN),tail)
                   for q in ep['terminal_chord_labels']]
        gh=(25,29);B=base.reg.Basis(base.fit.points(gh),*base.reg.SH,1)
        samples=[]
        for j in (0,164,315,327,332):
            t=model.ts[j];_,P,b,_=model.state(t);F=self.deformed(t,base.reg.rational_jets(B.jets(P),b))
            T=F[:,1:3].reshape(*gh,2,3);X=F[:,0].reshape(*gh,3)
            H=base.affine.aff.Periods(T);samples.append((T,X,H,np.asarray(base.affine.parent.coordinates(H.H))))
        def response(T,X,H):
            vec=[]
            for a in range(3):
                u=T[...,a];d=u[...,None]*u[...,None,:]
                tr=np.einsum('...ij,...ji->...',H.inverse,d)
                dc=.5*tr[...,None,None]*H.C-H.density[...,None,None]*(H.inverse@d@H.inverse)
                dh=H.D.swapaxes(-1,-2)@dc@H.D
                half=.5*np.trace(np.linalg.inv(H.H)@dh,axis1=-2,axis2=-1)
                load=np.stack((dh[...,0,0]/H.H[0,0]-half,(dh[...,0,1]-H.H[0,1]*half)/np.sqrt(np.linalg.det(H.H))))
                mat=np.zeros((2,base.NA));ix,w,_=base.weights(X[...,a])
                for k in range(2):np.add.at(mat[k],ix.ravel(),(load[k,...,None]*w).ravel())
                vec.append(mat/np.prod(gh))
            return np.concatenate(vec,axis=1)
        tested=[];seen=set();best=-1.;chosen=None
        for w in (1,2):
            for x,y,z in [(1,1,0),(1,0,2),(2,1,-1),(1,-2,1),(1,2,1),(2,-1,2),(0,1,2)]:
                den=w*w+x*x+y*y+z*z
                n=np.array([[w*w+x*x-y*y-z*z,2*(x*y-z*w),2*(x*z+y*w)],
                            [2*(x*y+z*w),w*w-x*x+y*y-z*z,2*(y*z-x*w)],
                            [2*(x*z-y*w),2*(y*z+x*w),w*w-x*x-y*y+z*z]])
                if not np.array_equal(n@n.T,den*den*np.eye(3,dtype=int)):raise ArithmeticError('integer attitude')
                R=n/den;key=tuple(np.round(R,12).ravel())
                if key in seen or np.max(np.abs(R))>.999:continue
                seen.add(key)
                rows=[response(T@R.T,X@R.T,H) for T,X,H,h in samples];score=0.
                for j in range(1,len(samples)):
                    dh=samples[j][-1]-samples[0][-1];d=dh/max(1.e-12,np.linalg.norm(dh))
                    # Both the initial and the current controls are free at the genuine marked period extremum.
                    score+=float((np.linalg.norm(d@rows[j],1)+np.linalg.norm(d@rows[0],1))*np.linalg.norm(dh))
                tested.append(dict(numerator=n.tolist(),denominator=den,marked_response=score))
                if score>best:best=score;chosen=(n,den)
        if chosen is None:raise ArithmeticError('no independent three-coordinate frame')
        num,den=chosen;self.R=num/den
        ar=np.array([[arb(int(v))/den for v in row] for row in num],object)
        def first(p,k):
            return np.array([base.directed_primitive(p[a],self.ticks[k,a]) for a in range(3)],object)@ar.T
        self.marks={k:[first(v,k) for v in self.marks[k]] for k in (0,-1)}
        self.ends=[first(v,-1) for v in self.ends]
        self.metadata=dict(parent=idx,source=rec['world'],coefficient_identity=base.fit.digest(self.ticks),
                           numerator=num.tolist(),denominator=den,actual_frame_responses=tested,parent_prices=item['sides'])

    def endpoints(self,C):
        ep=self.ep;X=[]
        for k in (0,-1):
            X.append(np.array([[base.directed_primitive(x[a],C[k,a]) for a in range(3)] for x in self.marks[k]],object))
        expand=self.expansion*(1+arb(max(0,int(C[0].max())))/base.DEN).sqrt()
        D=(expand*arb(ep['raw_diameter'])).upper();sl,su=map(arb,ep['relative_scales']);signed=[]
        for row,sg in zip(ep['signed'],(1,-1)):
            ix=[self.labels.index(int(i)) for i in row['labels']]
            A,B,T=quadratic(X[0][ix].tolist(),X[1][ix].tolist(),dict(labels=list(range(len(ix))),weights=row['weights'],sign=sg))
            ratio=T/B
            val=A+B*sl**2-2*T*sl if ratio<sl else (A+B*su**2-2*T*su if ratio>su else A-T*T/B)
            signed.append((val.sqrt()/D).lower() if val>0 else arb(0))
        y=np.array([base.directed_primitive(self.ends[0][a],C[-1,a])-base.directed_primitive(self.ends[1][a],C[-1,a]) for a in range(3)],object)
        im=(arb(ep['physical_s0'][0])*(sl*(y@y).sqrt()-D)/2).lower()
        return dict(valid=bool(min(signed)>arb(3)/10 and im>0),signed=list(map(str,signed)),image=str(im),
                    initial_diameter_upper=str((expand*arb(ep['initial_physical_diameter'])).upper()),
                    initial_lipschitz_upper=str(expand.upper()))


if __name__=='__main__':
    base.OUT,base.PAR,base.ID,base.ZIP=OUT,PAR,ID,ZIP
    base.main(previous=FirstLayer())
