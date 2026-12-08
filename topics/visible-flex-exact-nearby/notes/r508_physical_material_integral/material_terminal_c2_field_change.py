"""Price the field change and the complete local radial loss on three reconstructed trials."""
import argparse
import base64
import hashlib
import zlib
import json
from pathlib import Path
import numpy as np
from material_terminal_matched_endpoint import read_weight
from material_terminal_load_budget import radial_file
from material_terminal_wave_energy import digest
from r602_c2_meridian_frames import coefficients, field_parts

OLD = "e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848"
POST = "fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff"
MID = "7f5a394173eecb0a890d3274d69e83fc7491c33fc8bcc2f48122a373b3ce89a0"


def run(o):
    rd=radial_file(o.radial)
    if digest(o.midpoint)!=MID:raise ValueError("different true zero-end majorant")
    H=read_weight(o.midpoint,b"MIDN0001",23,rd).reshape(4119,7,3)
    trace=json.loads((o.trace/"summary.json").read_text())
    physical=json.loads((o.physical/"summary.json").read_text())
    for name in ("nodes.npy","values.npy","parameters.npy"):
        if digest(o.trace/name)!=trace["files"][name]:raise ValueError("changed nodal trial")
    if physical["traceSHA"]!=trace["files"]["values.npy"]:raise ValueError("different C2 trial")
    comp=o.physical/"component-norms.npy"
    if digest(comp)!=physical["files"][comp.name]:raise ValueError("changed trial norm")
    C=np.load(comp,allow_pickle=False)
    values=np.load(o.trace/"values.npy",mmap_mode="r",allow_pickle=False)
    par=np.abs(np.load(o.trace/"parameters.npy",allow_pickle=False))
    grid=np.load(o.trace/"nodes.npy",allow_pickle=False)
    if not np.array_equal(rd[:,0],grid[:-1]) or not np.array_equal(rd[:,1],grid[1:]):
        raise ValueError("different physical radial spaces")
    if C.shape!=(4119,2,3,3,3) or not np.all(np.isfinite(C)) or np.any(C<0):
        raise ValueError("incomplete directed field components")
    j2=(3*np.arange(355))**2
    m=np.where(j2,.5,1.)
    bank=np.empty((4119,4));rad=np.empty((4119,3))
    endpoint=np.zeros_like(values);endpoint_radius=np.zeros_like(values)
    bubbles=np.zeros(3)
    pos=0
    for first,folder,record in field_parts(o.interiors):
        end=record["end"]
        if pos!=first or record["nodalTraceSHA"]!=physical["traceSHA"]:
            raise ValueError("missing or mismatched interval")
        for name,key in (("reference-radii.npy","referenceRadiusSHA"),("interiors.npy","interiorSha256"),
                         ("endpoint-residuals.npy","endpointResidualSHA"),("endpoint-radius.npy","endpointRadiusSHA"),
                         ("retained-bubble-squares.npy","retainedBubbleSHA")):
            if digest(folder/name)!=record[key]:raise ValueError("different interior data")
        e=np.load(folder/"endpoint-residuals.npy",allow_pickle=False)
        endpoint[first:end+1]+=e
        endpoint_radius[first:end+1]+=abs(e)*2e-14+np.load(folder/"endpoint-radius.npy",allow_pickle=False)
        bubbles+=np.sum(np.load(folder/"retained-bubble-squares.npy",allow_pickle=False),axis=0)
        bank[first:end]=np.load(folder/"reference-radii.npy",allow_pickle=False)[:,:4]
        z=np.load(folder/"interiors.npy",mmap_mode="r",allow_pickle=False)
        for i in range(first,end):
            raw=coefficients(values,i,z,first)
            # Exact dyadic endpoints. The allowance covers loss of relative
            # accuracy of a small sum or difference of the two heights.
            b=np.abs(raw).copy()
            tail=5e-15*(b[0]+b[1])+1e-145
            b[0]=abs((raw[0]+raw[1])*.5)+tail
            b[1]=abs((raw[1]-raw[0])*.5)+tail
            M=(H[i,:,0,None]+(H[i,:,1,None]+H[i,:,2,None]*j2)*j2)*m
            rad[i]=np.sum(M[:,:,None]*b*b,axis=(0,1))*(1+2e-11)+1e-145
        pos=end
    if pos!=4119:raise ValueError("incomplete source trial cover")
    width=np.diff(grid)
    ew=(np.r_[width,0.]+np.r_[0.,width])[:,None]*(m*(1+j2))[None,:]/56
    rrows=np.abs(endpoint)+endpoint_radius*(1+1e-10)+1e-140
    gauge=np.asarray(trace["actualGaugeResidual"])
    rnorm=np.sqrt(np.sum(rrows**2/ew[:,:,None],axis=(0,1))+bubbles+np.sum(gauge**2,axis=0))
    fieldnorm=np.asarray(physical["normsUpper"])[0,0]
    # Includes original quadrature / coefficient conversion, the centered
    # evaluation, both gauges and all normalizations of the reference rows.
    reference=(rnorm+3e-11*(fieldnorm+par.sum(axis=0)))*(1+1e-9)+1e-138
    ep=values[[0,-1]]
    caps=np.sqrt(np.sum((m*np.sqrt(1.+j2))[None,:,None]*ep**2,axis=1))*(1+1e-11)+1e-145
    trace_constant=1.000001
    if grid[-1]-grid[0]<=10:raise ValueError("single endpoint trace bound")
    capdual=(trace_constant*(.00009*caps[0]+.000017*caps[1]+8e-6*par[0])+
             1.6e-7*par[0])*(1+1e-10)+1e-145
    results=[];weights=[]
    for path in o.local:
        sha=digest(path)
        if sha not in (POST,OLD):raise ValueError("different R596 material tube")
        aa=np.array([json.loads(line) for line in path.read_text().splitlines()])
        if aa.shape!=(582,8):raise ValueError("missing physical rows")
        local=np.stack([np.max(aa[(aa[:,0]<r)&(aa[:,1]>l),2:6],axis=0) for l,r in rd[:,:2]])
        price=(bank+local)*(1+1e-10)+1e-140
        # The Young diagonal uses the costs actually installed by sources().
        # Use a lower weight for the inverse dual norm, and an upper cost in
        # every numerator. All summands are nonnegative.
        bare=bank+local
        if (bare[:,[0,2]]<=0).any():raise ValueError("zero diagonal weight")
        ratio=np.sqrt(bare[:,0]/bare[:,2])
        K=np.column_stack((bare[:,0]+bare[:,1]*ratio,bare[:,2]+bare[:,1]/ratio,bare[:,3]))
        W=(.05*K+np.array([1e-10,1e-10,1e-9]))*(1-1e-10)
        weights.append(W.astype("<f8"))
        dt,ang,val=np.moveaxis(C[:,:,0,:,:],2,0)
        D,S,G,V=(price[:,k,None,None] for k in range(4))
        load=np.stack((D*dt+S*ang,S*dt+G*ang,V*val),axis=2)
        ordinary=np.sqrt(np.sum(load**2,axis=(0,2)))*(1+1e-10)+1e-140
        weighted=np.sqrt(np.sum(load**2/W[:,None,:,None],axis=(0,2)))*(1+1e-10)+1e-140
        width=(grid[1:]-grid[:-1])*(1+1e-12)
        zero=np.sqrt(np.sum((load[:,:,0]+width[:,None,None]/11*(1062*load[:,:,1]+load[:,:,2]))**2,axis=0))*(1+1e-10)+1e-140
        results.append(dict(coefficientSHA=sha,ordinaryVolume=ordinary.tolist(),
            weightedVolume=weighted.tolist(),zeroEndChangeInDerivativeDual=zero.tolist(),
            largestWeightedElement=np.argmax(np.sum(load**2/W[:,None,:,None],axis=2),axis=0).tolist()))
    # G >= .09989084 ||d_tau||^2. The adverse shift costs at most
    # 2 sigma Jmax^2 ||d_tau||^2 with sigma < 1e-9, Jmax < 1.533.
    # Consequently G_sigma^-1 <= 1.001 G^-1 on every eliminated fiber.
    zschur=np.sum(rad,axis=0)*(1+1e-10)+1e-140
    rZ=np.sqrt(1.001*zschur)+(np.sqrt(.000048153)*par[0]+np.sqrt(2.354e-11)*par[1])/np.sqrt(.0998)
    w0=max(.001839096,.002062864)
    w1=max(1.463023e-7,1.442909e-7)
    rW=np.maximum.reduce([np.asarray(x["weightedVolume"])[0] for x in results])+np.sqrt(w0)*par[0]+np.sqrt(w1)*par[1]
    rN=reference+capdual
    result=dict(state="R596",trial=physical["traceSHA"],fieldAxes=["retained P6 / exact C2","three Bernstein coefficients"],
        encodedResidualBudgets=dict(retainedWeighted=(rW*(1+1e-9)+1e-140).tolist(),
            retainedOrdinary=(rN*(1+1e-9)+1e-140).tolist(),zeroInverseEnergy=(rZ*(1+1e-9)+1e-140).tolist()),
        referenceRetainedResidual=reference.tolist(),referenceRetainedComputedDual=rnorm.tolist(),
        capHalfNorm=caps.tolist(),capAndReferenceMetricNormalizationDual=capdual.tolist(),
        trueRadialSchurOnRetainedFieldSquaredUpper=(np.sum(rad,axis=0)*(1+1e-10)+1e-140).tolist(),
        results=results,scope="residual of encoded P6 forcing minus the actual R596 derivative of the three unshifted P6 trials; continuous reference forcing and remaining nonlinear source require additional prices")
    packed=np.ascontiguousarray(np.stack(weights),dtype="<f8").tobytes()
    result["weightDataSHA"]=hashlib.sha256(packed).hexdigest()
    print(json.dumps(result),flush=True)
    result["packedWeights"]=base64.b64encode(zlib.compress(packed,level=9)).decode("ascii")
    result["weightAxes"]=["coefficient tape in results order","4119 original cells","tau/theta/value"]
    o.out.write_text(json.dumps(result)+"\n")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("radial","midpoint","trace","physical","interiors","out"):
        p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--local",type=Path,action="append",required=True)
    run(p.parse_args())
