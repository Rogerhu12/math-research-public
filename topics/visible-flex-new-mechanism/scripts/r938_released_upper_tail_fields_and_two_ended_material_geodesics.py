"""Release both complete upper end poses after the actual direct turn and measure the full material geodesics."""
import numpy as np
from r938_true_spatial_directions_on_the_complete_rounded_strip import StripSphere,columns,exponential,square
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import (
    L,W,R,START,EDGE,RAMP,material_grid,canonical,chart,tip_labels,position,ideal_metric,theta,constant,prod,compose,S)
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

class OpenUpper(StripSphere):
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
        self.labels=sorted(labels);loc={k:i for i,k in enumerate(self.labels)}
        self.ids=[loc[canonical(x)] for x in tip_labels()]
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
        self.axial={}
        for i in ids:
            # Invert these two actual face coordinates, holding material y fixed.
            J=self.material[i,1:3,:2].T
            self.axial[i]=np.linalg.solve(J,np.array([1.,0.]))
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
        row['merit']+=2.25*max(0.,best[0])+2.*max(0.,ch[1])
        return row,packet
