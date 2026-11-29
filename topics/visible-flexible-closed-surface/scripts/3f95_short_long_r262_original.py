"""Original R262 saved-field correction on a W585/native-prefix bridge.

The required field is the historical 5778... finite field. All outputs are
physical Cartesian derivatives in the original material angle. This source
does not execute or alter the separate frozen W=0 experiment.
"""
import argparse
from fractions import Fraction
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline

HERE=Path(__file__).resolve().parent
HISTORICAL="5778bee4c19c6f878e2039876a9b250e940b7b4d0d9f949b1982bf6cebf5a5b8"


def module(stem):
    spec=importlib.util.spec_from_file_location(stem,HERE/(stem+".py"))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Correction:
    def __init__(self,api,data,field,grid):
        self.api=api
        if sha(field)!=HISTORICAL:
            raise ValueError("The actual R262 field bytes are required")
        record=json.loads(grid.read_text())
        if sha(data)!=record["data_sha256"] or record["data_sha256"]!=api.joint.ad.base.DATA_SHA:
            raise ValueError("Wrong original M12 raw prefix")
        self.grid,self.grid_sha=record,sha(grid)
        self.S=np.longdouble(record["physical_prefix_length_numerical"])
        self.T=np.longdouble(record["material_chart_length_numerical"])
        meta=json.loads(api.native.META.read_text())
        bridge=json.loads(api.native.BRIDGE.read_text())
        manifest=api.native.TOPIC/"notes/2026-11-09-db6f-tail-inc-flat17-m12-critical-r01-s64-q512-manifest.json"
        if sha(api.native.BRIDGE)!=meta["bridge_parameter_certificate_sha256"] or sha(manifest)!=meta["tail_manifest_sha256"]:
            raise ValueError("Original arclength and cuff source identities differ")
        cuff=Fraction(float(json.loads(manifest.read_text())["parameters"]["rCuff"]))
        cut=Fraction(bridge["physical_cut_radius_exact"])
        ld=api.joint.ad.base.ld
        prefix=api.joint.ExactMetric(meta,bridge,self.S).total
        if Fraction(record["true_cuff_exact"])!=cuff or self.S!=prefix or self.T!=prefix+(ld(cut)-ld(cuff)):
            raise ValueError("Original finite field and full physical chart disagree")
        with np.load(field,allow_pickle=False) as obj:
            self.knots=obj["unit_knots"].copy()
            self.pm,self.zm=obj["planar_modes"].copy(),obj["vertical_modes"].copy()
            self.coeff=obj["coefficients"].copy()
        if not np.array_equal(self.knots,record["unit_knots"]):
            raise ValueError("The original field has different interior knot multiplicities")
        if not np.array_equal(np.unique(self.knots),record["unit_mesh"]):
            raise ValueError("Original field and chart have different radial nodes")
        n=record["order"]
        if not np.array_equal(self.pm,1+3*np.arange(-n,n+1)) or not np.array_equal(self.zm,3*np.arange(n+1)):
            raise ValueError("Original planar or vertical basis differs")
        if self.coeff.shape!=(len(self.knots)-12,len(self.pm)+len(self.zm)):
            raise ValueError("Invalid original coefficients")
        padded=np.pad(self.coeff,((3,3),(0,0)))
        self.spline=BSpline(self.knots,padded,5,axis=0,extrapolate=False)
        _,coef=api.joint.ad.exact_section(data,Fraction(0))
        self.central=api.joint.ad.NativeCurve(coef,512,32)

    def theta(self,u):
        return np.concatenate([self.central.theta(u[j:j+32]) for j in range(0,len(u),32)])

    def jets(self,native_s,u):
        """Return all six physical W jets in the fixed Cartesian frame, in s_N,u."""
        s=np.asarray(native_s,dtype=np.longdouble).reshape(-1)
        u=np.asarray(u,float).reshape(-1)
        if s.min()<0 or s.max()>self.S:raise ValueError("Correction requested outside original prefix")
        theta=self.theta(u)
        pp=self.central.derivative(theta,1)
        qq=self.central.derivative(theta,2)
        v=np.linalg.norm(pp,axis=-1)
        rho=v/self.central.a
        rho_t=np.sum(pp*qq,axis=-1)/(v*self.central.a)
        inv=1/rho
        th2=-rho_t*inv**3
        pm=np.exp(1j*theta[:,None]*self.pm)
        zm=np.exp(1j*theta[:,None]*self.zm)
        z=np.asarray(s/self.T,float)
        radial=[self.spline(z,nu=a)/float(self.T)**a for a in range(3)]
        def native(a,b):
            planar=radial[a][:,:len(self.pm)]@(pm*(1j*self.pm)**b).T
            height=radial[a][:,len(self.pm):]@(zm*(1j*self.zm)**b).real.T
            return np.stack((planar.real,planar.imag,height),axis=-1)
        out={key:native(*key) for key in self.api.KEYS}
        ptheta=out[0,1].copy()
        out[0,1]*=inv[None,:,None]
        out[1,1]*=inv[None,:,None]
        out[0,2]=out[0,2]*inv[None,:,None]**2+ptheta*th2[None,:,None]
        return out

    def check_original_fft(self,native_s=(.77,1.005,1.24),angles=384):
        # Independent original six-jet path uses the actual checked C2 basis,
        # its FFT on uniform NATIVE angle, and the original chart Jacobian.
        whole=module("6a65-m12-entire-half-cartesian-bvp")
        c2=module("2ecf-m12-h2-c2-direct-lm")
        class Chart:
            total=self.T
            def scales(self,z):return np.ones(len(z)),np.zeros(len(z))
        b=c2.checked_basis(whole.basis_for,self.api.joint,np.asarray(self.grid["unit_mesh"]),
                           self.grid["order"],Chart(),self.knots)
        u,rho,rhop=self.api.joint.bvp.central_chart(self.central,angles)
        z=np.asarray(np.asarray(native_s,dtype=np.longdouble)/self.T,float)
        original=self.api.joint.stream.packet(b,b.matrices(z),self.coeff,angles)
        actual=self.jets(native_s,u)
        converted=np.stack((actual[0,0],actual[1,0],actual[0,1]*rho[None,:,None],
             actual[2,0],actual[1,1]*rho[None,:,None],
             actual[0,2]*rho[None,:,None]**2+actual[0,1]*rhop[None,:,None]),axis=1)
        residual=abs(converted-original).max(axis=(0,2,3))
        if np.max(residual)>2e-11:raise ArithmeticError(f"Actual original FFT sixjet mismatch {residual}")
        return residual.tolist()

    def lifted(self,setup,t,u):
        """Six physical added jets of scale*S(t)*W(s0+L*t/scale,u)."""
        t=np.asarray(t,float)
        vals=self.jets(setup.s0+(setup.s1-setup.s0)*t,u)
        scale,L=setup.scale,setup.L
        h=1-self.api.trans(t,0)
        dh=-self.api.trans(t,1)/L
        ddh=-self.api.trans(t,2)/L**2
        h,dh,ddh=(x[:,None,None] for x in (h,dh,ddh))
        out={}
        for a,b in self.api.KEYS:
            v=scale**(1-a)*h*vals[a,b]
            if a:
                v+=a*scale**(2-a)*dh*vals[a-1,b]
            if a==2:v+=scale*ddh*vals[0,b]
            z=np.empty_like(v)
            for k,row in enumerate(v):z[k]=self.api.base.rotate_to_cyl(row,u)
            out[a,b]=z
        return out

    def connector(self,setup,t,u,spans,modes):
        model=self.api.Connector(setup,t,u,spans,modes)
        lift=self.lifted(setup,t,u)
        for key,v in lift.items():model.base[key]+=v.reshape(-1,3)
        return model


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("data","grid","field"):parser.add_argument("--"+name,type=Path,required=True)
    arg=parser.parse_args()
    api=module("3f95_short_long_r262_connector")
    w=Correction(api,arg.data,arg.field,arg.grid)
    x=w.jets(np.asarray([.77,1.005,1.24]),np.linspace(0,np.pi/3,193))
    error=w.check_original_fft()
    print(json.dumps(dict(field_sha=HISTORICAL,grid_sha=w.grid_sha,source_sha=sha(arg.data),
        sixjet_max=[float(np.linalg.norm(x[k],axis=-1).max()) for k in api.KEYS],
        original_fft_sixjet_max_difference=error,columns=["W","Ws","Wu","Wss","Wsu","Wuu"])))
if __name__=="__main__":main()
