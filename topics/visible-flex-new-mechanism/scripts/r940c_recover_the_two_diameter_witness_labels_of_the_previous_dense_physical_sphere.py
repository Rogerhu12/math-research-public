"""Recover actual material endpoints of the older, larger C19 phase-zero diameter chord."""
import numpy as np
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import DELTA,L,upper_static
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import UPPER
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import labels,immutable_cap,diameter
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('C19_recover_both_material_endpoints_of_the_full_older_phase_zero_diameter')
def old_chord(w,report):
    h=report['geometry'];ang=131
    data=list(labels(h['material_angle_count'],h['material_rings_parameter'],C=True))
    def rings(k,rr,pp):
        t,p=np.meshgrid(rr,pp,indexing='ij');data.append((k,t.ravel(),p.ravel()))
    pp=np.arange(ang)*2*np.pi/ang
    for k,rr in (('tube',np.unique(np.r_[np.linspace(0,L,53),.1+4.65*DELTA,.1+4.65*(1-DELTA)])),
                 ('upper',np.linspace(0,1,21)[1:]),('lower',np.linspace(0,1,24)[1:]),
                 ('upper-flat',np.linspace(1.13,1.16,5)[1:-1]),('lower-flat',np.r_[0.,np.linspace(0,.32,13)[1:-1]])):
        rings(k,rr,pp)
    rings('upper-flat',np.unique(np.r_[np.linspace(1.13,UPPER,17),1.14,1.59,1.625]),2*np.pi*np.arange(2*ang+1)/(2*ang+1))
    for z in report['final']+[report['held_out']]:
        k,t,p=z['curvature_site'];data.append((k,np.array([t]),np.array([p])))
    P=[];mat=[]
    for k,t,p in data:
        P.extend(w.six(k,t,p)[:,0]);mat.extend(zip([k]*len(t),t,p,strict=True))
    def cap(x,y):
        P.extend(upper_static(x,y)[0]);mat.extend(zip(['upper-disk']*len(x),np.hypot(x,y),np.arctan2(y,x),strict=True))
    x=immutable_cap(h['material_angle_count']);cap(x[:,0],x[:,1])
    rr,ap=np.meshgrid(np.r_[np.linspace(0,1.13,28)[1:],.035,.15,.265],pp,indexing='ij')
    cap((rr*np.cos(ap)).ravel(),(rr*np.sin(ap)).ravel())
    for cx,cy,rad in ((.15,0.,.115),(0.,0.,.002),(.012,0.,.002),(0.,.012,.002)):
        for f in (0.,.38,.76,.99):
            a=pp if f else np.zeros(1);cap(cx+f*rad*np.cos(a),cy+f*rad*np.sin(a))
    d,(i,j)=diameter(np.array(P))
    return float(d),[list(mat[i]),list(mat[j])],float(h['D0'])
