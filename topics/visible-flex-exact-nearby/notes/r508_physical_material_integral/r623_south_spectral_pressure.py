"""A simultaneous frequency-weighted complementary pressure for a southern P4 launch block.

The primal fields are the unchanged 355 southern trial functions. The auxiliary
pressure has two continuous endpoint values and one independent bubble per element
and Fourier coefficient. Its numerical least-squares solve only selects a trial.
All defect terms of the selected pressure are measured again with exact quadrature.
"""
import argparse
import ctypes
import json
import math
import tempfile
from pathlib import Path

import numpy as np

import r623_north_material_model_residual as prior
from r623_south_material_turn_basis import mesh

UP = 1.000001
TINY = 1e-100
ZETA = 1.276
RESERVE = .00275
GATE = 1e-6
THETA_SHARE = .20


def trial_shapes(u, width):
    f = np.column_stack((1-u,u,4*u*(1-u)))
    df = np.column_stack((-np.ones_like(u),np.ones_like(u),4-8*u))/width
    return f,df


def weighted_forms(d,c,ell,dist,small,n,top):
    # All weights are constant on each complete quadrature subinterval.
    # The last two entries belong to the separate inner L1 trace estimate.
    hz2 = (3*np.arange(n,dtype=float))**2
    if small:
        t = (GATE+1e-14)*1.2**2*(dist/.05)
        # Young separates the derivative of the reset from the derivative
        # of c*g and the value zeta*g. The full high spectrum is retained.
        return np.stack((np.full(n,UP/d),np.zeros(n),
                np.full(n,2*t*(2e4+3*top*c+ZETA)**2*UP),np.full(n,2*t*UP)))
    if ell<=0: raise ValueError("nonpositive ordinary angular reserve")
    # d|z_x+c z_theta-zeta z|^2 + ell|z_theta|^2 + RESERVE*d|z|^2.
    # A fixed fifth of ell is assigned to the value term. Another Young
    # inequality splits the angular terms c*g and inverse_theta*reset'.
    a = 1/d + 2*c*c/((1-THETA_SHARE)*ell) + ZETA**2/(RESERVE*d+THETA_SHARE*ell*hz2)
    b = np.zeros(n)
    b[1:] = 2/((1-THETA_SHARE)*ell*hz2[1:])
    return np.stack((a*UP,b*UP,np.zeros(n),np.zeros(n)))


def choose_pressure(mat, load):
    # Each nonconstant harmonic has an independent tridiagonal problem.
    # Zero correction at the outer cut preserves the original full model
    # traction there. The turning endpoint is free and has a priced pad.
    cells, nf = mat.shape[:2]
    nc = load.shape[-1]
    nodal = np.zeros((cells+1,nf,nc))
    bdiag = mat[:,:,2,2]
    if np.any(bdiag<=0): raise ValueError("bubble Gram lost positivity")
    mix = mat[:,:,2,:2]/bdiag[:,:,None]
    brhs = load[:,:,2,:]/bdiag[:,:,None]
    front = mat[:,:,:2,:2]-mat[:,:,:2,2,None]*mix[:,:,None,:]
    rhs = load[:,:,:2,:]-mat[:,:,:2,2,None]*brhs[:,:,None,:]
    diag = np.zeros((cells+1,nf))
    diag[:-1] += front[:,:,0,0]
    diag[1:] += front[:,:,1,1]
    nodal[:-1] += rhs[:,:,0]
    nodal[1:] += rhs[:,:,1]
    # Harmonic zero is fixed at zero throughout, including its bubble.
    upper = front[:,:,0,1].copy()
    for e in range(1,cells):
        if np.any(diag[e,1:]<=0): raise ValueError("invalid pressure pivot")
        ratio = upper[e,1:]/diag[e,1:]
        diag[e+1,1:] -= ratio*upper[e,1:]
        nodal[e+1,1:] -= ratio[:,None]*nodal[e,1:]
    for e in range(cells,0,-1):
        if e<cells:
            nodal[e,1:] -= upper[e,1:,None]*nodal[e+1,1:]
        if np.any(diag[e,1:]<=0): raise ValueError("invalid back substitution")
        nodal[e,1:] /= diag[e,1:,None]
    nodal[0] = 0.
    nodal[:,0] = 0.
    bubble = brhs - mix[:,:,0,None]*nodal[:-1]-mix[:,:,1,None]*nodal[1:]
    bubble[:,0] = 0.
    value = np.stack((nodal[:-1],nodal[1:],bubble),axis=2)
    if not np.isfinite(value).all(): raise ValueError("invalid pressure choice")
    return value


