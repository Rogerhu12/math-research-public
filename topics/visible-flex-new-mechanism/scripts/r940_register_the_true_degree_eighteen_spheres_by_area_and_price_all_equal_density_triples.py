"""Numerical common-area coordinates and all-triple prices on physical degree-eighteen spheres."""
from itertools import combinations

import numpy as np
from scipy.interpolate import CubicSpline, RectBivariateSpline
from scipy.optimize import brentq


def canonical_forms(field, mesh, scale, area_levels, angle_levels):
    _, U, V, *_ = field
    radial = (1-mesh.v)[::-1]
    angle = mesh.phi
    # In the coordinates r=1-v and angle, the tangent pair is (X_r,X_angle/r).
    Xu = -mesh.L*U[:,::-1]
    Xa = mesh.C*V[:,::-1]
    dot = lambda x,y: np.einsum('ijk,ijk->jk',x,y)
    pole = np.full(len(angle),(scale*mesh.L)**2)
    E = np.vstack([pole,dot(Xu,Xu)])
    F = np.vstack([np.zeros_like(pole),dot(Xu,Xa)])
    G = np.vstack([pole,dot(Xa,Xa)])
    radial = np.r_[0., radial]
    jac = np.sqrt(E*G-F**2)
    zeros = np.zeros(len(radial))
    angular = CubicSpline(angle,jac,axis=1,bc_type=((1,zeros),(1,zeros))).antiderivative()
    cumulative = angular(angle)-angular(0.)[:,None]
    section = RectBivariateSpline(radial,angle,cumulative)
    mass = CubicSpline(radial,cumulative[:,-1])
    # The primitive of r*m(r) is exact for this interpolated marginal.
    coefficients = np.zeros((5,len(radial)-1))
    coefficients[:-1] += mass.c
    coefficients[1:] += mass.c*radial[:-1]
    from scipy.interpolate import PPoly
    primitive = PPoly(coefficients,radial).antiderivative()
    total = float(primitive(1.)-primitive(0.))
    fields = [RectBivariateSpline(radial,angle,x) for x in (E,F,G)]
    current = []
    for p in area_levels:
        r = brentq(lambda x: primitive(x)-primitive(0.)-p*total,0.,1.,xtol=3e-15)
        m = float(mass(r))
        cumulative_grid = section(r,angle)[0]/m
        if np.any(np.diff(cumulative_grid)<=0):
            raise ValueError('non-increasing physical angular area primitive')
        theta = np.interp(angle_levels,cumulative_grid,angle)
        stations = np.full_like(theta,r)
        for _ in range(4):
            derivative = section.ev(stations,theta,dy=1)
            theta = np.clip(theta-(section.ev(stations,theta)-m*angle_levels)/derivative,0.,angle[-1])
        residual = np.max(abs(section.ev(stations,theta)/m-angle_levels))
        if residual>1.e-11:
            raise ValueError('angular area inverse residual')
        derivative = section.ev(stations,theta,dy=1)
        radius_prime = total/(r*m)
        angle_prime = -(section.ev(stations,theta,dx=1)-angle_levels*mass(r,1))*radius_prime/derivative
        du = np.sqrt(p)*radius_prime
        dv = np.sqrt(p)*angle_prime*r
        dy = r*m/(derivative*np.sqrt(p))
        e,f,g = [x.ev(stations,theta) for x in fields]
        a = e*du**2+2*f*du*dv+g*dv**2
        b = f*du*dy+g*dv*dy
        c = g*dy**2
        current.append(np.stack([a,b,c])/total)
    # Each physical area-normalized surface divided by one common octant area has determinant one.
    return total,np.stack(current,axis=1)


def compare(forms):
    a,b,c = forms.transpose(1,0,2,3)
    det=a*c-b*b
    if np.min(det)<=0:
        raise ValueError('singular registered form')
    area=np.sqrt(det)
    a,b,c = a/area,b/area,c/area
    edges={}
    worst_pair = [0.,None]
    best_lower = [0.,None]
    for i,j in combinations(range(len(a)),2):
        x=((b[i]-b[j])**2-(a[i]-a[j])*(c[i]-c[j]))/2
        if np.min(x)<-1.e-10:
            raise ValueError('signed determinant failed')
        x=np.maximum(x,0.)
        edges[i,j]=x
        index=np.unravel_index(np.argmax(x),x.shape)
        value=float(np.sqrt(x[index]/(2+x[index])))
        if value>worst_pair[0]:
            worst_pair=[value,[i,j,*map(int,index)]]
    for i,j,k in combinations(range(len(a)),3):
        x,y,z=edges[i,j],edges[i,k],edges[j,k]
        hi=np.maximum(np.maximum(x,y),z)
        lo=np.minimum(np.minimum(x,y),z)
        mid=x+y+z-hi-lo
        K=4*lo*mid-(lo+mid-hi)**2
        product=2*x*y*z
        val=hi/(2+hi)
        acute=(lo+mid>hi)&(K>0)
        np.divide(product,K+product,out=val,where=acute)
        index=np.unravel_index(np.argmax(val),val.shape)
        value=float(np.sqrt(val[index]))
        if value>best_lower[0]:
            best_lower=[value,[i,j,k,*map(int,index)]]
    return dict(largest_pair=worst_pair,largest_optimal_triple=best_lower,
                maximum_density_error=float(np.max(abs(area-1.))))


def run(fit,raw,request,out,level):
    import json
    scale=np.exp(float(raw['x'][0]))
    m=request['half_intervals']
    times=(1-np.cos(np.arange(m+1)*np.pi/(2*m)))/2
    # The rectangular grid lies strictly below the pole and includes the waist and both side mirrors.
    area_levels=np.linspace(.004,1.,request['material_grid'][level][0])**2
    angle_levels=np.linspace(0.,1.,request['material_grid'][level][1])
    forms=[]
    areas=[]
    for t in times:
        area,tensor=canonical_forms(fit.at(float(t)),fit.N,scale,area_levels,angle_levels)
        forms.append(tensor)
        areas.append(area)
    left=np.stack(forms)
    mirror=left[-2::-1,:,:,::-1].copy()
    mirror[:,1]*=-1
    full=np.concatenate([left,mirror])
    result=compare(full)
    result.update(whole_clocks=len(full),area_coordinate=area_levels.tolist(),
                  angular_cumulative_fraction=angle_levels.tolist(),
                  initial_octant_area=areas[0],sampled_octant_area_range=[min(areas),max(areas)])
    np.savez_compressed(out/f't18-interpolated-common-area-triples-{level}.npz',
                        forms=full,half_time=times,area_coordinate=area_levels,
                        angle_coordinate=angle_levels,octant_areas=areas)
    (out/f't18-interpolated-common-area-triples-{level}.json').write_text(json.dumps(result)+'\n')
    summary={k:v for k,v in result.items() if k not in ('area_coordinate','angular_cumulative_fraction')}
    print('T18 PHYSICAL AREA-REGISTERED EQUAL-DENSITY THREE-TIME PRICE',level,json.dumps(summary),flush=True)
