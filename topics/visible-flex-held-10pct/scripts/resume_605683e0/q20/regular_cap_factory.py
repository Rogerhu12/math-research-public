"""Isolated physical metric instances for the full twofold regular-pole nonlinear disk."""
from dataclasses import dataclass
from functools import partial
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

from regular_cap_darboux import Discretization, digest
from regular_cap_develop import cartesian as radial_development
from regular_cap_map import RegularCapDN

HERE=Path(__file__).resolve().parent

@dataclass(frozen=True)
class RegularDiskMetric:
    radius: float
    slope: float
    sha256: str
    config_path: Path

    @classmethod
    def read(cls,path,expected):
        path=Path(path);data=json.loads(path.read_text())
        if digest(path)!=expected or data["construction"]!="regular-polar-cap-v1" or data["cut_profile"]!="w_r=w_rr=0":
            raise ValueError("Different polar metric or cut derivatives")
        if (data["meridian"]!="w(r)=slope*(15*x-10*x^3+3*x^5)/8; x=r/radius"
                or data["metric"]!="(1+w^2)dr^2+r^2 dtheta^2" or data["center"]!="regular physical polar origin"):
            raise ValueError("Different meridian or material metric")
        if not (math.isfinite(data["radius"]) and math.isfinite(data["slope"])
                and data["radius"]>0 and data["slope"]>0 and data["height_sign"]==-1):
            raise ValueError("Unexpected regular-pole chart or height convention")
        return cls(data["radius"],data["slope"],expected,path)

    def solver(self,modes=24,radial=12,input_modes=24):
        return RegularCapDN(modes,radial,input_modes,radius=self.radius,slope=self.slope,metric_sha=self.sha256)

    def cartesian(self,b,H,nr,na):
        grid=partial(Discretization,radius=self.radius,slope=self.slope)
        def primitive(x):
            return self.radius*self.slope/8*(15*x*x/2-10*x**4/4+3*x**6/6)
        return radial_development(b,H,nr,na,radial_grid=grid,radius=self.radius,height_primitive=primitive)

    def linear_slopes(self,modes=24):
        """Physical H'_m(R)/H_m(R) for all even m; w's positive scale cancels."""
        ms=2*np.arange(1,modes+1,dtype=float)
        def rhs(t,y):
            s=math.exp(2*t)
            log_derivative=(15-30*s+15*s*s)/(15-10*s+3*s*s)
            return (1-log_derivative)*y+ms*ms*log_derivative-y*y
        sol=solve_ivp(rhs,(-16.,0.),ms,rtol=5e-13,atol=1e-14,method="DOP853")
        if not sol.success:raise RuntimeError(sol.message)
        return (sol.y[:,-1]/self.radius).tolist()

FIXED_W020=RegularDiskMetric.read(HERE/"regular_cap_w020.json","94004eeae4fa874fbe191d1bfe702656328f95e3254375e1688894580e777f96")
FIXED_W030=RegularDiskMetric.read(HERE/"regular_cap_w030.json","c756708ab27a099a4c8576b3c1182aa7fbd1775af59e11ffffacdf14b12a9969")
FIXED_R052_W030=RegularDiskMetric.read(HERE/"regular_cap_r052_w030.json","92ad381ae8802f0460df84259d8bc99b6fc59a2f90546efea0140e4cdd43eed1")