def read_fields(base,number):
    doc = json.loads(prior.only(base/"basis","south-material-turn-trials.json").read_text())
    path = prior.only(base/"fields",f"south-material-turn-trials-{number:02d}.npz",
                      doc["bands"][number]["sha256"])
    with np.load(path,allow_pickle=False) as f:
        nodes,ms,J,y = f["nodes"],f["modes"],f["launches"],f["coefficients"]
    if not np.array_equal(nodes,mesh()) or not np.array_equal(
            y[-1,1],np.eye(len(ms))[:,J-ms[0]]):
        raise ValueError("unexpected physical root or radial basis")
    return nodes,ms,J,y,doc["bands"][number]["sha256"]


def measure_fields(base,lib,nodes,ms,J,y):
    side = "south"
    face = prior.FACE[side]
    pad = prior.PADS[side]
    model_bank = prior.CollarBank(base/"model",nodes[0],nodes[-1])
    if sorted(model_bank.files.values())!=sorted(prior.BANK_SHA):
        raise ValueError("changed coefficient model")
    transfer = prior.real_geometry(base/"geometry",side)
    quadrature,w,integ = prior.quadrature()
    trials = len(J)
    top = int(ms[-1])+708
    nf = top+1
    n = 1<<(2*nf-1).bit_length()
    model = prior.Model(model_bank,ctypes.CDLL(str(lib.resolve())),n)
    fft = model.fft
    initial = np.zeros((trials,int(ms[-1])+1))
    initial[:,ms] = (3*prior.CAP[side]*ms[:,None]*y[0,0]).T
    prev = prior.cosgrid(fft,initial).T
    prev_err = 1e-10*1.415*np.sum(abs(initial),axis=1)+TINY
    prev_mag = np.max(abs(prev),axis=0)*UP+prev_err
    breaks = np.r_[face-np.array([GATE,.005997,.06249]),4.29]
    cells = len(nodes)-1
    mat = np.zeros((cells,nf,3,3))
    load = np.zeros((cells,nf,3,trials))
    rows = []
    near_length = 0.
    max_projection = 0.
    tmp = tempfile.TemporaryDirectory()
    for e,(a,b) in enumerate(zip(nodes,nodes[1:])):
        H,A,AA,T,TA,_ = prior.triangle(y[e],ms,b-a)
        low = max(np.max(A),np.max(T),np.max(AA),np.max(TA),np.max(H))<1e-13
        grids = None if low else prior.basis_grids(fft,y[e],ms)
        for l,r,j in prior.loop_rows(model_bank,a,b,breaks):
            width = r-l
            model.set_row(j)
            D,S,G,V,Sa,Ga = model.mag
            mp = (D*T+S*A)*UP+TINY
            mq = (V*H+Sa*T+S*TA+Ga*A+G*AA)*UP+TINY
            dist = (face-l+pad)*UP
            small = r>face-GATE
            if small: near_length+=width
            _,d,c,ell,_,_=prior.bound_coeff(model.raw,model.hdr,l,r,dist<.06249,side,transfer)
            if not small and ell<=0:
                _,d,c,ell,_,_=prior.geometry(fft,model.raw,model.hdr,l,r,side,transfer,dist<.06249)
            fees = weighted_forms(d,c,ell,dist,small,nf,top)
            u = (l-a+width*quadrature)/(b-a)
            f,df = trial_shapes(u,b-a)
            mass = (f.T*w)@f
            stiffness = (df.T*w)@df
            chosen_a = fees[0]+fees[2]
            chosen_b = fees[1]+fees[3]
            mat[e] += width*(chosen_a[:,None,None]*mass+chosen_b[:,None,None]*stiffness)
            file = None
            if low:
                inc = width*mq
                err = (mp+prev_mag+prev_err+inc)*UP+TINY
            else:
                g,newprev = prior.g_values(model,l,r,quadrature,w,integ,grids,(a,b),prev,False)
                inc = width*3e-10*mq+5e-14*(prev_mag+width*mq)+TINY
                err = (5e-10*(mp+3*width*mq)+prev_err+inc+1e-13*prev_mag)*UP+TINY
                prev = newprev
                prev_mag = np.max(abs(prev),axis=0)*UP+TINY
                # FFT selection is verified afterward by re-synthesis on the
                # complete original grid. With n>2*top every exact sampled
                # squared residual has its continuous angular integral.
                sample = g.transpose(0,2,1)
                coeff = np.fft.rfft(sample,axis=2).real[:,:,:nf]/n
                coeff[:,:,1:] *= math.sqrt(2.)
                coeff = coeff.astype(np.float32).astype(np.float64)
                rep = prior.cosgrid(fft,coeff)
                synthesis_err = 3e-10*1.415*np.sum(abs(coeff),axis=2)
                discrepancy = np.max(abs(sample-rep),axis=2)+synthesis_err
                err += (np.max(discrepancy,axis=0)+2e-13*np.max(np.sum(abs(coeff),axis=2),axis=0))*UP+TINY
                max_projection = max(max_projection,float(np.max(discrepancy)))
                coeff = coeff.transpose(0,2,1)
                file = Path(tmp.name)/f"{len(rows)}.npy"
                np.save(file,coeff.astype(np.float32),allow_pickle=False)
                load[e] += width*np.einsum("q,qa,qmj,m->maj",w,f,coeff,chosen_a,optimize=True)
            prev_err = (prev_err+inc)*(1+4e-15)+TINY
            rows.append((e,u,width,fees,err,file))
    if near_length>GATE+1e-14: raise ArithmeticError("turning strip enlarged")
    pressure = choose_pressure(mat,load)
    # Reintegrate the literal dyadic trial; conditioning of the selection
    # never enters the posterior energy. No Schur difference is subtracted.
    centers = np.zeros((4,trials,trials))
    errors = np.zeros((2,trials,trials))
    by_zone = np.zeros((8,4,trials))
    sectors = np.array([.001,.003,.01,.03,.08,.20,1.])
    for e,u,width,fees,err,file in rows:
        f,df = trial_shapes(u,nodes[e+1]-nodes[e])
        v = pressure[e]
        adj = np.einsum("qa,maj->qmj",f,v)
        adj_der = np.einsum("qa,maj->qmj",df,v)
        g = -adj if file is None else np.load(file,allow_pickle=False).astype(float)-adj
        zone = np.searchsorted(sectors,max(0.,face-(nodes[e]+np.mean(u)*(nodes[e+1]-nodes[e]))))
        for k,(ff,data) in enumerate(zip(fees,(g,adj_der,g,adj_der))):
            if not np.any(ff): continue
            x = (np.sqrt(w[:,None]*ff[None,:])[:,:,None]*data).reshape(-1,trials)
            gram = width*(x.T@x)
            centers[k] += gram
            by_zone[zone,k] += np.diag(gram)
        # Endpoint shape interpolation and its radial derivative are literal
        # operations on dyadic v. Bound their angular L2 rounding via l1.
        h = nodes[e+1]-nodes[e]
        pe = np.sum(abs(v),axis=(0,1))*3e-11*UP+TINY
        ped = 8*pe/h
        for i,(Acoef,Bcoef) in enumerate(((fees[0],fees[1]),(fees[2],fees[3]))):
            er = (math.sqrt(max(Acoef))*(err+pe)+math.sqrt(max(Bcoef))*ped)*UP+TINY
            errors[i] += width*er[:,None]*er[None,:]
    tmp.cleanup()
    # The selected pressure at FACE is extended unchanged over the tiny
    # true-root pad, with the original constant primal Dirichlet data.
    edge = pressure[-1,:,1,:]
    endp = prev+prior.cosgrid(fft,edge.T).T
    enderr=prev_err+1.415*3e-10*np.sum(abs(edge),axis=0)*UP
    return centers,errors,endp,enderr,pressure,by_zone,sectors,len(rows),near_length,max_projection


