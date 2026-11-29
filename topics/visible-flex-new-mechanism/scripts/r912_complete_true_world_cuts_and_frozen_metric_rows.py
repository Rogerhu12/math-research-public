"""All material and original-world cut observations on the same complete R912 annulus."""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import anchors,seam_debit
from r912_entire_displaced_and_folded_closed_shell_observations import hard_blocks,maxrows,selected
from r912_displaced_circular_meridian_and_folded_sheet import END,T


def read(W,par,x,p,opt,ind):
    xx,pp=np.meshgrid(x,p,indexing='ij')
    f,m=W.scored(par,xx,pp)
    # A shifted physical angle grid distinguishes these labels from the sampling grid,
    # including where both tables ask for the same meridian endpoint.
    nc=opt['cut_angles'][int(ind)]
    ph=(np.arange(nc)+.3681)*2*np.pi/nc
    rt,rp=np.meshgrid(anchors(),ph,indexing='ij')
    field=W.field(par)
    invkey=[W.tag(par),aid(rt),aid(rp)]
    ct,ca=W.book.unit('R912_complete_two_positive_material_inverses_at_original_cuts',invkey,
                      lambda:field.physical_marks(rt,rp))
    cf,cm=W.scored(par,ct,ca)
    key=[W.tag(par),aid(x),aid(p),nc,aid(ct),aid(ca)]
    fixed=W.book.unit('R912_entire_two_fixed_metric_wings_on_one_grid',
           [W.identity,aid(p),opt['hard_orders'][int(ind)],W.b],lambda:hard_blocks(p,opt['hard_orders'][int(ind)],W.b))
    seams=W.book.unit('R912_both_hard_material_jets_on_the_same_full_target',key,lambda:seam_debit(field,p))
    def assemble():
        # Seven actual curves crossing the whole connector, with material angle
        # p0+a sin(pi*t/END). Each speed uses the composed material derivatives.
        return dict(six=f['six'],metric=m,csix=cf['six'],cut=cm,seams=seams,
            cut_material_t=ct,cut_material_phi=ca,cut_raw_t=rt,cut_raw_theta=rp,
            cut_roundtrip=float(max(np.max(abs(cf['raw_t']-rt)),np.max(abs(cf['theta']-rp)))),
            area=f['area'],min_area=float(min(np.min(f['area']),np.min(cf['area']))),
            chart_lower=field.floor)
    v=W.book.unit('R912_all_actual_material_and_inverse_raw_cut_six_and_gram',key,assemble)
    if not np.isfinite(v['cut_roundtrip']) or v['cut_roundtrip']>2.e-10:
        raise ValueError('raw and material coordinates failed to invert on true cuts')
    ts=np.broadcast_to(x[:,None],(len(x),7));p0=2*np.pi*np.arange(7)/7
    amp=np.array([0.,0.,0.,.26,-.4,.65,-.8])
    ps=p0+amp*np.sin(np.pi*ts/END)
    pf,pg=W.scored(par,ts,ps)
    def paths():
        slope=amp*np.pi/END*np.cos(np.pi*ts/END)
        U=pf['six'][...,1,:]+slope[...,None]*pf['six'][...,2,:]
        G=pg['target'];des=np.sqrt(G[...,0,0]+2*slope*G[...,0,1]+slope**2*G[...,1,1])
        base=np.linalg.norm(U,axis=-1)
        dl=np.trapezoid(base,x,axis=0);ml=np.trapezoid(des,x,axis=0)
        dist=np.linalg.norm(pf['six'][-1,:,0,:]-pf['six'][0,:,0,:],axis=-1)
        return dict(ratio=dl/ml-1.,world=dl,target=ml,true_world_chord=dist,
                    line_element=base,target_line_element=des,t=ts,phi=ps)
    vals=W.book.unit('R912_seven_whole_paths_in_the_actual_connector_and_unchanged_metric',key,paths)
    return dict(**v,paths=vals,hard=fixed)

def geometry(W,par,x,p,v,opt,ind):
    nr=opt['hard_orders'][int(ind)];front,end=v['hard']
    key=[W.tag(par),aid(x),aid(p),nr,aid(v['cut_material_t']),aid(v['cut_material_phi'])]
    return W.book.unit('R912_both_signs_and_orders_on_the_whole_real_shell',key,
                       lambda:maxrows(front,v['six'],end,v['csix']))

def residual(v,g,mask,opt):
    a=v['metric']['rows'];c=v['cut']['rows'];path=v['paths']['ratio']
    front,end=v['hard']
    b=selected(front,v['six'],end,v['csix'],g)
    w=opt['weights']
    # Flatten all three true components at all points. No angular mean subtraction.
    row=np.concatenate((a.ravel()/np.sqrt(a.size),w['cut']*c.ravel()/np.sqrt(c.size),
                    w['geometry']*b,w['paths']*path/np.sqrt(len(path))))
    return row,True

def summary(v,g,opt):
    r,_=residual(v,g,None,opt)
    return dict(eta=v['metric']['eta'],eta_cut=v['cut']['eta'],
        worst=max(v['metric']['eta'],v['cut']['eta']),rms=v['metric']['rms'],
        component_peak=np.max(abs(v['metric']['rows']),axis=(0,1)).tolist(),
        peak_index=list(map(int,np.unravel_index(np.abs(v['metric']['rows']).argmax(),v['metric']['rows'].shape))),
        physical=g['violation'],seams=np.max(abs(v['seams']),axis=(1,2,3)).tolist(),
        complete_nonlinear_merit=float(np.linalg.norm(r)),path_error=float(np.max(abs(v['paths']['ratio']))),
        min_area=v['min_area'],whole_chart_lower=v['chart_lower'],cut_debit=v['cut_roundtrip'],
        whole_shell_continuous=False)
