"""C3 compact material-coordinate trial displacements located at measured shoulder pressure peaks."""
import numpy as np


def _product(a,b):
    f,fq,fu,fqq,fqu,fuu=a
    g,gq,gu,gqq,gqu,guu=b
    return np.stack((f*g,fq*g+f*gq,fu*g+f*gu,fqq*g+2*fq*gq+f*gqq,
                     fqu*g+fq*gu+fu*gq+f*gqu,fuu*g+2*fu*gu+f*guu))


class Footprints:
    """Use the original material surface metric and a smooth periodic chord in azimuth."""
    def __init__(self,patches):
        self.patches=list(patches)
        self.scalar_count=6*len(self.patches)
        self.size=3*self.scalar_count
        for p in patches:
            a,c,b=p['g_sigma_sigma'],p['g_u_u'],p['g_sigma_u']
            if a<=0 or c<=0 or a*c-b*b<=0 or p['radius_mm']<=0:
                raise ValueError('Degenerate reference shoulder metric or footprint radius')

    @classmethod
    def from_pressure(cls,shell,actual_fingers,radius_factors=(5.,)):
        patches=[]
        for factor in radius_factors:
            for finger in actual_fingers:
                m=finger['pressure_peak_material']
                if m['chart']!='shoulder' or m['side'] not in (-1,1) or finger['area_mm2']<=0:
                    raise ValueError('Missing loaded shoulder footprint')
                ref=shell.sample('shoulder',[m['q']],[m['u']],m['side']).grid.y0
                gq=m['side']*ref[1,0,0];gu=ref[2,0,0]
                radius=float(factor*np.sqrt(finger['area_mm2']/np.pi))
                p=dict(label=finger['label'],source_peak=m,sigma0=float(m['side']*m['q']),u0=float(m['u']),
                       radius_mm=radius,radius_to_equivalent_active_disk=float(factor),g_sigma_sigma=float(gq@gq),
                       g_sigma_u=float(gq@gu),g_u_u=float(gu@gu))
                p['sigma_bound']=radius/np.sqrt(p['g_sigma_sigma']-p['g_sigma_u']**2/p['g_u_u'])
                from q151_ritz import L
                if abs(p['sigma0'])+p['sigma_bound']>=L:
                    raise ValueError('The requested footprint reaches the shoulder-cap joint')
                patches.append(p)
        return cls(patches)

    def support_rows(self,chart,q,side):
        q=np.asarray(q)
        return chart=='shoulder' and any(np.any(np.abs(side*q-p['sigma0'])<p['sigma_bound']) for p in self.patches)

    def scalar_jets(self,chart,q,u,side):
        """Return [value,q,u,qq,qu,uu] for paired points, or their broadcast tensor grid."""
        q,u=np.broadcast_arrays(q,u)
        shape=q.shape
        zero=np.zeros((6,)+shape);one=zero.copy();one[0]=1.
        result=[]
        for p in self.patches:
            if chart!='shoulder':
                result.extend([zero]*6)
                continue
            a,b,c=p['g_sigma_sigma'],p['g_sigma_u'],p['g_u_u']
            R=p['radius_mm'];s=side*q-p['sigma0'];angle=u-p['u0'];sn=np.sin(angle);cs=np.cos(angle)
            # 4 sin²(t/2) equals 2(1-cos(t)) with a reliable small-angle evaluation.
            z=(a*s*s+2*b*s*sn+4*c*np.sin(angle/2)**2)/R**2
            zq=2*side*(a*s+b*sn)/R**2
            zu=2*(b*s*cs+c*sn)/R**2
            zqq=2*a/R**2;zqu=2*side*b*cs/R**2;zuu=2*(-b*s*sn+c*cs)/R**2
            t=np.maximum(1-z,0.);first=-4*t**3;second=12*t*t
            bump=np.stack((t**4,first*zq,first*zu,second*zq*zq+first*zqq,
                           second*zq*zu+first*zqu,second*zu*zu+first*zuu))
            sq=np.sqrt(a);us=b/sq;ut=np.sqrt(c-us**2)
            X=zero.copy();Y=zero.copy()
            X[0]=(sq*s+us*sn)/R;X[1]=side*sq/R;X[2]=us*cs/R;X[5]=-us*sn/R
            Y[0]=ut*sn/R;Y[2]=ut*cs/R;Y[5]=-ut*sn/R
            for f in (one,X,Y,_product(X,X),_product(X,Y),_product(Y,Y)):
                result.append(_product(bump,f))
        return np.stack(result,axis=-1)

    def cartesian_columns(self,chart,q,u,side):
        scalar=self.scalar_jets(chart,q,u,side)
        return (scalar[...,None,:,None]*np.eye(3).reshape((1,)*(scalar.ndim-1)+(3,1,3))).reshape(
            scalar.shape[:-1]+(3,self.size))
