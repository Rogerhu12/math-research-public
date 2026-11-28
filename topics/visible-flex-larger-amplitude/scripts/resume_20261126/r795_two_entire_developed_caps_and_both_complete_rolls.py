#!/usr/bin/env python3
"""R795 complete physical fields on all thirteen original charts, with one common alignment on both entire cap openings."""
import numpy as np
import r795_bour_complete_meridian_and_two_developed_nonflat_caps as b
from r795_forced_helical_central_strips_and_two_end_closure import ClosedCenter
from r742_tilted_disk_two_jets import J,cap_s7,gather
g=b.g

def frame(j):
    t=j[1]/np.linalg.norm(j[1]);n=np.cross(t,j[2]);n/=np.linalg.norm(n)
    return np.stack((t,np.cross(n,t),n),axis=-1)

class Sphere(ClosedCenter):
    def __init__(self,arcs,words,ph,o,maximum):
        super().__init__(arcs,words,ph,o);self.maximum=maximum
        x=np.array([b.label(b.BETA,o)])
        a=super().evaluate("cylinder",x,0.*x)[0];j=gather(b.strip(J(x,s=1.),J(x*0.,a=1.),ph,maximum,o),1)[0]
        self.rot=frame(a)@frame(j).T;self.offset=a[0]-self.rot@j[0]
        self.align_defect=np.max(abs(a-self.align(j[None])[0]))
    def align(self,j):
        v=np.einsum("ij,...kj->...ki",self.rot,j);v[...,0,:]+=self.offset
        return v
    def cap_extension(self,ch,a,v):
        ref=g.chart_jet(ch,a,v,0.,self.o);sign=1 if ch.endswith("+") else -1
        xyz=[J(*ref[:,:,i].T) for i in range(3)]
        y0=g.B+float(g.meridians(J(np.asarray(g.T)),0.,self.o)[0].v)
        mark=sign*xyz[1]-y0
        return self.align(gather(b.full_cap(xyz[0],xyz[2],mark,sign,self.ph,self.maximum,self.o),len(a)))
    def evaluate(self,ch,a,v):
        a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float));sh=a.shape;x=a.ravel();w=v.ravel()
        if not self.ph:return g.chart_jet(ch,a,v,0.,self.o)
        if ch.startswith("cap"):return self.cap_extension(ch,x,w).reshape(sh+(6,3))
        f=super().evaluate(ch,x,w).copy();sx=J(x,s=1.);vy=J(w,a=1.);chi=b.gate(sx,self.o)
        sign=1 if ch.endswith("+") else -1
        if ch=="cylinder":signed=vy;end=J(w*0.)
        else:
            u=vy+g.E if ch.startswith("round") else vy;signed=sign*(g.B+u)
            # Both terminal lips are the original spatial plane. The same actual cap development
            # continues across them. A noncongruent intervening angular neighborhood pays its price.
            end=cap_s7((u-(g.E+.58*g.OLD_L))/(.40*g.OLD_L))
        src=f.copy()
        def selected(j,ids):
            return J(*(np.broadcast_to(k,x.shape)[ids] for k in j.parts()))
        def add(physical,weight,ids):
            h=selected(weight,ids)
            jet=physical-src[ids]
            for i in range(3):
                z=h*J(*jet[:,:,i].T);f[ids,:,i]+=np.stack(np.broadcast_arrays(*z.parts()),axis=1)
        active=np.flatnonzero(chi.v>0.)
        if len(active):
            raw=self.align(gather(b.strip(selected(sx,active),selected(signed,active),self.ph,self.maximum,self.o),len(active)))
            add(raw,chi,active)
        edge=(1-chi)*end;tail=np.flatnonzero(edge.v>0.)
        if len(tail):add(self.cap_extension(ch,x[tail],w[tail]),edge,tail)
        return f.reshape(sh+(6,3))

def cap_cost(field,ph,maximum,o,idx):
    from solve_r787_preloaded_long_wall_full_physical_families import previous
    P=b.rib.domain(o)[0];n=(64,96,144)[idx]
    s=(np.arange(n)+.31)*P/n
    us=np.r_[np.linspace(0,g.T,33+16*idx),g.E,g.E+g.OLD_L,g.T]
    xs=np.array([b.label(v,o) for v in np.linspace(.54,.88,13+8*idx)])
    first=np.meshgrid(xs,np.linspace(-g.B,g.B,17+8*idx),indexing="ij")
    tables={"cylinder":first}
    for sg in ("+","-"):
        tables["preband"+sg]=np.meshgrid(xs,us[us<=g.E],indexing="ij")
        tables["round"+sg]=np.meshgrid(xs,us[us>=g.E]-g.E,indexing="ij")
        tables["lip"+sg]=np.meshgrid(s,np.linspace(g.OLD_L,g.L,7+2*idx),indexing="ij")
    arr=[]
    for ch,(a,v) in tables.items():
        name=ch.replace("lip","round");cur=field.evaluate(name,a,v);ref=g.chart_jet(name,a,v,0.,o)
        u0=ref[...,1,:];v0=ref[...,2,:];e=u0/np.linalg.norm(u0,axis=-1)[...,None]
        proj=np.sum(e*v0,axis=-1);du=cur[...,1,:]/np.linalg.norm(u0,axis=-1)[...,None]
        dv=(cur[...,2,:]-proj[...,None]*du)/np.linalg.norm(v0-proj[...,None]*e,axis=-1)[...,None]
        A=np.sum(du*du,axis=-1)-1;C=np.sum(dv*dv,axis=-1)-1;D=np.sum(du*dv,axis=-1)
        eig=(abs(A+C)+np.hypot(A-C,2*D))/2;j=np.unravel_index(np.argmax(eig),eig.shape)
        arr.append([ch,eig[j],a[j],v[j],float(np.max(abs(A))),float(np.max(abs(D))),float(np.max(abs(C)))])
    costs={"phase":ph,"maximum_latitude":maximum,"rows":arr,"alignment_sixjet_error":float(field.align_defect),
           "alignment_rotation":field.rot.tolist(),"alignment_displacement":field.offset.tolist()}
    if ph in (0.,.90):
        # Actual full cap positions, including interior graph islands, not only matched generator ends.
        das=previous.atlas(idx,ph,o);r0=[];zs={}
        for sg in ("+","-"):
            group=[]
            for kind in ("cap","cap-normal","cap-cartesian","cap-island"):
                ch=kind+sg;a,v=das[ch];j=field.evaluate(ch,a,v);ref=g.chart_jet(ch,a,v,0.,o)
                pts=j[...,0,:].reshape(-1,3);group.append(pts)
                r0.append([ch,int(len(pts)),float(np.min(pts[:,1])),float(np.max(pts[:,1])),
                           float(np.max(np.linalg.norm(j[...,0,:]-ref[...,0,:],axis=-1)))])
            zs[sg]=np.concatenate(group)
        costs["cap_chart_y_ranges_and_true_material_displacement"]=r0
        axis=field.rot[:,1];costs["two_caps_projection_gap_common_placed_axis"]=float(np.min(zs["+"]@axis)-np.max(zs["-"]@axis))
    return costs
