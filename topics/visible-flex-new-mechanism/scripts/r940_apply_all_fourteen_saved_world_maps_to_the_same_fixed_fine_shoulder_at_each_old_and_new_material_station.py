"""Apply the full saved deformation to one fixed fine-model base at both original and new material stations."""
import json
import sys
from pathlib import Path

import numpy as np
from all_soft_release import direction, MODES
from frozen_fine_carrier import FrozenCarrier, errors
from joined_material import member
from open_orbit_green import OrbitFields
from strong_polar_source import flatten_material
from six_world_pressures import set_diameter
from whole_round_green import closed_test
import complete_geometry_proposal as old


def read(root,id,name,keys=None):
    with np.load(member(root/str(id),name)) as f:
        return {k:f[k] for k in (f.files if keys is None else keys)}


def build_coefficients(root,base):
    spec={'fourier_00':base['first_ambient_coefficients']}
    original=read(root,16153354245,'three-recoverable-ambient-world-maps.npz')
    if not np.array_equal(original['modes'],np.asarray(MODES)):
        raise ArithmeticError('ambient Fourier mode order')
    for i,c in enumerate(original['coefficients'],1):
        spec[f'fourier_{i:02d}']=c
    for j in (1,2):
        spec[f'fourier_{3+j:02d}']=read(root,16151135248,
            f'accepted-smooth-ambient-coefficients-step-{j:02d}.npz',['c'])['c']
    spec['fourier_06']=read(root,16151412808,'accepted-complete-smooth-Gauss-Newton-increment.npz',['c'])['c']
    records=[(16150544759,'accepted-whole-open-physical-orbit-increment.npz')]
    for art,count in ((16154045253,2),(16154652494,5)):
        records.extend((art,f'accepted-closed-pressure-increment-step-{j:02d}.npz') for j in range(1,count+1))
    for j,(art,name) in enumerate(records,7):
        fields=read(root,art,name,['centers','radii','components','c'])
        gate=np.abs(fields['c'])>0
        for k,vec in fields.items():
            spec[f'orbit_{j:02d}_{k}']=vec[gate]
    return spec


class CompoundedCarrier:
    def __init__(self,base,spec):
        self.base=FrozenCarrier(base)
        self.fourier=[spec[f'fourier_{i:02d}'] for i in range(7)]
        self.orbits=[]
        for i in range(7,15):
            key=f'orbit_{i:02d}_'
            bank=OrbitFields(spec[key+'centers'],spec[key+'radii'],spec[key+'components'])
            self.orbits.append((bank,spec[key+'c']))

    def move(self,source):
        W=np.array(source,copy=True)
        for c in self.fourier:
            W+=direction(W,self.base.L,c)
        for bank,c in self.orbits:
            W+=bank.move(W,self.base.L,c)
        return W


