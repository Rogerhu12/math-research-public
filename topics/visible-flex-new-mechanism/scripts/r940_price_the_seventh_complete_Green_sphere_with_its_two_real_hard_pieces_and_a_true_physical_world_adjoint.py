"""Price the complete closed-sphere scalar and transpose it to the real seventh physical shape."""
import json,sys
from pathlib import Path
import numpy as np
from joined_material import member
from true_two_ends import H,solve
from whole_round_green import closed_test


def local_trial(V):
    center=np.array([1.5587621924841593,4.0092877055013005,.7023170971421324]);r=.58
    out=np.zeros_like(V)
    for sx in (-1.,1.):
        for sy in (-1.,1.):
            for sz in (-1.,1.):
                delta=V-center*np.array([sx,sy,sz])
                weight=np.maximum(0.,1-np.sum(delta*delta,axis=1)/r**2)**6
                out[:,1]+=sy*weight
    return out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for j in range(2):
        with np.load(member(root,cfg['physical_member'].format(grid=j))) as data:
            if abs(float(data['diameter_epigraph'])-cfg['parent_diameter'])>2e-12:raise ArithmeticError('wrong physical parent')
            z={k:data[k] for k in ('V','F','W6','s','u','T','I','J')}
        rows=cfg['rows'][j];extent=cfg['extent'];aliases=cfg['aliases'][j]
        J,psi,G,rep=closed_test(z,rows,extent,aliases,True)
        np.savez_compressed(out/f'new-closed-Green-sphere-pressure-{j}.npz',I=np.arange(len(z['V'])),physical_vertices=z['V'],
                            J=J,G=G,whole_upper_Riesz=psi,old_annular_J=z['J'],old_inner_T=z['T'],soft_physical_F=z['F'],
                            material_s=z['s'],report=json.dumps(rep))
        print('ACTUAL_BOTH_HARD_FILLINGS_CLOSED_SPHERE_RIESZ',j,J,rep,flush=True)
        if j==0:
            n=len(z['s']);hh=2*np.pi*H/((z['s'][1]-z['s'][0])*n);D=local_trial(z['V'])
            if np.max(abs(D[:n])) or np.max(abs(D[-n:])):raise ArithmeticError('test moved interface')
            power=float(np.sum(D*G));eps=2e-5;values=[]
            for sign in (-1.,1.):
                V=z['V']+sign*eps*D
                _,_,u,_,_=solve(V,z['F'],n,hh)
                trial=dict(z,V=V,u=u)
                value,_,_,r=closed_test(trial,rows,extent,aliases,False);values.append(value)
            fd=(values[1]-values[0])/(2*eps)
            audit=dict(power=power,centered_difference=fd,abs_error=abs(fd-power),original=J,new_values=values,eps=eps)
            (out/'true-full-sphere-pressure-finite-difference.json').write_text(json.dumps(audit,indent=2))
            print('INDEPENDENT_NEW_SHAPE_BOTH_HARD_FIELD_RESPONSE',audit,flush=True)
            if abs(fd-power)>2e-6*max(1.,abs(power)):raise ArithmeticError(('whole physical pressure differs',audit))


if __name__=='__main__':
    main()
