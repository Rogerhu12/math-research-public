"""Release both complete upper end poses after the actual direct turn and measure the full material geodesics."""
import numpy as np
from r938_true_spatial_directions_on_the_complete_rounded_strip import StripSphere,columns,expjet as exponential,square
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import (
    L,W,R,START,EDGE,RAMP,SIGMA,hinge,material_grid,canonical,chart,tip_labels,position,ideal_metric,theta,constant,prod,compose,S)
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import ball_table

def lower_contact_mask(material):
    u,y,h=np.moveaxis(material,-1,0)
    mask=constant(np.ones(len(u)))
    for x,yy,hh in tip_labels():
        z=square((u-constant(x))/.042)+square((y-constant(yy))/.045)+square((h-constant(hh))/.045)
        mask=prod(mask,constant(1.)-exponential(-z))
    return mask

def centers():
    base=[(u,y,h,.092,.067,.066) for u in (-.39,-EDGE+RAMP/2,-.18,0.,.18,EDGE-RAMP/2,.39)
          for y in (-.095,0.,.095) for h in (-.09,0.,.09)]
    return base+[(u,y,h,.039,.050,.049) for u in (-EDGE+RAMP/2,EDGE-RAMP/2)
                 for y in (-.040,.040) for h in (-.075,.075)]

def full_partition(material):
    u,y,h=np.moveaxis(material,-1,0)
    logits=[-.5*(square((u-constant(x))/sx)+square((y-constant(yy))/sy)+square((h-constant(hh))/sh))
            for x,yy,hh,sx,sy,sh in centers()]
    bias=constant(np.max(np.stack(logits,axis=2)[:,0],axis=1))
    weights=[exponential(a-bias) for a in logits]
    total=sum(weights);v=total[:,0];inv=compose(total,1/v,-1/v**2,2/v**3)
    f=prod(lower_contact_mask(material),inv)
    return np.stack([prod(w,f) for w in weights],axis=2)

