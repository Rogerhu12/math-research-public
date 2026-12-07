"""Design the remaining singular pair on R570's signed 25-mode elements."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg.lapack import dgbtrf, dgbtrs

notes = Path(__file__).resolve().parent
directory = Path(sys.argv[1])
source_path = notes / "2026-12-07-e68bc6c3-R570-selected-three-responses.py"
data = source_path.read_bytes()
if hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() != "1a65d06d86a29d4385d5e13f3c95564ed271cc00":
    raise ValueError("changed element construction")
start = data.decode().split("def select():", 1)[1].split("    base=json.loads", 1)[0]
scope = dict(directory=directory, np=np, json=json)
exec("def assemble():" + start + "    return head,grid,A,columns.reshape(n,2)\n", scope)
head, grid, band, columns = scope["assemble"]()
nodes, modes = len(grid), 25
n, width = nodes * modes, 49
indices = np.arange(modes)
weights = np.where(indices == 0, 1., .5)
omega2 = 1 + 9*indices**2
h = np.diff(grid)[:, None]
gauges = np.zeros((n,2))
gauges[0,0] = 1
gauges[n-modes,0] = -1
gauges[head["anchor"]*modes+indices[1:],1] = (1-.43**2)*indices[1:]*.43**(indices[1:]-1)
columns = np.asfortranarray(columns / [16.,1.])
ab = np.zeros((3*width+1,n),order="F")
ab[width:] = band
del band
lu, pivots, ierr = dgbtrf(ab,width,width,overwrite_ab=True)
if ierr: raise ValueError(("band LU",ierr))
del ab

def core(rhs, trans):
    out, info = dgbtrs(lu,width,width,np.asfortranarray(rhs),pivots,trans=int(trans))
    if info: raise ValueError(("band solve",info))
    return out

cp = core(columns, False)
cg = core(gauges, True)
gcp, pcg = gauges.T @ cp, columns.T @ cg

def inverse(rhs, trans):
    x = core(rhs[:-2,None],trans)[:,0]
    g, c, small = (columns,cg,pcg) if trans else (gauges,cp,gcp)
    q = np.linalg.solve(small, g.T @ x - rhs[-2:])
    return np.r_[x-c@q,q]

def mass(x):
    f = x[:-2].reshape(nodes,modes)
    d = np.diff(f,axis=0)/h
    y = np.zeros_like(f)
    y[:-1] += weights*(-d + h*omega2*(2*f[:-1]+f[1:])/6)
    y[1:] += weights*(d + h*omega2*(2*f[1:]+f[:-1])/6)
    return np.r_[y.ravel(),x[-2:]]

def energies(x):
    f = x[:-2].reshape(nodes,modes)
    derivative = weights*np.diff(f,axis=0)**2/h
    value = weights*omega2*h*(f[:-1]**2+f[:-1]*f[1:]+f[1:]**2)/3
    return derivative, value

def normalize(x):
    d,v = energies(x)
    norm = np.sqrt(np.sum(d+v)+x[-2:]@x[-2:])
    return x/norm, norm

rng = np.random.default_rng(76244)
r = np.r_[np.zeros(n),rng.normal(size=2)]
for i in range(20):
    l, inv_left = normalize(inverse(mass(r),True))
    new_r, inv_right = normalize(inverse(mass(l),False))
    d,v = energies(r-new_r)
    change = float(np.sqrt(np.sum(d+v)+np.sum((r[-2:]-new_r[-2:])**2)))
    r = new_r
    print("PAIR_DESIGN",i,1/inv_left,1/inv_right,change,flush=True)
    if i>=7 and change<1e-9: break

receipt = {"state":head["state"],"iterations":i+1,"nominalSingularValue":1/inv_right,"rightIterationChange":change}
for name,x in [("right",r),("left",l)]:
    file = directory / ("material25-"+name+".bin")
    x.astype("<f8").tofile(file)
    d,v = energies(x)
    f = x[:-2].reshape(nodes,modes)
    trace2 = np.sum(weights*np.sqrt(omega2)*f[[0,-1]]**2,axis=1)
    receipt[name] = dict(sha256=hashlib.sha256(file.read_bytes()).hexdigest(),
                         frequencyEnergy=np.sum(d+v,axis=0).tolist(),cutHhalf=np.sqrt(trace2).tolist(),
                         parameterCoordinates=x[-2:].tolist())
(directory/"material25-pair.json").write_text(json.dumps(receipt,indent=2)+"\n")
print("NOMINAL_MATERIAL25_PAIR",json.dumps(receipt),flush=True)
