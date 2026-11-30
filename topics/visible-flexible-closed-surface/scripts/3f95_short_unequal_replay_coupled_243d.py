"""Recover and evaluate the real two-accepted 350-control position from its original job log."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('joint',HERE/'3f95_short_unequal_joint_turning_positions.py')
M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
SHA='243d30a112413d0835645324d7996f837db00790d3d536264dde1c75fc1c0224'
PARENT='db04041ae650a76a93e07ba6dea4dcf6ab6580a0544df387bf6e8537285f660a'


def recover(log):
    report=[];accepted=[]
    for line in Path(log).read_text().splitlines():
        if '{"stage":' not in line:continue
        val=json.loads(line[line.index('{"stage":'):])
        if val['stage']=='accepted':accepted.append(val['sha'])
        if val['stage']=='independent':report.append(val)
    if len(report)!=1 or accepted!=[PARENT,SHA]:raise ValueError(('accepted actual source',accepted,len(report)))
    v=report[0];c=np.asarray(v['controls'],dtype='<f8')
    if c.shape!=M.SHAPE or v['sha']!=SHA or hashlib.sha256(c.tobytes()).hexdigest()!=SHA:raise ValueError('original physical controls')
    return c


def replay(log):
    c=recover(log);s=M.N.Surface(12).s
    grid=M.Grid(s,54,63,31,.38,12)
    a,b=grid.physical(np.zeros_like(c)),grid.physical(c)
    # This signed extension uses the new even turn and the unchanged odd first-coordinate displacement.
    xx=np.array([-.407,-.357,-.301,-.252,-.169,-.12,0,.12,.169,.252,.301,.357,.407])
    yy=np.unique(np.r_[s.Y_KNOTS,np.linspace(-4*s.WIDTH,4*s.WIDTH,77),-.0096,.0096,s.H_CENTER])
    R=M.Rule(s,xx,yy,12);R.coefficient=c;gg=R.target();par=0.;maxg=0.
    for t in np.r_[0.,np.pi,np.pi*(np.arange(17)+.35)/17]:
        field,_=R.phase(t,gg);target=s.frozen_metric(xx,yy,12) if t==0. else target
        maxg=max(maxg,float(abs(s.first_form(field)[:,:,2]-target[:,:,2]).max()))
        for j,p in enumerate(field):
            d=np.array([-1.,1.,1.])*(-1. if j in (1,4) else 1.)
            par=max(par,float(abs(p-p[::-1]*d).max()))
    if not(b['peak']<a['peak'] and maxg<5e-15 and par<3e-12):
        raise ArithmeticError((a,b,maxg,par))
    return dict(original_run=46452913193,original_job=141967979366,physical_controls=SHA,raw_shape=c.shape,
                signed_field_source=hashlib.sha256(Path(M.__file__).read_bytes()).hexdigest(),
                parent=a,selected=b,independent_full_sixjet_x_reflection=par,signed_grid_G=maxg)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('log');a=p.parse_args();print(json.dumps(replay(a.log)),flush=True)
