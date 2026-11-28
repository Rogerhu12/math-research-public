#!/usr/bin/env python3
"""Independent true-metric all-chart, all-pair, complete-transfer and annular holonomy diagnostics."""
import numpy as np
from r742_tilted_disk_two_jets import J
from r808_balanced_two_caps_and_whole_graph import material
from r808_four_quarters_cauchy_full_metric import CHARTS,grids,native,field
from r808_whole_sphere_geometry_and_meshes import metric_values,cauchy,tangent_pairs,mesh,write
from r809_prebent_polynomial_waist_cap_guide_and_cauchy_coefficients import EPSILON
from r810_preloaded_central_and_full_sewing import initial_jets
from r810_joint_full_quarter_fit import jets
import r810_whole_quarter_darboux_and_plane_transport as tr

def geometry(fn,guide,pre,lev,o,path):
    charts={};largest=kmax=0.;amin=np.inf;bad=0
    for ch,s,u in grids(lev,o,True):
        costs=[]
        for i in range(0,len(s),384):
            sl=slice(i,i+384);F=fn(ch,s[sl],u[sl]);R=initial_jets(ch,s[sl],u[sl],o,pre);costs.append(metric_values(F,R))
        gr,k,a,ok,g=[np.concatenate([v[j] for v in costs]) for j in range(5)];ig,ik,ia=np.argmax(gr),np.argmax(k),np.argmin(a)
        charts[ch]=[len(s),float(gr[ig]),[s[ig],u[ig]],float(k[ik]),[s[ik],u[ik]],float(a[ia]),[s[ia],u[ia]],int(np.sum(~ok)),np.max(abs(g),axis=0)]
        largest=max(largest,float(gr[ig]));kmax=max(kmax,float(k[ik]));amin=min(amin,float(a[ia]));bad+=int(np.sum(~ok))
    F=[];R=[];addr=[]
    for ch,s,u in grids(lev,o,True,True):
        for i in range(0,len(s),384):
            sl=slice(i,i+384);F.append(fn(ch,s[sl],u[sl]));R.append(initial_jets(ch,s[sl],u[sl],o,pre));addr.extend([[ch,float(a),float(b)] for a,b in zip(s[sl],u[sl])])
    pairs=tangent_pairs(np.concatenate(F),np.concatenate(R),addr);edges=cauchy(fn,guide,lev,o)
    metrics={'max_relative_gram':largest,'max_principal_abs':kmax,'min_relative_area':amin,'unresolved_metric_points':bad,
        'chart_max_gram':[charts[k][1] for k in CHARTS],'max_cauchy_jet_mismatch':max(float(np.max(r[2])) for r in edges)}
    xtip=-3+material.end(o)[1];tip=fn('disk+',np.array([xtip]),np.array([0.]))[0,0]
    return {'phase':guide.phase,'metrics':metrics,'pairs':pairs,'held':{'fixed_cap_witness_minus_initial_Y':float(tip[1]-guide.Y0-(3*2.36*EPSILON if pre else 0.))},
        'raw':write(path,{'phase':guide.phase,'charts':charts,'pairs':pairs,'both_axial_cauchy_edges':edges})}

def endpoint(sphere,arcs,words):
    g=sphere.guide;d=g.d;L=2.36;Z=1.18;cen=[];caps=[]
    for st,a,w in zip(sphere.strips,arcs,words):
        R,pos,j=a.integrate(w,True);R0,d0,Rg,dp=a.targets(g);cen.append({'position':(pos[-1]-dp).tolist(),'frame':(R[-1]-Rg).tolist(),
            'axis_singular_values':st.svd,'minimum_flattened_width_denominator':st.minimum_D})
    for sg in (-1,1):
        pr=g.profiles[sg];q,t=pr.ends[:,1,:];p=np.r_[q[0]*g.m+q[1]*g.n,0.];end=g.Q@np.array([-Z,sg*g.Y0,0.])+d
        tang=np.r_[t[0]*g.m+t[1]*g.n,0.];R=np.column_stack((-tang,np.cross([0.,0.,1.],-tang),[0.,0.,1.]))
        caps.append({'sign':sg,'position':(p-end).tolist(),'frame':(R-g.Q).tolist()})
    return {'phase':g.phase,'max_central_position_error':max(np.linalg.norm(z['position']) for z in cen),
        'max_central_rotation_error':max(np.linalg.norm(z['frame']) for z in cen),'max_cap_pose_error':max(max(np.linalg.norm(z['position']),np.linalg.norm(z['frame'])) for z in caps),
        'center':cen,'caps':caps}

