#!/usr/bin/env python3
"""Actual cap-to-center material lengths, all-angle positional targets, endpoint poses, and physical shoots."""
import numpy as np
from scipy.optimize import least_squares
from r742_tilted_disk_two_jets import J
from r808_balanced_two_caps_and_whole_graph import material
from r808_whole_sphere_geometry_and_meshes import metric_values
from r810_preloaded_central_and_full_sewing import initial_jets,guide_at
import r813_signed_band_metric_and_material_frames as geo
from r822_true_width_middle_and_terminal_correction import Boundary

from r825_oriented_inside_outside_ball_constraints import between,chord_bound,R

def unit(v):return v/np.maximum(np.linalg.norm(v,axis=-1),1e-16)[...,None]

class Rays:
    def __init__(self,gc,nang,dense=False):
        self.o=gc.o;self.pre=gc.pre;o=self.o;P=4*material.quarter(o)
        s=np.sort(np.r_[np.arange(nang)*P/nang,geo.cap_clock_rays(o,self.pre),[P/4,3*P/4]])
        self.s=s=s[np.r_[True,np.diff(s)>2e-9]]
        self.off=(0.,-.12,.12,-.32,.32) if dense else (0.,-.12,.12)
        self.lens=np.empty((2,len(self.off),len(s)))
        cuts=np.array(sorted(set(material.MC)|{material.L0+.003}));x,w=material.rule(o);dh=np.diff(cuts)
        r=(cuts[:-1,None]+dh[:,None]*(1+x)/2).ravel();wt=(dh[:,None]*w/2).ravel()
        for j,sign in enumerate((-1,1)):
            for k,off in enumerate(self.off):
                S=s[:,None]+off*r[None,:]/material.T;W=sign*(material.B+r[None,:])+0*S
                F=geo.full_jets(S,W,o,self.pre);v=sign*F[...,2,:]+(off/material.T)*F[...,1,:]
                self.lens[j,k]=np.linalg.norm(v,axis=-1)@wt
        (_,nx),(_,nz)=material.section(J(s),o);self.jx=nx.v;self.jz=nz.v;self.dt=material.end(o)[1]
        g0=guide_at(0.,o,self.pre);self.ref=[initial_jets('center',s,np.full_like(s,h*material.B),o,self.pre) for h in (-1,1)]
        c0=self.caps(g0);self.error=[self.targets(c0,j)-self.ref[j][:,0] for j in (0,1)]
    def caps(self,g):
        out=[]
        for sign in (-1,1):
            out.append([geo.full_jets(self.s+z,np.full_like(self.s,sign*geo.W),self.o,self.pre,g) for z in self.off])
        return np.asarray(out)
    def axes(self,C):
        D=unit(C[1,0,:,0]-C[0,0,:,0]);T=np.stack((D[:,1],-D[:,0],0*D[:,0]),axis=-1)
        return D,T
    def targets(self,C,j):
        D,T=self.axes(C);V=self.jx[:,None]*T;V[:,2]+=self.jz
        return (C[0,0,:,0]+C[1,0,:,0])/2+(2*j-1)*material.B*D-self.dt*V
    def corrected_target(self,C,j):
        D,T=self.axes(C);err=self.error[j];v=T*err[:,0,None]+D*err[:,1,None];v[:,2]+=err[:,2]
        return self.targets(C,j)-v
    def actual(self,ob,C,raw=False):
        edge=[];balls=[];lens=[];ang=[];guide=[];gram=[];curv=[]
        for j,sign in enumerate((-1,1)):
            y=np.full_like(self.s,sign*material.B)
            F=ob.mid.free.field(self.s,y) if raw else ob.mid.field(self.s,y);edge.append(F)
            normal=unit(np.cross(F[:,1],F[:,2]));capnormal=unit(np.cross(C[j,0,:,1],C[j,0,:,2]))
            balls.append(between(F,C[j]));ang.append(np.arccos(np.clip(np.sum(normal*capnormal,axis=1),-1,1)))
            lens.append(np.linalg.norm(C[j,:,:,0]-F[None,:,0],axis=-1));guide.append(F[:,0]-self.corrected_target(C,j))
            G,K,ar,ok,M=metric_values(F,self.ref[j]);gram.append(G);curv.append(K)
        return np.array(lens)-self.lens,np.array(ang),np.array(guide),np.array(gram),np.array(curv),np.array(balls)
    def report(self,ob,C,raw=False):
        ex,an,tr,gr,ku,balls=self.actual(ob,C,raw);ii=np.unravel_index(np.argmax(ex),ex.shape)
        return {'max_corresponding_chord_excess':float(np.max(ex[:,0])),'max_material_path_chord_excess':float(np.max(ex)),
            'worst_path_address':[(-1,1)[ii[0]],self.off[ii[1]],float(self.s[ii[2]])],
            'max_endpoint_normal_angle':float(np.max(an)),'max_curve_normal_travel_excess':float(np.max(an-self.lens[:,0]/.1971)),
            'max_target_position_error':float(np.max(np.linalg.norm(tr,axis=-1))),
            'readme_radius':R,'max_intrinsic_chord_arc_deficit':float(max(0.,np.max(chord_bound(material.T,self.pre)-ex-self.lens))),'max_outer_center_inner_cap_overlap':float(max(0.,balls[...,0].max())),
            'max_inner_center_outer_cap_overlap':float(max(0.,balls[...,1].max())),
            'max_edge_relative_gram':float(np.max(gr)),'max_edge_abs_principal':float(np.max(ku))}
    def center_rows(self,ob,C,word):
        ex,an,gv,gr,ku,balls=self.actual(ob,C);H=ob.mid.half
        return np.r_[10*H.endpos,4*H.endrot.ravel(),4*np.maximum(balls,0).ravel()/np.sqrt(balls.size),
            4*np.maximum(chord_bound(material.T,self.pre)-ex-self.lens,0).ravel()/np.sqrt(ex.size),2.5*np.arcsinh(np.maximum(ex,0)).ravel()/np.sqrt(ex.size),
            1.2*np.arcsinh(np.maximum(an-self.lens[:,0]/.1971,0)).ravel()/np.sqrt(an.size),
            .14*gv.ravel()/np.sqrt(gv.size),.6*np.arcsinh(gr).ravel()/np.sqrt(gr.size),
            .12*np.arcsinh(np.maximum(ku-1/.1971,0)).ravel()/np.sqrt(ku.size),.00012*word/np.sqrt(len(word))]
    def shoot(self,g,grid,guess,budget):
        C=self.caps(g)
        if not g.phase:return np.zeros_like(guess),[0,0,0.,0.]
        def obj(w):return self.center_rows(Boundary(g,grid,w),C,w)
        ans=least_squares(obj,guess,max_nfev=budget,ftol=5e-10,xtol=5e-10,gtol=5e-10)
        return ans.x,[int(ans.status),int(ans.nfev),float(ans.cost),float(ans.optimality)]