def build_grid(carrier,raw,grid):
    s,tt,regs=raw['s'],raw['t'],raw['registered_s']
    y=np.unique(np.r_[np.linspace(0,.015,11+6*grid),np.linspace(.015,.03,13+6*grid)])[:-1]
    st=np.stack([carrier.strip_patch(s,yi) for yi in y])
    side=np.stack([carrier.side_patch(row,np.full(len(row),t)) for row,t in zip(regs,tt)])
    p=raw['polar_six']
    # Only registration in the regular polar chart is inverted here. The
    # actual frozen polar surface and its world derivatives are evaluated directly.
    x,z=flatten_material(p[:,0][:,[0,2]])
    top=carrier.polar_patch(x,z)
    if st.shape!=raw['strip_six'].shape or side.shape!=raw['side_six'].shape or top.shape!=p.shape:
        raise ArithmeticError(('model chart shapes',grid,st.shape,side.shape,top.shape))
    initial_checks=dict(strip=errors(st.reshape(-1,6,3),raw['strip_six'].reshape(-1,6,3)),
                        side=errors(side.reshape(-1,6,3),raw['side_six'].reshape(-1,6,3)),
                        polar=errors(top,p))
    block=np.concatenate((st.reshape(-1,6,3),side.reshape(-1,6,3),top))
    coordinates=np.vstack((np.column_stack((np.tile(s,len(y)),np.repeat(y,len(s)))),
                           np.column_stack((regs.ravel(),np.repeat(tt,len(s)))),np.column_stack((x,z))))
    return block,coordinates,initial_checks


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    base=read(root,16154273688,'fixed-fine-2048-shoulder-and-complete-analytic-base-physical-parameters.npz')
    spec=build_coefficients(root,base)
    model=CompoundedCarrier(base,spec)
    np.savez_compressed(out/'complete-fourteenth-carrier-frozen-fine-base-and-all-world-coefficients.npz',**base,**spec)
    d=9.267050948742597
    set_diameter(d)
    for grid in range(2):
        raw=read(root,16144876912,f'actual-compensated-axial-bracket-inside-the-rolling-cone-{grid}.npz',
                 ['s','t','registered_s','strip_six','side_six','polar_six'])
        oldz=read(root,16154652494,f'last-real-closed-pressure-physical-shape-{grid}.npz',
                  ['V','W6','F','L','s','strip_shape','side_shape','cap_shape','diameter_epigraph'])
        ref=read(root,16154652494,f'last-real-closed-pressure-material-load-{grid}.npz',['J'])
        if float(oldz['diameter_epigraph'])!=d or not np.array_equal(raw['s'],oldz['s']):
            raise ArithmeticError('parent registration mismatch')
        b,coord,ich=build_grid(model.base,raw,grid)
        if grid==1 and np.max([max(x) for x in ich.values()])>1e-7:
            raise ArithmeticError(('frozen fine nominal map mismatch',ich))
        pieces=[]
        for beg in range(0,len(b),12000):
            pieces.append(model.move(b[beg:beg+12000]))
        W=np.concatenate(pieces)
        fin=errors(W,oldz['W6'])
        _,_,_,marg=old.evaluate_geometry(oldz,W)
        physical=dict(V=W[:,0],W6=W,F=oldz['F'],s=oldz['s'],L=oldz['L'],
                      strip_shape=oldz['strip_shape'],side_shape=oldz['side_shape'],cap_shape=oldz['cap_shape'])
        report=dict(grid=grid,vertices=len(W),old_nominal_to_frozen_by_patch=ich,
                    old_fourteenth_to_frozen_scaled012=fin,old_fourteenth_to_frozen_position_max=float(np.max(abs(W[:,0]-oldz['V']))),
                    margins=marg.min(axis=0).tolist(),original_closed_price=float(ref['J']))
        # The previous fine vertices have already been solved. Only the coarse
        # input genuinely changes in the shoulder and gets a new forward solve.
        if grid==0:
            new=old.new_objectives(physical,W)
            physical.update(new)
            J,phi,G,rep=closed_test(physical,32,8.,5,True)
            physical.update(full_test=phi,full_load=G,full_J=J)
            report.update(new_frozen_nominal_closed_J=float(J),new_T=float(new['T']),new_I=float(new['I']),
                          physical_forward_revaluations=1,closed_report=rep)
        else:
            if fin[0]>3e-9 or fin[1]>4e-8 or fin[2]>3e-7:
                raise ArithmeticError(('fine 14 shape no longer registered',fin))
            report['physical_forward_revaluations']=0
        np.savez_compressed(out/f'single-frozen-fourteenth-carrier-material-coordinates-and-physical-jets-{grid}.npz',
                            **physical,material_two_coordinates=coord,diameter=d)
        (out/f'single-frozen-fourteenth-grid-{grid}.json').write_text(json.dumps(report,indent=2))
        print('SINGLE_FIXED_FOURTEENTH_CARRIER',json.dumps(report),flush=True)
    # Shift both material coordinates. Differentiate every ambient composition
    # on these fresh points independently of all previously saved meshes.
    s=(np.arange(709)+.376)/709*float(base['period'])
    ys=np.array([.000141,.00714,.01492,.01536,.02115,.02992])
    strip=model.base.strip_patch(np.tile(s,len(ys)),np.repeat(ys,len(s)))
    ts=(np.arange(101)+.437)/101
    side=model.base.side_patch(np.tile(s,len(ts)),np.repeat(ts,len(s)))
    a=(np.arange(233)+.371)*2*np.pi/233
    radius=np.linspace(.07001,.32,19)
    x=(radius[:,None]*np.cos(a)).ravel();z=(radius[:,None]*np.sin(a)).ravel()
    pole=model.base.polar_patch(x,z)
    sample=np.concatenate([model.move(q) for q in (strip,side,pole)])
    info=dict(W6=sample,s=s,strip_shape=(len(ys),len(s),6,3),side_shape=(len(ts),len(s),6,3),cap_shape=pole.shape)
    _,_,_,m=old.evaluate_geometry(info,sample)
    np.savez_compressed(out/'independently-shifted-fourteenth-single-model-world-two-jets.npz',W6=sample,
                        strip_s=s,strip_y=ys,side_t=ts,polar_x=x,polar_z=z)
    print('SHIFTED_FOURTEENTH_PHYSICAL_SAMPLES',len(sample),m.min(axis=0).tolist(),flush=True)


if __name__=='__main__':
    main()
