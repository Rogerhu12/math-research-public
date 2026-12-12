"""Five physical functionals, real signed focal prices and the volume along the terminal level."""
from fractions import Fraction
from functools import lru_cache

import numpy as np


def odd_factorial(n):
    result = 1
    while n>1:
        result *= n
        n -= 2
    return result


@lru_cache(None)
def sphere_average(exponent):
    if any(n%2 for n in exponent):
        return Fraction(0)
    numerator = np.prod([odd_factorial(n-1) for n in exponent],dtype=object)
    return Fraction(int(numerator),odd_factorial(sum(exponent)+1))


def energy(first,second):
    total = tuple(a+b for a,b in zip(first,second))
    value = (1+Fraction(sum(first)*sum(second),2))*sphere_average(total)
    for i in range(3):
        if first[i] and second[i]:
            x = list(total)
            x[i] -= 2
            value -= Fraction(first[i]*second[i],2)*sphere_average(tuple(x))
    return 4*np.pi*float(value)


EXP = [(0,2,2),(2,0,2),(2,2,0),(2,2,2),(4,2,2),(2,4,2),(2,2,4),(2,2,6)]
Q = np.array([[energy(a,b) for b in EXP] for a in EXP])
KERNEL = np.zeros((len(EXP),3))
KERNEL[4,0],KERNEL[5,0] = 1,-1
KERNEL[4,1],KERNEL[5,1],KERNEL[6,1] = 1,1,-2
KERNEL[7,2],KERNEL[3,2] = 1,-5/33
KERNEL = np.linalg.solve(np.linalg.cholesky(-KERNEL.T@Q@KERNEL),KERNEL.T).T


def changed(X,Xu,Xv,N,Nu,Nv,coeff,powers):
    h = np.zeros_like(N[0])
    normal = np.zeros_like(h)
    gradient = np.zeros_like(X)
    second_u,second_v = np.zeros_like(X),np.zeros_like(X)

    def term(exponents):
        return powers[0][exponents[0]]*powers[1][exponents[1]]*powers[2][exponents[2]]

    for c,ee in zip(coeff,EXP):
        if c==0:
            continue
        v = c*term(ee)
        h += v
        normal += (1-sum(ee))*v
        for i,k in enumerate(ee):
            if k==0:
                continue
            d = list(ee)
            d[i] -= 1
            gradient[i] += c*k*term(d)
            for j in range(i,3):
                if d[j]==0:
                    continue
                dd = d.copy()
                dd[j] -= 1
                entry = c*k*d[j]*term(dd)
                second_u[i] += entry*Nu[j]
                second_v[i] += entry*Nv[j]
                if i!=j:
                    second_u[j] += entry*Nu[i]
                    second_v[j] += entry*Nv[i]
    second_u -= N*np.sum(N*second_u,axis=0)
    second_v -= N*np.sum(N*second_v,axis=0)
    return X+normal*N+gradient,Xu+normal*Nu+second_u,Xv+normal*Nv+second_v


def perimeters(U,V,mesh,wr,wa):
    return np.array([4*mesh.L*np.dot(wr,np.linalg.norm(U[:,:,-1],axis=0)),
                     4*mesh.L*np.dot(wr,np.linalg.norm(U[:,:,0],axis=0)),
                     4*mesh.C*np.dot(wa,np.linalg.norm(V[:,0,:],axis=0))])


def price(X,Xu,Xv,N,Nu,Nv,A,M,H,weight,measure,settings,initial):
    mesh,wr,wa = settings['mesh'],settings['radial_weights'],settings['angular_weights']
    P = perimeters(Xu,Xv,mesh,wr,wa)
    seed = [A,M,*P] if initial is None else initial
    powers = [[np.ones_like(N[0]),N[i]] for i in range(3)]
    for i in range(3):
        for j in range(2,7):
            powers[i].append(powers[i][-1]*N[i])
    dA = []
    dV = []
    for a,b,c in EXP:
        f = powers[0][a]*powers[1][b]*powers[2][c]
        dA.append(float(2*np.sum(weight*H*f)))
        dV.append(float(np.sum(weight*f)))
    dA,dV = np.array(dA),np.array(dV)
    records = []
    for reverse in (False,True):
        goal = np.array(seed[2:])
        if reverse:
            goal[[0,1]] = goal[[1,0]]
        base = np.zeros(len(EXP))
        base[:3] = (goal-P)*4/np.pi
        base[3] = (seed[1]-M-(4*np.pi/15)*sum(base[:3]))*(105/(4*np.pi))
        delta = A+dA@base+base@Q@base-seed[0]
        b = KERNEL.T@(dA+2*Q@base)
        b2 = b@b
        disc = b2+4*delta
        record = dict(discriminant=float(disc),area_gradient_norm=float(np.sqrt(b2)),valid=False)
        if min(b2,disc)<=0:
            records.append(record)
            continue
        u = b/np.sqrt(b2)
        v = KERNEL.T@dV
        v -= u*(u@v)
        vnorm = np.linalg.norm(v)
        # dV here is the volume derivative of the unperturbed physical sphere.
        # The actual finite-turn volume after all other supports is measured below.
        factor = settings['terminal_angle']*(1-2*settings['physical_time'])**2 if reverse else 0.
        theta = factor*vnorm
        s = -2*delta*b/(b2*(1+np.sqrt(disc/b2)))
        s += .5*np.sqrt(disc)*(2*np.sin(theta/2)**2*u-np.sinc(theta/np.pi)*factor*v)
        coeff = base+KERNEL@s
        Y,U,V = changed(X,Xu,Xv,N,Nu,Nv,coeff,powers)
        measured = measure(Y,U,V)
        if measured is None:
            records.append(record)
            continue
        aa,mm,lo,hi,rin,rout,star,vertical,symmetry,volume = measured
        actual_P = perimeters(U,V,mesh,wr,wa)
        record.update(valid=True,area_residual=aa-seed[0],mean_residual=mm-seed[1],
                      period_residual=float(np.max(abs(actual_P-goal))),gram_low=lo,gram_high=hi,
                      inner_focal_radius=rin,outer_focal_radius=rout,star_support=star,
                      height_speed=vertical,mixed_symmetry=symmetry,volume=volume,
                      projected_raw_volume_gradient=vnorm,support_l1=float(sum(abs(coeff))),
                      marked_waist_gap=float(Y[0,0,0]-Y[1,0,-1]))
        records.append(record)
    return records,seed


def report(tables,times,out,level):
    import json
    full = {}
    for name,rows in tables.items():
        movie = [r[0] for r in rows]+[r[1] for r in rows[-2::-1]]
        good = [r for r in movie if r['valid']]
        keys = [k for k in (good[0] if good else movie[0]) if k!='valid']
        bounds = {k:[min(r[k] for r in good),max(r[k] for r in good)] for k in keys} if good else {}
        summary = dict(clocks=len(movie),regular_clocks=len(good),bounds=bounds)
        if movie[0]['valid'] and movie[-1]['valid']:
            summary['signed_terminal_minus_initial_volume']=movie[-1]['volume']-movie[0]['volume']
        full[name] = summary
        print('THREE MIRROR LENGTHS AREA AND MEAN ON THE PHYSICAL SPHERE',name,level,json.dumps(summary),flush=True)
    (out/f'five-true-mirror-support-prices-{level}.json').write_text(json.dumps(dict(half_time=list(times),summary=full,records=tables))+'\n')