class ShearedStrong(StripSphere):
    def __init__(self,size,hot,independent=False):
        all_labels,_,_=material_grid(size,independent)
        labels=set(all_labels)
        for a,b,c,d in hot:labels.add((int(a),int(b),float(c),float(d)))
        rows=[]
        sample_y=([-.0181,-.0103,0.,.0142,.0186] if independent else [-.018,-.008,0.,.011,.018])
        radii=([.126,.147,.165,.175,.186,.217,.26,.321,.354,.362,.372,.384] if independent else
               [.11,.148,.175,.196,.239,.283,.328,.350,.362,.377,.386])
        for y in sample_y:
            for h in (-R,R):
                for x in radii:
                    a=canonical([-x,y,h]);b=canonical([x,y,h])
                    labels.update((a,b));rows.append((a,b,-x,x,y,h))
        self.rings=[];hs=np.linspace(0.,np.pi,21 if independent else 17)
        for s in np.linspace(-.29,.29,9 if independent else 7):
            ids=[]
            for a in hs:
                h=R*np.cos(a)
                y=W if a==0 or a==np.pi else W+SIGMA/2+np.sqrt((R*np.sin(a))**2-SIGMA**2/28)
                for yy in (y,-y):
                    lab=canonical([s,yy,h]);labels.add(lab);ids.append(lab)
            for h in (-R,R):
                for yy in (-.63*W,0.,.63*W):
                    lab=canonical([s,yy,h]);labels.add(lab);ids.append(lab)
            self.rings.append((s,ids))
        self.middle=canonical([0.,0.,-R]);labels.add(self.middle)
        nodes,weights=np.polynomial.legendre.leggauss(size+1)
        quad=[]
        for axis in range(3):
            for side in (-1,1):
                for i,aa in enumerate(nodes):
                    for j,bb in enumerate(nodes):
                        lab=(axis,side,float(aa),float(bb));labels.add(lab);quad.append((lab,weights[i]*weights[j]))
        self.labels=sorted(labels);loc={k:i for i,k in enumerate(self.labels)}
        self.ids=[loc[canonical(x)] for x in tip_labels()]
        self.rings=[(s,np.array([loc[k] for k in ids])) for s,ids in self.rings];self.middle=loc[self.middle]
        self.quad=np.array([loc[k] for k,w in quad]);self.weights=np.array([w for k,w in quad])
        n=192 if independent else 156
        x=(np.arange(n)+.5)/n;phi=np.arange(n)*np.pi*(3-np.sqrt(5.))
        self.directions=np.stack((-x,np.sqrt(1-x*x)*np.cos(phi),np.sqrt(1-x*x)*np.sin(phi)),axis=1)
        self.w=[self.ids[2],self.ids[3],self.ids[0]]
        self.material=chart(self.labels);self.s=np.arange(len(self.labels));self.kind='direct_strong';self.a1=1.
        self.f=position(self.material,START);self.g=self.f[:,1:3]@self.f[:,1:3].transpose(0,2,1)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g));ideal=ideal_metric(self.material,START)
        self.reference_discrepancy=float(abs(np.linalg.eigvalsh(self.W@ideal@self.W.transpose(0,2,1))-1).max())
        self.dh=self.material[:,1:3,2];old=columns(self.material);allb=full_partition(self.material)
        self.b=np.concatenate((old,allb-old),axis=2);self.nvar=self.b.shape[2];self.original_n=old.shape[2]
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]
        self.primitives={0.:self.f};self.phase=None;self.cache=None;self.compensation=None
        self.inside=np.flatnonzero(abs(self.material[:,0,1])<.008)
        self.pairs=[(loc[a],loc[b],x1,x2,y,h,(x2-x1)+h*START*(theta(np.array([x2]))[0][0]-theta(np.array([x1]))[0][0])) for a,b,x1,x2,y,h in rows]
        ids=sorted({i for i,j,*rest in self.pairs}|{j for i,j,*rest in self.pairs})
        self.axial={};self.shear=0.;self.shear_cache={};self.original={}
        self.refdensity=self.density(self.f)[0]
        for i in ids:
            # Invert these two actual face coordinates, holding material y fixed.
            J=self.material[i,1:3,:2].T
            self.axial[i]=np.linalg.solve(J,np.array([1.,0.]))
    def choose(self,shear):
        self.shear=float(shear);self.phase=None;self.cache=None
    def select(self,t):
        t=float(t)
        if self.phase==t:return
        key=(t,self.shear)
        if key not in self.shear_cache:
            if t not in self.original:self.original[t]=position(self.material,START+(1.-START)*S(t))
            X=self.original[t];Y=X.copy()
            if t and self.shear:
                lo,hi=self.ids[1],self.ids[0];mid=(X[lo,0]+X[hi,0])/2
                e=X[hi,0]-X[lo,0];e=e/np.linalg.norm(e)
                n=np.array([-e[2],0.,e[0]])
                hei=(X[:,:,0]-constant(mid[0]))*e[0]+(X[:,:,2]-constant(mid[2]))*e[2]
                width=.100;b=constant(np.ones(len(X)))-square(hei/width)
                v=np.clip(b[:,0],0.,1.)
                B=compose(b,S(v),30*v*v*(1-v)**2,60*v*(1-v)*(1-2*v))
                shift=float((X[self.middle,0]-mid)@n)+.005
                Y-=self.shear*S(t)*shift*B[:,:,None]*n
            self.shear_cache[key]=Y
        self.primitives={t:self.shear_cache[key]};self.phase=t;self.cache=None
    def density(self,Y):
        i=self.quad;e=Y[i,1];f=Y[i,2]
        cross=np.cross(e,f);area=np.linalg.norm(cross,axis=1)
        if np.any(area<=0):raise FloatingPointError('zero signed-area quadrature immersion')
        n=cross/area[:,None];H=Y[i,3:];ii=np.einsum('nij,nj->ni',H,n)
        det=ii[:,0]*ii[:,2]-ii[:,1]**2
        return det/area,area,n,ii
    def support(self,Y):
        P=Y[:,0];U=self.directions;tip=P[self.ids[:2]]@U.T
        i=np.argmin(tip,axis=0);jj=np.arange(len(U));source=np.asarray(self.ids[:2])[i]
        best=np.full(len(U),-np.inf);winner=np.zeros(len(U),dtype=int)
        for _,ids in self.rings:
            val=P[ids]@U.T;which=np.argmax(val,axis=0)
            deficit=tip[i,jj]-val[which,jj];take=deficit>best
            best=np.where(take,deficit,best);winner=np.where(take,ids[which],winner)
        return best,source,winner
    def initial_pulse(self,amount):
        xyz=np.asarray([v[:3] for v in centers()]);u,y,h=xyz.T
        q=amount*S((h+.043)/.115)*np.tanh(u/.095)
        return np.tile(np.column_stack((np.zeros_like(q),np.zeros_like(q),q)),(2,1))
    def path_rows(self,P,Y,tau,need_columns=False):
        data=[]
        for i,j,l,r,y,h,ref in self.pairs:
            d=P[j]-P[i];length=np.linalg.norm(d)
            if length<=1.e-12:continue
            e=d/length;debt=0.;total=0.;g=[];de=np.zeros(3)
            for k in (i,j):
                ix=self.axial[k];v=ix@Y[k,1:3];speed=np.linalg.norm(v)
                tangent=v/speed;c=float(np.clip(tangent@e,-1.,1.));a=float(np.arccos(c))
                total+=a;debt+=a-np.sqrt(max(0.,1-c*c))
                if need_columns:
                    perp=e-c*tangent;sp=np.linalg.norm(perp)
                    s=ix@self.b[k,1:3]
                    g.append(-(1-c)*s[:,None]*perp[None,:]/(max(1.e-10,sp)*speed))
                    de-=(1-c)*(tangent-c*e)/(max(1.e-10,sp)*length)
            use=tau*total<=ref
            cost=(length+(tau*debt if use else 0.))/ref-1.
            jac=None
            if need_columns:
                jac=(self.b[j,0]-self.b[i,0])[:,None]*e
                if use:jac+=tau*(g[0]+g[1]+(self.b[j,0]-self.b[i,0])[:,None]*de)
                jac/=ref
            data.append((cost,length/ref-1.,[l,r,y,h],float(ref),length,tau*debt if use else 0.,i,j,jac))
        return data
    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau)
        rows=self.path_rows(packet[8],packet[0],tau)
        best=max(rows,key=lambda item:item[0]);ch=max(rows,key=lambda item:item[1])
        row['largest_geodesic_endpoint_debit']=[float(best[0]),best[2],best[3],float(best[4]),float(best[5])]
        row['largest_direct_material_chord_excess']=[float(ch[1]),ch[2]]
        density,area,normal,ii=self.density(packet[0]);neg=float(np.sum(self.weights*np.maximum(-density,0.)))
        ref=float(np.sum(self.weights*np.maximum(-self.refdensity,0.)))
        diff=density-self.refdensity;idx=int(np.argmax(abs(diff)))
        row['quadrature_negative_curvature']=[neg,ref,float(.06*np.pi)]
        row['peak_gaussian_density_difference']=[float(diff[idx]),self.label(self.quad[idx])]
        gaps,_,_=self.support(packet[0]);avg=float(2*np.pi*np.mean(gaps>0))
        row['sampled_height_direction_area_and_peak']=[avg,float(max(gaps))]
        row['finite_image_diameter_drop']=float((self.D0-row['D'])/2)
        row['real_total_motion_from_strong_mother']=float(np.max(np.linalg.norm(packet[0][:,0]-self.original[self.phase][:,0],axis=1)))
        row['merit']+=.27*abs(neg-ref)/(1+ref)+.51*np.mean(abs(diff)/(1+abs(self.refdensity)))+.13*max(0.,avg-.06*np.pi)+1.8*max(0.,max(gaps))
        row['merit']+=2.25*max(0.,best[0])+2.*max(0.,ch[1])
        return row,packet
