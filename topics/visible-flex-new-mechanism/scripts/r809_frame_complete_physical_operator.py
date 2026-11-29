"""R809. Complete real frame Jacobian, two independent physical checks and saved Householder factors.

Every evaluated side, including a failed material chart, has its own durable
receipt. A cooperating wall-clock stop leaves a single named unstarted unit.
"""
import hashlib
import numpy as np
from r785_actual_matched_pose_search import arrays
from r809_conducted_material_frame import chart_direction,one_direction


def identifier(x):
    return hashlib.sha256(np.asarray(x,dtype='<f8').tobytes()).hexdigest()


def scaling(design):
    z=np.ones(design.size);pose,mat=design.split(z)
    pose[:]=(.10,.014,.014,.014)
    order=np.r_[0,np.repeat(np.arange(1,design.k+1),2)]
    mat[:]=(.060/(1+order))[None,:,None]
    return z


def linear_structural(field,state,v):
    _,q=field.D.split(v)
    def val(i,j):
        return np.einsum('ri,uj,ijc->ruc',field.bs[i],field.modes[j],q,optimize=True)
    g=chart_direction(state['actual_coordinate'],state['actual_coordinate_r'],state['actual_coordinate_psi'],
                      val(0,0),val(1,0),val(0,1))
    d=one_direction(state['st'],*g)
    return np.stack([d[k] for k in ('G','H','J','z')])


def full_model(book,key,current,x,evaluate,field,options,steps):
    """evaluate(q,'work') returns one complete physical residual in a fixed row order."""
    sc=scaling(field.D);n=len(x);base=evaluate(x,'work')
    if not bool(base['regular']):
        raise ArithmeticError('Cannot linearize an unclosed actual working surface.')
    rows=base['rows'];columns=[]
    for i in range(n):
        def partial(col=i):
            for eps in steps:
                h=eps*sc[col];l=x.copy();r=x.copy();l[col]-=h;r[col]+=h
                lo=evaluate(l,'work');hi=evaluate(r,'work')
                if bool(lo['regular']) and bool(hi['regular']):
                    return dict(regular=np.array(True),column=(hi['rows']-lo['rows'])/(2*eps),
                                signed_step=np.array(h),normalized_step=np.array(eps),
                                endpoints=np.asarray([identifier(l),identifier(r)]))
            return dict(regular=np.array(False),index=np.array(col),original_x=x)
        out=arrays(book,key+f'_complete_column_{i}',partial)
        if not bool(out['regular']):
            return None,dict(failure='both_sides_unclosed',column=i)
        columns.append(out['column'])
    def factor(k,builder):
        return arrays(book,k,lambda:dict(R=np.linalg.qr(builder(),mode='r')))['R']
    leaf=options['qr_rows'];pieces=[]
    for lo in range(0,len(rows),leaf):
        hi=min(lo+leaf,len(rows))
        pieces.append(factor(key+f'_leaf_{lo}_{hi}',lambda lo=lo,hi=hi:
                      np.column_stack([z[lo:hi] for z in columns]+[rows[lo:hi]])))
    depth=0
    while len(pieces)>1:
        nex=[]
        for i in range(0,len(pieces),2):
            if i+1==len(pieces):nex.append(pieces[i]);continue
            nex.append(factor(key+f'_merge_{depth}_{i}',
                              lambda a=pieces[i],b=pieces[i+1]:np.vstack((a,b))))
        pieces=nex;depth+=1
    root=pieces[0]
    def decompose():
        u,s,vh=np.linalg.svd(root[:,:n],full_matrices=False)
        if s.shape!=(n,) or vh.shape!=(n,n):
            raise ArithmeticError('The complete material model has fewer rows than actual parameters.')
        co=u.T@root[:,-1]
        ds=np.vstack([-vh.T@((s/(s*s+mu*mu))*co) for mu in options['ridges']])
        return dict(x=x,scale=sc,all_s=s,all_vh=vh,all_u=u,all_rhs_coordinates=co,
                    augmented_R=root,directions=ds)
    real=arrays(book,key+'_all_singular_directions',decompose)
    for i in range(2):
        v=np.cos((i+1)*(np.arange(n)+.5));v/=np.linalg.norm(v)
        dv=v*sc;eps=options['direction_step']
        a=evaluate(x-eps*dv,'structure');b=evaluate(x+eps*dv,'structure')
        def check():
            if not (bool(a['regular']) and bool(b['regular'])):
                return dict(regular=np.array(False),direction=v)
            state={k:base[k] for k in ('actual_coordinate','actual_coordinate_r','actual_coordinate_psi')}
            state['st']={k[len('analytic_base_'):]:v for k,v in base.items() if k.startswith('analytic_base_')}
            physical=np.zeros_like(rows)
            for c,zz in zip(v,columns,strict=True):
                physical+=c*zz
            observed=(b['rows']-a['rows'])/(2*eps)
            calc=linear_structural(field,state,dv)
            ds=(b['G_H_J_z']-a['G_H_J_z'])/(2*eps)
            er=np.linalg.norm(physical-observed)/max(1.e-9,np.linalg.norm(physical))
            sr=[np.linalg.norm(w-z)/max(1.e-8,np.linalg.norm(z)) for w,z in zip(ds,calc,strict=True)]
            return dict(regular=np.array(True),direction=v,scaled_direction=dv,
                        expected_actual=physical,observed_actual=observed,
                        analytic_structural=calc,observed_structural=ds,
                        relative_physical=np.array(er),relative_structural=np.asarray(sr))
        z=arrays(book,key+f'_independent_complete_direction_{i}',check)
        if not bool(z['regular']):
            return None,dict(failure='independent_chart',direction=i)
        if max(float(z['relative_physical']),float(z['relative_structural'].max()))>options['direction_tolerance']:
            return None,dict(failure='independent_direction_tolerance',direction=i,
                physical=float(z['relative_physical']),structural=z['relative_structural'].tolist())
    return real,None
