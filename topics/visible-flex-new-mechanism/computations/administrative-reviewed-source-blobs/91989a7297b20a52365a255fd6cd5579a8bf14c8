"""Actual compact spatial fields fitted to the reference and to the two ends of an ordered contact."""
from types import SimpleNamespace
import numpy as np
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,I,box
from r935_positive_material_time_denominator_and_true_projective_spatial_jets import product
from r940b_two_independent_physical_legs_from_actual_integrable_projective_trajectories import Shell,clock,sphere_modes
from r940b_certify_two_separately_moving_projective_end_surfaces_and_their_true_chord import Endpoint


def anchors(report,side):
    snapshots=report['baseline_finite']
    rows=[s for grid in snapshots for s in grid['phases'] if s['leg']==side]
    output=[]
    for kind,name,neg in [('ball','ball_gap',False),('curvature','curvature_ratio',True),('gram','eta',True)]:
        ranked=sorted(rows,key=lambda p:p[name],reverse=neg)
        chosen=[]
        for row in ranked:
            labels=(row['ball_pair'][1:3] if kind=='ball' else [row['curvature_label']] if kind=='curvature'
                    else [row['worst_grams'][0]['label']])
            if kind=='ball' and np.linalg.norm(np.subtract(*labels))<.04:continue
            if any(float(np.linalg.norm(np.subtract(labels[0],old)))<.20 for old in chosen):continue
            for j,n in enumerate(labels):
                output.append(dict(kind=kind,angle=row['angle'],label=n,side=side,
                    other=(labels[1-j] if kind=='ball' else None),sign=(row['ball_pair'][0] if kind=='ball' else 0),
                    partner=(j==1),measured=row[name]))
            chosen.append(labels[0])
            if len(chosen)>=2:break
    return output


def frame(T):
    a=T[0]/np.linalg.norm(T[0]);n=np.cross(T[0],T[1]);n/=np.linalg.norm(n)
    return np.stack([a,np.cross(n,a),n])


def make_patches(shell,sites,old_q,tau):
    labels=shell.chart.labels;items=[]
    for row in sites:
        center=np.asarray(row['label']);i=int(np.linalg.norm(labels-center,axis=1).argmin())
        if np.linalg.norm(labels[i]-center)>1.e-9:raise ValueError('the actual peak is missing from the material chart')
        Y=shell.state(float(row['angle']),old_q,False).X
        X=shell.chart.X[i]
        e=sphere_modes(center[None])[:,:,:4][0,1:3,1:]
        rotation=frame(X[1:3]).T@frame(Y[i,1:3])
        delta=X@rotation-Y[i]
        normal=frame(Y[i,1:3])[-1];force=normal.copy()
        if row['other'] is not None:
            j=int(np.linalg.norm(labels-row['other'],axis=1).argmin())
            if np.linalg.norm(labels[j]-row['other'])>1.e-9:raise ValueError('ordered partner missing from material chart')
            u,v=(j,i) if row['partner'] else (i,j)
            force=Y[v,0]-Y[u,0]-row['sign']*tau*frame(Y[u,1:3])[-1]
            if np.linalg.norm(force)>1.e-9:force=force/np.linalg.norm(force)
            else:force=normal.copy()
            if not row['partner']:force=-force
        # Scalar coordinates x,y are the material tangent coordinates of the
        # embedded round sphere. Their spherical covariant Hessians vanish at
        # an exact unit centre; the actual global polynomial supplies all jets.
        coeff=np.zeros((3,6,3))
        coeff[0,1:3]=delta[1:3]
        coeff[1,3:]=delta[3:]*np.array([.5,1.,.5])[:,None]
        coeff[2,0]=force
        items.append(dict(anchor=row,axes=e.tolist(),center=center.tolist(),coeff=coeff.tolist()))
    return items


def basis(n,patches,radius):
    spatial=sphere_modes(n)[:,:,1:4];columns=[]
    for site in patches:
        diff=spatial.copy();diff[:,0]-=site['center']
        local=diff@np.asarray(site['axes']).T
        one=np.zeros((len(n),6));one[:,0]=1.
        weight=one-sum(product(diff[:,:,i],diff[:,:,i]) for i in range(3))/radius**2
        live=weight[:,0]>0.
        weight[~live]=0.
        weight=product(weight,weight);weight=product(weight,weight)
        x,y=local.transpose(2,0,1)
        poly=np.stack([one,x,y,product(x,x),product(x,y),product(y,y)],axis=2)
        for c in site['coeff']:columns.append(product(weight,poly@np.asarray(c)))
    return np.stack(columns,axis=3)


class PatchedShell(Shell):
    def __init__(self,old,patches,radius,width):
        self.__dict__.update(old.__dict__)
        self.base_local=old.local;self.old=old;P=basis(self.chart.labels,patches,radius)
        self.fields=np.pad(P,((0,0),(0,0),(0,0),(0,width-P.shape[-1])))
        self.local=self.base_local+width;self.size=4*self.local

    def arrays(self,t):
        y,F,w=self.old.arrays(t)
        return y,np.concatenate([F,self.fields],axis=3),w

    def state(self,t,c,derivative):
        if derivative:return super().state(t,c,True)
        z=c.reshape(2,2,self.local)
        v=self.old.state(t,z[:,:,:self.base_local].flatten(),False)
        X=v.X+self.fields@(clock(t)@z[self.side,:,self.base_local:])
        return SimpleNamespace(X=X,L=v.L,labels=v.labels,weights=v.weights,six=lambda unused:X)


class PatchedEnd(Endpoint):
    def __init__(self,home,others,c,side,patches,radius,old_width):
        z=c.reshape(2,2,-1)
        super().__init__(home,others,z[:,:,:old_width].flatten(),side)
        self.radius=F(radius);self.patches=[]
        for j,site in enumerate(patches):
            gain=z[side,0,old_width+3*j:old_width+3*j+3]
            if not np.any(gain):continue
            # The rational sum is formed before rounding; binary spatial
            # coefficients and the three independent binary physical gains are exact inputs.
            co=[[sum(F(g)*F(s[k][i]) for s,g in zip(site['coeff'],gain)) for i in range(3)] for k in range(6)]
            self.patches.append((list(map(F,site['center'])),[[F(a) for a in y] for y in site['axes']],co))

    def position(self,rad,trig):
        y=super().position(rad,trig)
        if not self.patches:return y
        z,length,_=rad;n=[length*trig[1][0],length*trig[1][1],z]
        for center,axes,co in self.patches:
            diff=[u-v for u,v in zip(n,center)]
            s=1-sum(v.sq() for v in diff)*(1/(self.radius*self.radius))
            if s.b<=0:continue
            w=I(max(0,s.a)**4,max(0,s.b)**4)
            a,b=[sum(t*v for t,v in zip(axis,diff)) for axis in axes]
            P=[I(1),a,b,a.sq(),a*b,b.sq()]
            for i in range(3):
                d=y[i]+w*sum(t*c[i] for t,c in zip(P,co))
                y[i]=box(d.a,d.b)
        return y