def price(base,number,lib,out):
    nodes,ms,J,y,field_sha=read_fields(base,number)
    centers,errors,endp,enderr,pressure,by_zone,sectors,quads,near_length,max_projection=measure_fields(
        base,lib,nodes,ms,J,y)
    side="south";top=int(ms[-1])+708;pad=prior.PADS[side]
    endg=endp.T@endp/len(endp)
    K = prior.material_kernels(base,0)
    with np.load(prior.only(base/"weights","installed-weights.npz",prior.WEIGHTS),allow_pickle=False) as f:
        old_nodes=f["nodes"].astype(np.longdouble)
    root=np.asarray(prior.TURN[0],dtype=np.longdouble)
    ti=np.searchsorted(old_nodes,root[0],side="right")-1
    zd,zh=prior.complement_trace(old_nodes,ti,*root)
    K=np.vstack((K,np.asarray(zd,dtype=float)*UP,np.asarray(zh,dtype=float)*UP))
    prices=[]
    ordinary=centers[0]+centers[1]
    near=centers[2]+centers[3]
    for scale in np.sqrt(K[:,J]):
        a0=max(scale);a1=max(3*J*scale);a2=max((3*J)**2*scale)
        pc=prior.spectral_upper(endg,scale)+np.linalg.norm(enderr*scale)*UP
        pd=pc+.451*a1
        pdt=3*top*pc+3e5*a1+.451*a2
        end_fee=math.sqrt(pad/.05)*pd+1.2*pad*math.sqrt(pad/.05)*(
                  3e5*a1+3*a2+10*pdt+2e4*pd+66*a0+ZETA*pd)
        vals=[prior.spectral_upper(ordinary,scale),prior.spectral_upper(near,scale),
              prior.spectral_upper(errors[0],scale,True),prior.spectral_upper(errors[1],scale,True),
              end_fee*UP+TINY]
        prices.append(vals+[sum(vals)*UP+TINY])
    out.mkdir(parents=True,exist_ok=True)
    dest=out/f"south-spectral-pressure-{number:02d}.npz"
    np.savez_compressed(dest,side=side,launches=J,kernels=K[:,J],centers=centers,errors=errors,
        pressure=pressure,zoneDiagonals=by_zone,zoneEdges=sectors,prices=prices,fieldSHA=field_sha)
    record=dict(block=number,launches=J.tolist(),quads=quads,nearLength=near_length,
        projectionAllowance=max_projection,fieldSHA=field_sha,memberSHA=prior.digest(dest),
        prices=prices,scope="signed reference model residual and true-root pad; actual coefficients and polar graph separate")
    (out/f"south-spectral-pressure-{number:02d}.json").write_text(json.dumps(record,allow_nan=False)+'\n')
    print("SOUTH_SPECTRAL_COMPLEMENTARY_PRESSURE",json.dumps(record,allow_nan=False),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("base",type=Path)
    p.add_argument("number",type=int)
    p.add_argument("lib",type=Path)
    p.add_argument("out",type=Path)
    price(**vars(p.parse_args()))
