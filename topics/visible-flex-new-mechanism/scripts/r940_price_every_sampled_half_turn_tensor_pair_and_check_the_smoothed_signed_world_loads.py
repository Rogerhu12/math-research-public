"""Use the returned harmonic field; price actual orbit pairs and signed derivatives with no new disk solve."""
import json
import sys
import hashlib
from pathlib import Path
import numpy as np
from r940_smooth_both_signed_rigid_motion_lower_bounds_by_quaternion_log_trace_exp import signed_lower
import r940_vary_the_true_single_moving_cap_over_its_stationary_shell_at_the_fixed_thick_high_excess_metric as sg
import r940_optimize_the_complete_gram_in_the_solved_harmonic_chart_and_both_full_material_motion_signs as full
from r940_optimize_the_complete_gram_in_the_solved_harmonic_chart_and_both_full_material_motion_signs import branch,disk,marks


def main():
    cp,rp,wp,uf,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);cfg=json.loads(cp.read_text())
    sha=hashlib.sha256(wp.read_bytes()).hexdigest()
    if sha!=cfg['world_sha']:raise ValueError('actual world')
    ref=disk.FastProfile(rp,cfg['reference_parameters']);raw=np.load(wp);field=np.load(uf)
    if str(field['predecessor'])!=sha:raise ValueError('harmonic world')
    n,m=int(field['grid_n']),int(field['grid_m']);mesh,N=disk.polar_mesh(ref,n,m)
    inv=marks.Inverse(mesh,N,m,field['harmonic_correction'])
    def world(x):
        w=branch.state(ref,cfg,raw['base_coefficients'],np.maximum(abs(x),1.e-13),np.angle(x))
        return w,w.evaluate(raw['pose'],raw['coefficients'])
    count=96;rr=np.r_[np.geomspace(.0005,.018,24),np.linspace(.019,.98,50)]
    angles=2*np.pi*(np.arange(count)+.271)/count
    z=(rr[:,None]*np.exp(1j*angles)).ravel();x,e=sg.inverse_marks(inv,z)
    _,A,B=inv.at(x);t=np.angle(x);xr=A*np.cos(t)+B*np.sin(t);xt=abs(x)*(-A*np.sin(t)+B*np.cos(t))
    ez=np.conj(z)/abs(z);J=np.stack((xr*ez,xt*ez),axis=1)
    J=np.stack((J.real,J.imag),axis=1)
    if np.min(np.linalg.det(J))<=0:raise ArithmeticError('inverse rank')
    blocks=[]
    for a in range(0,len(x),1400):
        sl=slice(a,a+1400);F=world(x[sl])[1][:,1:3]
        E=np.linalg.solve(J[sl].transpose(0,2,1),F)
        blocks.append(E@E.transpose(0,2,1))
    G=np.concatenate(blocks).reshape(-1,count,2,2);floors=[]
    for i,Q in enumerate(G):
        det=np.linalg.det(Q);s0=Q[:,0,0];s1=Q[:,0,1];s2=Q[:,1,1]
        tr=(s0[:,None]*s2+s2[:,None]*s0-2*s1[:,None]*s1)/det
        prod=det[:,None]/det
        h=(tr+np.sqrt(np.maximum(0.,tr*tr-4*prod)))/2
        k,j=np.unravel_index(h.argmax(),h.shape);lam=h[k,j];floors.append([float((lam-1)/(lam+1)),float(rr[i]),int(k),int(j),float(lam)])
    floors.sort(reverse=True)
    print('REGISTERED_HALF_TURN_TENSOR_PAIR_LOWER',floors[:5],'inverse',e,flush=True)
    # Reuse the positive and negative weights of the already returned selected shell exactly.
    nr=64;R=np.unique(np.r_[np.geomspace(.0004,.13,24),np.linspace(.017,.99,65)])
    ang=np.arange(nr)*2*np.pi/nr;z=(R[:,None]*np.exp(1j*ang)).ravel();x,e=sg.inverse_marks(inv,z)
    ww,F=world(x);P=F[:,0];Rm,Ym,Sm,_=sg.shell_model.shell(.275,32)
    Sm=Sm.reshape(-1,32,3)[np.unique(np.r_[0,np.arange(3,len(Rm)-1,5),len(Rm)-1])].reshape(-1,3)
    idx=np.roll(np.arange(len(x)).reshape(-1,nr),-nr//2,axis=1).ravel()
    def pair(P):return np.vstack((P,Sm)),np.vstack((marks.compensate(P[idx],np.pi),Sm))
    X,Y=pair(P);data=[]
    dp=[np.asarray(c[:,0]) for c in ww.columns(raw['pose'])]
    for tag,sign in [('p',1),('m',-1)]:
        ii=field[tag+'ids'];wt=field[tag+'weights'];v,R0,b=marks.align(X,Y,ii,wt,sign)
        for tau in [1e-4,.001]:
            val,gx,gy,extra=signed_lower(X,Y,ii,wt,sign,tau,True)
            load=gx[:len(P)].copy();np.add.at(load,idx,marks.compensate(gy[:len(P)],-np.pi))
            primal=[]
            for V in [dp[2],dp[4]]:
                theory=float((V*load).sum());prices=[];rawprices=[]
                for a in [-1e-6,1e-6]:
                    P2=P+a*V;Q,H=pair(P2)
                    prices.append(signed_lower(Q,H,ii,wt,sign,tau)[0])
                    rawprices.append(np.sqrt(marks.align(Q,H,ii,wt,sign)[0]))
                primal.append([theory,float((prices[1]-prices[0])/2e-6),float((rawprices[1]-rawprices[0])/2e-6)])
            row=dict(sign=sign,tau=tau,actual=np.sqrt(v),lower=val,weights_sum=float(wt.sum()),report=extra,
                     lower_and_checked_directions=primal)
            data.append(row);print('TRUE_WEIGHTED_SIGN_AND_SMOOTH_QUATERNION_DERIVATIVE',json.dumps(row),flush=True)
    (out/'signed-and-radial-orbit-test.json').write_text(json.dumps(dict(world=sha,phase_half_turn=True,
            grid=[n,m],floors=floors,signs=data,inverse=e)))
if __name__=='__main__':main()