def summary(records):
    mx=('max_abs_darboux','max_overlap_jet','max_period_rotation','max_period_translation','max_destination_position','max_destination_frame','max_both_end_second_jet')
    return {**{k:max(r[k] for r in records) for k in mx},'min_q':min(r['min_q'] for r in records),'min_normal_axis':min(r['min_normal_axis'] for r in records),
        'min_source_plus_destination_normal_sum':min(r['min_source_plus_destination_normal_sum'] for r in records),
        'true_initial_positive_D_nodes':sum(r['true_initial_positive_D_nodes'] for r in records),'true_initial_negative_D_nodes':sum(r['true_initial_negative_D_nodes'] for r in records)}

def complete_transfer(fn,nt,nu,alpha,o,pre):
    # Stream the angular blocks, keeping both sets of seam data and their true angular period.
    # For a changed dense cover independent replay uses w=v.F of the single sewn spatial lift.
    s,u,ds=tr.atlas(nt,nu,o);ax=u[0,0];nh=alpha.shape[-1];modes=tr.modes(nh,ax,ds);result=[]
    for side,sg in enumerate(('+','-')):
        c='roll0'+sg;raw='round'+sg;worst=None;val=-1.;qmin=axismin=normalmin=np.inf;ep=ef=es=0.;posD=negD=0
        right=[];left=[];RR=[];dd=[]
        for start in range(0,nt,10):
            ids=slice(start,min(start+10,nt));S=s[ids];U=u[ids];F=jets(fn,c,S,U);met=tr.gram_data(raw,S,U,o,pre)
            z=tr.recover(F,met,modes,alpha[side,ids],ax);D=z['true_D'];posD+=int(np.sum(D>0));negD+=int(np.sum(D<0));v=abs(z['scalar'])
            ix=np.unravel_index(np.argmax(v),v.shape)
            if v[ix]>val:val=float(v[ix]);worst=[start+ix[0],float(S[ix]),float(U[ix]),float(z['scalar'][ix]),float(D[ix])]
            qmin=min(qmin,float(np.min(z['q'])));axismin=min(axismin,float(np.min(z['normal_axis'])));normalmin=min(normalmin,float(np.min(z['axis_sum'])))
            fx=z['field_gap'];ep=max(ep,float(np.max(tr.norm(fx[:,:,0,0]))));ef=max(ef,float(np.max(tr.norm(fx[:,:,0,1:3]))))
            es=max(es,float(np.max(tr.norm(fx[:,:,[0,-1],3:]))));f=z['developed'];right.append(f[:,[4,5,6]]);left.append(f[:,[0,1,2]])
            A=tr.frame(f[:,1,:,1],f[:,1,:,2]);B=tr.frame(f[:,5,:,1],f[:,5,:,2]);R=B@A.swapaxes(-1,-2);RR.extend(R);dd.extend(f[:,5,:,0]-tr.matvec(R,f[:,1,:,0]))
        close=np.concatenate(right)-np.roll(np.concatenate(left),-1,axis=0)
        RP=np.broadcast_to(np.eye(3),(len(ax),3,3)).copy();dP=np.zeros((len(ax),3))
        for r,d in zip(RR,dd):dP=tr.matvec(r,dP)+d;RP=r@RP
        rr=np.linalg.norm(RP-np.eye(3),axis=(1,2));dp=tr.norm(dP)
        result.append({'sign':sg,'max_abs_darboux':val,'worst_darboux_address':worst,'max_overlap_jet':float(np.max(tr.norm(close))),
            'max_period_rotation':float(np.max(rr)),'max_period_translation':float(np.max(dp)),'period_rows':np.column_stack((ax,rr,dp)),
            'max_destination_position':ep,'max_destination_frame':ef,'max_both_end_second_jet':es,'min_q':qmin,'min_normal_axis':axismin,
            'min_source_plus_destination_normal_sum':normalmin,'true_initial_positive_D_nodes':posD,'true_initial_negative_D_nodes':negD})
    return result
