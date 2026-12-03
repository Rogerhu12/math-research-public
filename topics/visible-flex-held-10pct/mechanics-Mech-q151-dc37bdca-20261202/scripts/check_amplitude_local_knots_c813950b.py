"""Check nonuniform material-meridian spline jets and transfers without an equilibrium solve."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from scipy.interpolate import BSpline

import amplitude_free_spline as shell
from amplitude_free_spline import (FreeShell, ORDERS, _basis, _coordinates, _meridians,
                                  _validated_meridian_nodes, _nodes_sha256)


def direct_jets(nodes, m, coef, t, tq, tqq, u):
    """Evaluate a tensor product by independent one-dimensional de Boor evaluations."""
    n = len(nodes)-1
    knots = np.r_[[-1.]*3, nodes, [1.]*3]
    cardinal = BSpline.basis_element(np.arange(5.), extrapolate=False)
    angular = u[:,None]*m/(2*np.pi)-np.arange(m)[None,:]+2
    middle = coef[3:-3].reshape(n-1,m,3)
    out = []
    for i,j in ORDERS:
        scale = m/(2*np.pi)
        period = sum(np.nan_to_num(cardinal(angular+k*m,nu=j)) for k in (-1,0,1))*scale**j
        controls = np.empty((n+3,len(u),3))
        controls[2:-2] = np.einsum('ua,iac->iuc',period,middle)
        for k,next_k,offset in [(0,1,0),(-1,-2,len(coef)-3)]:
            controls[k] = coef[offset] if not j else 0.
            controls[next_k] = (controls[k]+np.cos(u+j*np.pi/2)[:,None]*coef[offset+1]
                                +np.sin(u+j*np.pi/2)[:,None]*coef[offset+2])
        spl = BSpline(knots,controls,3)
        vals = spl(t,nu=i)
        if i==1:
            vals *= tq[:,None,None]
        if i==2:
            vals = vals*tq[:,None,None]**2+spl(t,nu=1)*tqq[:,None,None]
        out.append(vals)
    return np.array(out)


def shape(nodes, m):
    model = object.__new__(FreeShell)
    model.n_meridian,model.n_angular = len(nodes)-1,m
    model.meridian_nodes = _validated_meridian_nodes(model.n_meridian,nodes)
    model.length,model.family_order,model.n_extra,model.frame = 1.,24,28,'polar_caps'
    model.n = 3*((model.n_meridian-1)*m+6)+model.n_extra
    return model


def constructor_check(nodes):
    # Exercise the real compact map, streaming evaluator, polar gauge, material
    # ring and cache keys with small manufactured surfaces and no equilibrium.
    def sample(geometry,side,chart,q,u,family_order):
        cq=np.cos(u)[None,:]
        sq=np.sin(u)[None,:]
        radius=1.+.08*q[:,None]
        jets=np.zeros((len(q),len(u),6,3))
        jets[:,:,0,0],jets[:,:,0,1],jets[:,:,0,2]=radius*cq,radius*sq,side*(1.+q[:,None])
        jets[:,:,1,0],jets[:,:,1,1],jets[:,:,1,2]=.08*cq,.08*sq,side
        jets[:,:,2,0],jets[:,:,2,1]=-radius*sq,radius*cq
        jets[:,:,4,0],jets[:,:,4,1]=-.08*sq,.08*cq
        jets[:,:,5,0],jets[:,:,5,1]=-radius*cq,-radius*sq
        return jets,np.zeros((*jets.shape,1+family_order))
    geo=SimpleNamespace(height=150.)
    with TemporaryDirectory() as root, patch.object(shell.Q151Geometry,'from_cache',return_value=geo), patch.object(shell,'_sample',sample):
        args=dict(cache=root,size='H150',h_mm=.6,n_meridian=len(nodes)-1,n_angular=8,
                  quad=3,family_order=2,frame='polar_caps',control_n_angle=32,gauge_n_angle=32)
        mod=FreeShell(**args,meridian_nodes=nodes)
        unif=FreeShell(**args)
        assert len(list(Path(root).glob('amplitude_geometry_*.npz')))==2
        assert mod.basis_signature!=unif.basis_signature and mod.control_signature==unif.control_signature
        x=np.random.default_rng(7).normal(scale=.01,size=mod.n)
        # Include perturbed knots within a cap in this fixture, so the polar
        # rows and the uniform meridian basis genuinely differ.
        assert np.linalg.norm(mod.G-unif.G)>1e-4 and np.linalg.norm(mod.A-unif.A)>1e-4
        groups=mod.integration_rows
        expected=[]
        for side in (1,-1):
            for chart in ('shoulder','cap'):
                sel=(groups[1]==side)&(groups[2]==(chart=='cap'))
                _,cur=mod.evaluate_grid(x,chart,side,groups[0][sel],mod.integration_u)
                expected.append(cur.reshape(-1,6,3))
        combined=np.concatenate(expected)
        result=(mod.x0.ravel()+mod.position_basis@x).reshape(-1,3)
        assert np.max(np.abs(result-combined[:,0]))<1e-13
        assert np.max(np.abs(mod._jets(x)-combined[:,1:]))<1e-12
        u=2*np.pi*np.arange(32)/32
        _,cur=mod.evaluate_grid(x,'shoulder',1,np.array([0.]),u)
        measured=(cur[0,:,0,0]*np.cos(u)+cur[0,:,0,1]*np.sin(u))
        d=2*np.array([np.cos(2*u),np.sin(2*u)])@measured/len(u)
        assert np.max(np.abs(d-mod.q0-mod.A@x))<1e-13
        assert mod.polar_frame_record(np.zeros(mod.n))['rigid_orbit_rank']==6


def check():
    rng = np.random.default_rng(151)
    old = np.linspace(-1.,1.,9)
    nodes = np.sort(np.r_[old,-.125,.125])
    m = 8
    t = np.r_[nodes, rng.uniform(-1,1,20)]
    tq = .6+.3*np.cos(t)
    tqq = -.1+.2*t
    u = 2*np.pi*(np.arange(19)+.16)/19
    model = shape(nodes,m)
    coef = rng.normal(size=((model.n-model.n_extra)//3,3))
    mats = _basis(t,tq,tqq,u,len(nodes)-1,m,meridian_nodes=nodes)
    scale_error = lambda a,b: float(np.max(np.abs(a-b))/max(1.,np.max(np.abs(b))))
    exact = direct_jets(nodes,m,coef,t,tq,tqq,u)
    errors = [scale_error((mat@coef.ravel()).reshape(exact[i].shape),exact[i]) for i,mat in enumerate(mats)]
    assert max(errors)<1e-12
    uniform = _basis(t,tq,tqq,u,8,m)
    assert _validated_meridian_nodes(8,old) is None
    explicit = _basis(t,tq,tqq,u,8,m,meridian_nodes=old)
    for a,b in zip(uniform,explicit):
        assert (a!=b).nnz==0
    # Exact membership under interior knot insertion with untouched end spans.
    coarse = shape(old,m)
    x = rng.normal(size=coarse.n)
    y = model.transfer(coarse,x)
    mapped_errors = [scale_error(new@y[:-28],prior@x[:-28]) for new,prior in zip(mats,uniform)]
    assert max(mapped_errors)<2e-9 and np.array_equal(y[-28:],x[-28:])
    alt = nodes.copy()
    alt[3] += .035
    y2 = shape(alt,m).transfer(model,y)
    assert not np.array_equal(y,y2)
    # Compact quadrature must break at each trial knot on both material charts.
    for side,chart,q,w,qt,*_ in _meridians(len(nodes)-1,4,None,False,1,0,nodes):
        for element in qt.reshape(-1,4):
            assert not np.any((nodes>element.min()) & (nodes<element.max()))
        assert np.all(w>0)
    constructor_check(np.array([-1.,-.94,-.71,-.47,-.26,0.,.14,.32,.68,.91,1.]))
    return dict(constructor_compact_stream_gauge_ring_and_cache=True,status='passed',method='independent tensor-product de Boor and nested Cartesian transfer',
                units='dimensionless manufactured chart jets',orders=ORDERS,meridian_nodes=nodes.tolist(),
                nodes_sha256=_nodes_sha256(nodes),jet_relative_errors=errors,
                insertion_transfer_relative_errors=mapped_errors,uniform_exact=True,
                same_count_different_knots_reprojected=True,compact_cells_split_at_knots=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path)
    output=parser.parse_args().out
    text=json.dumps(check(),indent=2,allow_nan=False)+'\n'
    if output:
        output.write_text(text)
    print(text,end='')
