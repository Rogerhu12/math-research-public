'use strict';
// R241. All derivatives in the six transport equations hold physical azimuth fixed.
function signedBody({K, g, y, u, rho, chartBasis, pr, fy, sub, meanShift=0, dense=null}) {
    const rays = u.length;
    const states = new Float64Array(6*rays);
    const initial = chartBasis(0,u);
    for (let j=0; j<rays; j++) {
        const [sin,cos] = initial[j];
        let M=0, N=y[0][K];
        for (let k=0;k<K;k++) {
            M+=sin[k]*y[0][k];
            N+=cos[k+1]*y[0][K+k+1];
        }
        states[6*j]=-1/rho[j]-(N+meanShift);
        states[6*j+1]=M;
    }
    function coefficients(i,t,out) {
        const h=g[i+1]-g[i], l=g[i]+h*t, [r,rp,rpp]=pr.at(l);
        const chart=chartBasis(l,u);
        const z=y[i].map((v,j)=>(1-t)**2*(1+2*t)*v+t*(1-t)**2*h*fy[i][j]+t*t*(3-2*t)*y[i+1][j]+t*t*(t-1)*h*fy[i+1][j]);
        const dz=y[i].map((v,j)=>6*t*(t-1)*(v-y[i+1][j])/h+(1-4*t+3*t*t)*fy[i][j]+(3*t*t-2*t)*fy[i+1][j]);
        if(dense)for(let k=0;k<z.length;k++){
            const a=dense[i][0][k],b=dense[i][1][k],p=t*t*(1-t)**2,dp=2*t*(1-t)*(1-2*t);
            z[k]+=p*(a+t*b);dz[k]+=(dp*(a+t*b)+p*b)/h;
        }
        for(let a=0;a<rays;a++) {
            const [sin,cos,J=1,vel=0]=chart[a];
            let M=0,N=z[K],Mu=0,Nu=0,Ml=0,Nl=dz[K];
            for (let k=0;k<K;k++) {
                const mode=2*k+2;
                M+=sin[k]*z[k]; N+=cos[k+1]*z[K+k+1];
                Mu+=mode*cos[k+1]*z[k]; Nu-=mode*sin[k]*z[K+k+1];
                Ml+=sin[k]*dz[k]; Nl+=cos[k+1]*dz[K+k+1];
            }
            Mu/=J; Nu/=J; Ml-=vel*Mu; Nl-=vel*Nu;
            N+=meanShift;
            const L=(M*M-r*rpp)/N;
            const f=Ml-(2*M*Mu-L*Nu)/N+rp*M/r, k=Nl-Mu-r*rp*L-rp*N/r;
            out[4*a]=L; out[4*a+1]=M/r; out[4*a+2]=f; out[4*a+3]=k/r;
            maxForcing=Math.max(maxForcing,Math.hypot(f,k/r));
        }
    }
    function rhs(state,coef,out) {
        for(let j=0;j<rays;j++) {
            const z=6*j,c=4*j,L=coef[c],p=coef[c+1];
            const a=state[z],b=state[z+1],e=state[z+2],P=state[z+3],Q=state[z+4],S=state[z+5];
            out[z]=L*e-coef[c+3]; out[z+1]=p*e+coef[c+2]; out[z+2]=-L*a-p*b;
            out[z+3]=L*S; out[z+4]=p*S+e; out[z+5]=-L*P-p*Q-b;
        }
    }
    let fullGram=0, distance=0, tangentD=0, frameError=0, maxForcing=0;
    const stage=states.slice(), ks=Array.from({length:4},()=>states.slice());
    let left=new Float64Array(4*rays), mid=left.slice(), right=left.slice();
    for(let i=0;i<g.length-1;i++) {
        const h=g[i+1]-g[i], n=Math.max(sub,Math.ceil(h/.001)), dt=h/n;
        coefficients(i,0,left);
        for(let j=0;j<n;j++) {
            coefficients(i,(j+.5)/n,mid); coefficients(i,(j+1)/n,right);
            rhs(states,left,ks[0]);
            for(let k=0;k<states.length;k++) stage[k]=states[k]+dt*ks[0][k]/2;
            rhs(stage,mid,ks[1]);
            for(let k=0;k<states.length;k++) stage[k]=states[k]+dt*ks[1][k]/2;
            rhs(stage,mid,ks[2]);
            for(let k=0;k<states.length;k++) stage[k]=states[k]+dt*ks[2][k];
            rhs(stage,right,ks[3]);
            for(let k=0;k<states.length;k++) states[k]+=dt*(ks[0][k]+2*ks[1][k]+2*ks[2][k]+ks[3][k])/6;
            const r=pr.at(g[i]+(j+1)*dt)[0];
            for(let a=0;a<rays;a++) {
                const z=6*a, P=states[z+3], Q=states[z+4], S=states[z+5];
                const vv=(P*P+Q*Q+S*S)/(r*r), w=Q/r+vv/2;
                fullGram=Math.max(fullGram,Math.abs(w)+Math.hypot(P/r,w));
                distance=Math.max(distance,Math.sqrt(vv));
                tangentD=Math.max(tangentD,Math.hypot(P,Q)/r);
                frameError=Math.max(frameError,Math.hypot(states[z],states[z+1],states[z+2]));
            }
            [left,right]=[right,left];
        }
    }
    return {fullGram,distance,tangentD,frameError,measuredC:maxForcing,rays,nodes:g.length};
}
signedBody.supportsDense=true;
module.exports={signedBody};
