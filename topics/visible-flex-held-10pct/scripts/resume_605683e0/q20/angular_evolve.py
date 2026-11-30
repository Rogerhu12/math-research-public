import json,numpy as np
from pathlib import Path
from scipy.integrate import cumulative_simpson
from hashlib import sha256
import argparse
parser=argparse.ArgumentParser(description='Physical-angle integration on the original q20 low-leading-coefficient window')
parser.add_argument('--work',type=Path,required=True)
parser.add_argument('--half-angle',type=float,default=.002)
parser.add_argument('--boundary',choices=('characteristic','two-fixed'),default='characteristic')
args=parser.parse_args();out=args.work
packet=json.loads((out/'angular-pull.json').read_text());fields=packet['seq'];m=np.arange(2,49,2)
center=np.pi/48;t0=center-args.half_angle;t1=center+args.half_angle

def run(stride,half_count,scale):
    middle=(len(fields)-1)//2
    idx=np.arange(middle-half_count,middle+1+half_count,stride)
    source=[fields[i] for i in idx]
    r,E,Ep,Kg=[np.array([v[k] for v in source]) for k in ['r','E','Ep','K']]
    P=np.array([v['pcoef'] for v in source]);Q=np.array([v['qcoef'] for v in source]);dr=r[1]-r[0]
    def source_line(t):return np.array([P[:,0]+P[:,1:]@np.cos(m*t),Q@np.sin(m*t)])
    def source_dt(t):return np.array([P[:,1:]@(-m*np.sin(m*t)),Q@(m*np.cos(m*t))])
    def deriv(z):
        v=np.gradient(z,dr,axis=-1,edge_order=2)
        v[...,2:-2]=(-z[...,4:]+8*z[...,3:-1]-8*z[...,1:-3]+z[...,:-4])/(12*dr)
        return v
    def rhs(y,t):
        p,v=y;pr,vr=deriv(y);A=pr-Ep*p/(2*E);C=vr-v/r;D=E*(1-v*v/r**2)-p*p;num=C*C+Kg*r*r*D
        vs=-r*p/E+num/A
        result=np.array([vr,vs]);gt=source_dt(t)
        if args.boundary=='two-fixed':
            result[:,:2]=gt[:,:2];result[:,-2:]=gt[:,-2:]
        else:
            # For y_theta=A y_r+..., physical radial speeds are minus eig(A).
            # Keep only the left incoming eigencomponent at r_min and right at r_max.
            for i in (0,-1):
                gap=r[i]*np.sqrt(-Kg[i]*D[i])
                lo,hi=sorted(((C[i]-gap)/A[i],(C[i]+gap)/A[i]))
                assert lo<0<hi
                natural=result[:,i].copy()
                # Right eigenvectors (1,lo),(1,hi). Replace the incoming coefficient.
                mixed=gt[:,i]-natural
                if i==0:
                    inc=(hi*mixed[0]-mixed[1])/(hi-lo);speed=lo
                else:
                    inc=(mixed[1]-lo*mixed[0])/(hi-lo);speed=hi
                result[:,i]+=inc*np.array([1,speed])
        return result,A,C,D
    y=source_line(t0);height=cumulative_simpson(y[0],x=r,initial=0.);height-=height[len(r)//2];frames=[];heights=[]
    stepcount=int(scale/stride);dt=(t1-t0)/stepcount;guard=(abs(r-packet['center'])<=.00023)
    margins={'min_abs_rr':1e9,'min_D':1e9,'max_K':-1e9,'max_radial_speed':0}
    mid=[]
    for n in range(stepcount+1):
        t=t0+n*dt
        f,A,C,D=rhs(y,t)
        for k,val in [('min_abs_rr',np.min(abs(A[2:-2]))),('min_D',min(D)),('max_K',max(Kg)),('max_radial_speed',max(np.max(abs((C[2:-2]+r[2:-2]*np.sqrt(-Kg[2:-2]*D[2:-2]))/A[2:-2])),np.max(abs((C[2:-2]-r[2:-2]*np.sqrt(-Kg[2:-2]*D[2:-2]))/A[2:-2]))))]:
            margins[k]=(min if k.startswith('min') else max)(margins[k],val)
        if any(not np.isfinite(q) for q in margins.values()) or not np.all(np.isfinite(y)):raise ValueError(('singularity',n))
        if abs(n-stepcount//2)<=2:mid.append(y.copy())
        frames.append(y.copy());heights.append(height.copy())
        if n==stepcount:break
        b=rhs(y+dt*f/2,t+dt/2)[0];c=rhs(y+dt*b/2,t+dt/2)[0];d=rhs(y+dt*c,t+dt)[0]
        height+=dt*(y[1]+2*(y[1]+dt*f[1]/2)+2*(y[1]+dt*b[1]/2)+(y[1]+dt*c[1]))/6
        y+=dt*(f+2*b+2*c+d)/6
        if args.boundary=='two-fixed':
            y[:,:2]=source_line(t+dt)[:,:2];y[:,-2:]=source_line(t+dt)[:,-2:]
    def defects(z,zt,high_order=False):
        p,v=z;der=deriv(z)
        if high_order:der[:,3:-3]=(-z[:,:-6]+9*z[:,1:-5]-45*z[:,2:-4]+45*z[:,4:-2]-9*z[:,5:-1]+z[:,6:])/(60*dr)
        pr,vr=der;A=pr-Ep*p/(2*E);C=vr-v/r;D=E*(1-v*v/r**2)-p*p
        return [max(abs(zt[0,guard]-vr[guard])),max(abs((A*(zt[1]+r*p/E)-C*C-Kg*r*r*D)[guard]/(r[guard]**2*E[guard]**2)))]
    midz=mid[2];mdt=(mid[3]-mid[1])/(2*dt);mdt5=(mid[0]-8*mid[1]+8*mid[3]-mid[4])/(12*dt);tm=(t0+t1)/2
    summary=dict(stride=stride,radial_points=len(r),width=float(r[-1]-r[0]),theta_steps=stepcount,heldout_inner_halfwidth=.00023,
        margins=margins,independent_sixth_radial_fifth_point_angular=defects(midz,mdt5,True),height_r_minus_p_max_interior=float(max(abs(deriv(height)[guard]-y[0,guard]))),switched_defects=defects(midz,mdt),original_projected_defects=defects(source_line(tm),source_dt(tm)),
        end_gap_original=np.max(abs((y-source_line(t1))[:,guard]),axis=1).tolist(),center_end=y[:,len(r)//2].tolist())
    return summary,y,r,np.array(frames),np.array(heights)

middle=(len(fields)-1)//2
scale=4*int(np.ceil(12*args.half_angle/.002*middle/128))
results=[run(stride,half,scale) for stride,half in [(4,middle),(2,middle),(1,middle),(1,round(104*middle/128))]]
outcome=[v[0] for v in results];_,fine,r,history,height=results[2]
for k,(v,y,rr,_,_) in enumerate(results):
    ix=np.array([np.argmin(abs(r-a)) for a in rr]);guard=abs(rr-packet['center'])<=.00023
    v['heldout_gap_to_full_width_finest']=np.max(abs(y[:,guard]-fine[:,ix[guard]]),axis=1).tolist()
f=out/'angular-state.npz';np.savez_compressed(f,r=r,p=history[:,0],u_theta=history[:,1],u=height,theta=np.linspace(t0,t1,len(history)))
receipt=dict(boundary=args.boundary,input_sha256=sha256((out/'angular-pull.json').read_bytes()).hexdigest(),complete_state_sha256=sha256(f.read_bytes()).hexdigest(),center_theta=center,angle_span=t1-t0,returns=outcome)
(out/'angular-tested.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
