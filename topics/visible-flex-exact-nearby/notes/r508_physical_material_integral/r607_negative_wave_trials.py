"""Signed Fourier trials for the original negative meridian; no inverse claim.
Every stored Bernstein coefficient is an exact binary64 trial datum.  True
R607 coefficients, all Fourier tails, endpoint windows and residuals are
priced by a separate consumer; ODE tolerances are never a certificate.
"""
import argparse
import hashlib
import json
import math
import time
from pathlib import Path

import numpy as np
from scipy.fft import irfft, rfft
from scipy.integrate import DOP853
from r607_south_physical_dtn import CollarBank, digest

# Outward-rounded decimal windows from the strict original R612 roots.
SOUTH = (4.67141821484552, 4.67141821484573)
NORTH = (6.23092033107630, 6.23092033107966)
DEGREE = 7


class FourierFlow:
    def __init__(self, bank, maximum, samples, columns):
        if samples <= 2*(maximum+708) or samples % 2:
            raise ValueError("grid must resolve every retained direct product")
        self.bank = bank
        self.maximum = maximum
        self.samples = samples
        self.n = maximum+1
        self.columns = columns
        self.freq = 3*np.arange(self.n, dtype=float)
        self.lam = np.sqrt(1+self.freq*self.freq)
        self.scale = np.full(self.n, np.sqrt(2.)/samples)
        self.scale[0] = 1./samples
        self.row = None
        self.calls = 0
        self.min_minus_d = float("inf")
        self.maximum_speed = 0.

    def prepare(self, row, lo, hi, backward):
        self.row = row
        a, b = self.bank.rows[row][0][:2]
        self.width = hi-lo
        self.local0 = ((lo-a)+(hi-b))/(b-a)
        self.local1 = (hi-lo)/(b-a)
        self.backward = backward
        src = self.bank.coeff(row)[:,:,:709].transpose(2,1,0)
        spec = np.zeros((self.samples//2+1,4,4), dtype=complex)
        spec[:709] = self.samples*src
        spec[:,:,1] *= -1j
        self.geometry = irfft(spec, n=self.samples, axis=0, workers=1)
        # Cubic Bernstein bounds here only choose a numerical step size.
        a0,a1,a2,a3 = self.geometry.transpose(1,0,2)
        v0 = a0-a1+a2-a3
        v1 = 2*a1-4*a2+6*a3
        v2 = 4*a2-12*a3
        v3 = 8*a3
        controls = np.stack((v0,v0+v1/3,v0+2*v1/3+v2/3,
                             v0+v1+v2+v3))
        dmin = float(np.min(-controls[:,:,0]))
        if dmin <= 0 or not np.isfinite(dmin):
            raise ValueError("trial center lost its physical time direction")
        sm = float(np.max(np.abs(controls[:,:,1])))
        gm = float(np.max(np.abs(controls[:,:,2])))
        vm = float(np.max(np.abs(controls[:,:,3])))
        speed = sm/dmin+np.sqrt((gm+sm*sm/dmin)/dmin)
        self.min_minus_d = min(self.min_minus_d,dmin)
        self.maximum_speed = max(self.maximum_speed,speed)
        rate = 1+3*self.maximum*speed+np.sqrt(vm/dmin)
        return min(1.,1./(self.width*rate))

    def physical(self, scaled):
        field = scaled.reshape(self.n,self.columns,2).copy()
        field[:,:,0] /= self.lam[:,None]
        return field

    def fun(self, coordinate, flat):
        self.calls += 1
        s = 1-coordinate if self.backward else coordinate
        z = self.local0+self.local1*(2*s-1)
        coeff = self.geometry[:,3,:]
        for p in (2,1,0):
            coeff = coeff*z+self.geometry[:,p,:]
        d, odd, g, v = coeff.T
        if not np.all(d < 0):
            raise ValueError("nonnegative raw time coefficient")
        a = -1/d
        c = odd/d
        transverse = g-odd*odd/d
        state = self.physical(flat)
        packed = np.zeros((self.samples//2+1,self.columns,2),dtype=complex)
        packed[:self.n] = state/self.scale[:,None,None]
        vals = irfft(packed,n=self.samples,axis=0,workers=1)
        angular = irfft(packed[:,:,0]*(1j*3*np.arange(len(packed)))[:,None],
                         n=self.samples,axis=0,workers=1)
        height,pressure = vals[:,:,0],vals[:,:,1]
        integrands = np.stack((a[:,None]*pressure-c[:,None]*angular,
                               c[:,None]*pressure-transverse[:,None]*angular,
                               v[:,None]*height),axis=2)
        transformed = rfft(integrands,axis=0,workers=1)[:self.n]
        rhs = np.empty((self.n,self.columns,2))
        rhs[:,:,0] = transformed[:,:,0].real*self.scale[:,None]*self.lam[:,None]
        rhs[:,:,1] = (-(1j*self.freq[:,None])*transformed[:,:,1]
                       -transformed[:,:,2]).real*self.scale[:,None]
        return rhs.reshape(-1)*self.width*(-1 if self.backward else 1)


def run(archive, output, direction, maximum, samples, launch, blocksize, south_pressure):
    output.mkdir(parents=True,exist_ok=True)
    start = time.time()
    bank = CollarBank(archive,SOUTH[1],NORTH[0])
    if len(bank.files) != 24:
        raise ValueError("all original twenty-four signed shards are required")
    for f in sorted(archive.rglob("rows.bin")):
        manifest = dict((line.split()[-1],line.split()[0])
                        for line in f.with_name("hashes.txt").read_text().splitlines()
                        if line.split())
        if bank.files[f.parent.name] != manifest["rows.bin"]:
            raise ValueError("changed signed physical input")
    if not 1 <= launch <= maximum:
        raise ValueError("bad physical launch")
    backward = direction == "north-to-south"
    columns = 3 if south_pressure and not backward else 2
    flow = FourierFlow(bank,maximum,samples,columns)
    state = np.zeros((maximum+1,columns,2))
    state[launch,0,0] = 1.  # scaled height; exact binary64 endpoints are saved
    state[launch,1,1] = 1.
    cap_receipt = None
    if columns == 3:
        if digest(south_pressure) != "b847d1696daa128e5336f78f0c9d083d629773d1baee61d9bf9445db5be040b7":
            raise ValueError("changed fully equilibrated southern pressure")
        with np.load(south_pressure) as cap:
            pressure = cap["pressure"]
            if pressure.shape != (1100,17) or maximum < 1099 or launch != 355:
                raise ValueError("incompatible full physical cap column")
            state[launch,2,0] = 1.
            state[:1100,2,1] = pressure[:,8]/flow.lam[launch]
        cap_receipt = dict(member=digest(south_pressure),storedModes=1100,
            fullTrueRemainderHminusOneThird=6.481633,
            columnScaling="divide full pressure and the true graph remainder by lambda355")
    initial = flow.physical(state).copy()
    expected_omega = -1./flow.lam[launch]
    sample_nodes = .5*(1-np.cos(np.pi*np.arange(8)/7))
    sample_nodes[0],sample_nodes[-1] = 0.,1.
    collocation = np.array([[math.comb(7,j)*x**j*(1-x)**(7-j)
                            for j in range(8)] for x in sample_nodes])
    inverse = np.linalg.inv(collocation)
    buffers = []
    files = []
    maximum_energy = 1.
    maximum_outer_energy = 0.
    maximum_omega_error = 0.
    steps = 0
    manifest_path = output/"blocks.ndjson"

    def flush():
        if not buffers:
            return
        name = "wave-block-%05d.npz" % len(files)
        path = output/name
        np.savez_compressed(path,
            native=np.array([x[0] for x in buffers],dtype=np.int64),
            interval=np.array([x[1] for x in buffers]),
            local=np.array([x[2] for x in buffers]),
            bernstein=np.array([x[3] for x in buffers]))
        row = dict(name=name,sha256=digest(path),bytes=path.stat().st_size,
                   cells=len(buffers))
        with manifest_path.open("a") as f:
            f.write(json.dumps(row,sort_keys=True)+"\n")
        files.append(row)
        buffers.clear()

    indices = list(range(len(bank.rows)))
    if backward:
        indices.reverse()
    for number,k in enumerate(indices):
        a,b = bank.rows[k][0][:2]
        lo,hi = max(a,SOUTH[1]),min(b,NORTH[0])
        if not lo < hi:
            continue
        max_step = flow.prepare(k,lo,hi,backward)
        ode = DOP853(flow.fun,0.,state.reshape(-1),1.,
                     rtol=2e-11,atol=2e-13,max_step=max_step,
                     first_step=max_step)
        while ode.status == "running":
            old = ode.y.copy()
            left = ode.t
            message = ode.step()
            if ode.status == "failed":
                raise RuntimeError(message)
            right = ode.t
            dense = ode.dense_output()
            values = dense(left+(right-left)*sample_nodes).T
            values[0],values[-1] = old,ode.y
            poly = (inverse@values).reshape(8,maximum+1,columns,2)
            poly[0] = old.reshape(maximum+1,columns,2)
            poly[-1] = ode.y.reshape(maximum+1,columns,2)
            poly[:,:,:,0] /= flow.lam[None,:,None]
            # Physical time always increases within the saved polynomial.
            local = (left,right)
            if backward:
                poly = poly[::-1].copy()
                local = (1-right,1-left)
            buffers.append((k,(lo,hi),local,poly))
            state = ode.y.reshape(maximum+1,columns,2).copy()
            energy = np.sum(state*state,axis=(0,2))
            outer = np.sum(state[-65:]**2,axis=(0,2))
            field = flow.physical(state)
            omega = np.sum(field[:,0,1]*field[:,1,0]
                           -field[:,0,0]*field[:,1,1])
            maximum_energy = max(maximum_energy,float(np.max(energy)))
            maximum_outer_energy = max(maximum_outer_energy,float(np.max(outer)))
            maximum_omega_error = max(maximum_omega_error,
                                      abs(float(omega)-expected_omega))
            if not np.all(np.isfinite(poly)) or not np.isfinite(maximum_energy):
                raise ValueError("nonfinite Fourier trial")
            steps += 1
            if len(buffers) >= blocksize:
                flush()
        if number % 64 == 0:
            print("WAVE_TRIAL_PROGRESS",json.dumps(dict(direction=direction,
                  rows=number+1,totalRows=len(indices),steps=steps,
                  calls=flow.calls,seconds=time.time()-start,
                  maximumEnergy=maximum_energy)),flush=True)
    flush()
    endpoint = flow.physical(state)
    endpoint_path = output/"endpoints.npz"
    np.savez_compressed(endpoint_path,initial=initial,terminal=endpoint,
                         bank=json.dumps(bank.files,sort_keys=True),
                         south=np.array(SOUTH),north=np.array(NORTH))
    reads = np.arange(max(0,launch-8),min(maximum,launch+8)+1)
    report = dict(scope="finite signed trial only; full R607 residual consumer required",
        direction=direction,modes=maximum+1,angularSamples=samples,
        physicalPairing="dtheta/(2pi); e0=1, ej=sqrt(2)*cos(3*j*theta)",
        launch=launch,columns=columns,southCap=cap_receipt,
        initialColumns=["(binary64(e_j/lambda_j),0)","(0,e_j)"]+
            (["(binary64(e355/lambda355),complete_south_pressure/lambda355)"] if columns==3 else []),
        endpointConvention="constant fields over both strict R612 root windows",
        southWindow=list(SOUTH),northWindow=list(NORTH),allOriginalShards=bank.files,
        originalRows=len(bank.rows),bernsteinDegree=7,cells=steps,calls=flow.calls,
        parameterSchema="tau=lo+(hi-lo)*(x0+(x1-x0)*u), exact binary64 factors; u in [0,1]",
        maximumEnergy=maximum_energy,maximumOuter65Energy=maximum_outer_energy,
        symplecticDiagnosticOnly=maximum_omega_error,
        numericMinMinusD=flow.min_minus_d,numericMaximumSpeed=flow.maximum_speed,
        endpointSHA256=digest(endpoint_path),blocksManifestSHA256=digest(manifest_path),
        blocks=len(files),trialBytes=sum(x["bytes"] for x in files),
        selectedModes=reads.tolist(),selectedTerminal=endpoint[reads].tolist(),
        seconds=time.time()-start)
    report_path=output/"wave-trial-summary.json"
    report_path.write_text(json.dumps(report,sort_keys=True))
    print("SIGNED_NEGATIVE_WAVE_TRIAL",json.dumps(report,sort_keys=True),flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("archive",type=Path)
    ap.add_argument("output",type=Path)
    ap.add_argument("--direction",choices=("south-to-north","north-to-south"),required=True)
    ap.add_argument("--maximum",type=int,default=1152)
    ap.add_argument("--samples",type=int,default=4096)
    ap.add_argument("--launch",type=int,default=355)
    ap.add_argument("--blocksize",type=int,default=32)
    ap.add_argument("--south-pressure",type=Path)
    args=ap.parse_args()
    run(args.archive,args.output,args.direction,args.maximum,args.samples,args.launch,args.blocksize,args.south_pressure)
