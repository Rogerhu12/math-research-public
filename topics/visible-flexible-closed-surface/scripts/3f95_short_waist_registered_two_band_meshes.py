"""Three meshes from the complete inverse-registered immersion at fixed material vertices."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result)
    return result


I=module('3f95_short_waist_rolled_inverse_material_observer')
E=module('3f95_strong_waist_two_band_meshes')


class Registered:
    def __init__(self,seed,field,chart):
        self.physical=E.model.Outer(seed,field)
        with np.load(chart,allow_pickle=False) as f:
            if self.physical.field_sha!=str(f['field']) or str(f['target'])!=I.D.TARGET:
                raise ValueError('wrong fixed metric or physical parent')
            self.coeff=f['map'].copy()
            self.chart=I.M.Chart(self.coeff.shape[1]+1,(self.coeff.shape[2]-1)//2,float(f['cut']))
        self.field_sha=I.sha(self.coeff)
        self.lip=I.bound(self.chart,self.coeff)
        self.max_residual=0.

    def six(self,j,t,u,h=0.,mark=True):
        t=np.atleast_1d(t);u=np.atleast_1d(u)
        jets=self.physical.six(j,t,u,h,mark)
        if j not in (0,5):
            return jets
        mask=(1-t if j==0 else t)>self.chart.cut
        ii,jj=np.nonzero(np.broadcast_to(mask[:,None],(len(t),len(u))))
        panel=self.coeff[0 if j==0 else 1]
        for off in range(0,len(ii),14):
            i=ii[off:off+14];k=jj[off:off+14]
            T,U=t[i],u[k]
            s,a=T.copy(),U.copy()
            for _ in range(12):
                disp=I.paired_map(self.chart,j,panel,s,a,h)[0]
                s=T-disp[:,0];a=U-disp[:,1]
            disp,dt,du=I.paired_map(self.chart,j,panel,s,a,h)
            self.max_residual=max(self.max_residual,max(abs(s+disp[:,0]-T)),max(abs(a+disp[:,1]-U)))
            if self.max_residual>5e-14:raise ArithmeticError('inverse material point residual')
            span=1-self.chart.cut
            rad,ang=self.chart.basis(j,s,a,h)
            rr=self.chart.bs(np.clip((s-(0 if j==0 else self.chart.cut))/span,0,1),2)[:,3:-3]/span**2
            aa=I.D.X.A.J.fs(a-h,self.chart.k,2)
            def paired(r,b):
                return np.column_stack([np.sum((r@v)*b,axis=1) for v in panel.transpose(2,0,1)])
            stt,stu,suu=paired(rr,ang[0]),paired(rad[1],ang[1]),paired(rad[0],aa)
            # Evaluate actual X(s,a) and all native first/second derivatives at paired points.
            ids=np.arange(len(i))
            p,v,w,A,B,C=[q[ids,ids] for q in self.physical.six(j,s,a,h,mark)]
            det=(1+dt[:,0])*(1+du[:,1])-dt[:,1]*du[:,0]
            st=(1+du[:,1])/det;at=-dt[:,1]/det;su=-du[:,0]/det;au=(1+dt[:,0])/det
            vt=st[:,None]*v+at[:,None]*w;vu=su[:,None]*v+au[:,None]*w
            def second(x,y,z,q):
                p1=(x*z)[:,None];p2=(x*q+y*z)[:,None];p3=(y*q)[:,None]
                H=p1*stt+p2*stu+p3*suu
                return p1*A+p2*B+p3*C-vt*H[:,0,None]-vu*H[:,1,None]
            for old,new in zip(jets,(p,vt,vu,second(st,at,st,at),second(st,at,su,au),second(su,au,su,au))):
                old[i,k]=new
        return jets


def main(o):
    field=Registered(o.seed,o.field,o.chart)
    if field.field_sha!=o.expected:
        raise ValueError('wrong material coefficient')
    o.out.mkdir(parents=True,exist_ok=True)
    # Finite position/first-derivative checks through true paired inversion.
    ds=5e-6;t=np.array([.095,.155,.45]);u=np.array([.332,.832,3.006])
    for j in [0,5]:
        v=t if j==0 else 1-t
        p,V,U,A,B,C=field.six(j,v,u,.239)
        up,down=field.six(j,v+ds,u,.239),field.six(j,v-ds,u,.239)
        right,left=field.six(j,v,u+ds,.239),field.six(j,v,u-ds,.239)
        errors=[np.max(abs((hi-lo)/(2*ds)-want)) for hi,lo,want in (
            (up[0],down[0],V),(right[0],left[0],U),(up[1],down[1],A),
            (up[2],down[2],B),(right[2],left[2],C))]
        print('paired derivative check',j,errors,flush=True)
        if max(errors)>2e-6:raise ArithmeticError('inverse tangent/second-derivative agreement')
    rows=[]
    for i in (0,50,100):
        row=E.mesh(field,o.out,np.pi*i/300,i);rows.append(row);print(json.dumps(row),flush=True)
    digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    out=dict(physical=field.physical.field_sha,chart=field.field_sha,seed=digest(o.seed),parent=digest(o.field),
             map_archive=digest(o.chart),lip=str(field.lip),inverse_residual=field.max_residual,meshes=rows)
    (o.out/'mesh-check.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for s in ('seed','field','chart','out'):p.add_argument(s,type=Path)
    p.add_argument('--expected',required=True)
    main(p.parse_args())
