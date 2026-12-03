'use strict';
// Finite Cartesian trial for the original radial frame and position equations.
// All samples are diagnostics; a separate full-cell residual bound validates them.
const {fft}=require('./fixed_chart_signed_body.cjs');
const {freeGeometry}=require('./free_equator_geometry.cjs');
function fixedChartCartesian(eq,options={}) {
    const n=options.rays||512, chartEnd=options.chartEnd||.8;
    if(n<32 || (n&(n-1))) throw Error('Reference angle count must be a power of two.');
    const freq=eq.core_frequencies, coeff=eq.core_coefficients_hex.map(options.hex);
    const theta=Float64Array.from({length:n},(_,i)=>2*Math.PI*i/n);
    const q=new Float64Array(n), qp=new Float64Array(n);
    for(let j=0;j<n;j++)for(let k=0;k<freq.length;k++){
        const m=freq[k],a=(1-m*m)*coeff[k];
        q[j]+=a*Math.sin(m*theta[j])/m;
        qp[j]+=a*Math.cos(m*theta[j]);
    }
    function weight(l) {
        const x=Math.max(0,Math.min(1,l/chartEnd));
        return [1-x*x*x*(10-15*x+6*x*x),-30*x*x*(1-x)**2/chartEnd];
    }
    const reader=function fixedCartesian({K,g,y,pr,fy,sub=3,meanShift=0,dense=null}) {
        if(4*K>=n)throw Error('Reference angle count must resolve the input.');
        const physicalEnd=options.physicalEnd??g.at(-1);
        if(!(physicalEnd>g.at(-2)) || Math.abs(physicalEnd-g.at(-1))>Number.EPSILON*Math.max(1,Math.abs(physicalEnd)))
            throw Error('A fixed-domain endpoint extension may cover at most one binary64 ulp.');
        const sin=Array.from({length:K},(_,k)=>Float64Array.from(theta,t=>Math.sin((2*k+2)*t)));
        const cos=Array.from({length:K},(_,k)=>Float64Array.from(theta,t=>Math.cos((2*k+2)*t)));
        const state=new Float64Array(12*n),temp=state.slice();
        const labels=Float64Array.from(theta,(t,j)=>t+q[j]);
        const initial=freeGeometry(eq,y[0],labels,options.hex);
        if(initial.mean_shift!==meanShift)throw Error('Original equatorial normalization changed');
        for(let j=0;j<n;j++)for(let a=0;a<3;a++){
            state[a*n+j]=initial.gamma[j][a];
            state[(3+a)*n+j]=+(a===2);
            state[(6+a)*n+j]=initial.T[j][a];
            state[(9+a)*n+j]=initial.normal[j][a];
        }
        const stage=Array.from({length:4},()=>state.slice());
        const dre=new Float64Array(n),dim=dre.slice(),dstate=state.slice();
        const sampleDegree=options.sampleDegree??0,sampleSubcells=options.sampleSubcells??1;
        if(!Number.isInteger(sampleDegree)||sampleDegree<0||!Number.isInteger(sampleSubcells)||sampleSubcells<1||
           (sampleDegree>0&&typeof options.onSample!=='function'))throw Error('Invalid polynomial trial sampling.');
        if(options.onStart)options.onStart({K,g,y,fy,dense,meanShift,n,theta,physicalEnd});
        let minJ=Infinity,minAbsN=Infinity,maxForcing=0,maxFrameDefect=0,maxRadius=0,minSupport=Infinity,steps=0;
        function derivatives(z) {
            for(let a=0;a<12;a++){
                dre.set(z.subarray(a*n,(a+1)*n));dim.fill(0);fft(dre,dim);
                for(let j=0;j<n;j++){
                    const k=j<n/2?j:j-n,x=dre[j];
                    dre[j]=-k*dim[j];dim[j]=k*x;
                    if(j===n/2)dre[j]=dim[j]=0;
                }
                fft(dre,dim,true);dstate.set(dre,a*n);
            }
        }
        function original(i,t,out) {
            const h=g[i+1]-g[i],l=g[i]+h*t,[r,rp,rpp]=pr.at(l),[w,wp]=weight(l);
            const z=new Float64Array(2*K+1),dz=z.slice();
            for(let k=0;k<z.length;k++){
                z[k]=(1-t)**2*(1+2*t)*y[i][k]+t*(1-t)**2*h*fy[i][k]+t*t*(3-2*t)*y[i+1][k]+t*t*(t-1)*h*fy[i+1][k];
                dz[k]=6*t*(t-1)*(y[i][k]-y[i+1][k])/h+(1-4*t+3*t*t)*fy[i][k]+(3*t*t-2*t)*fy[i+1][k];
                if(dense){
                    const a=dense[i][0][k],b=dense[i][1][k],p=t*t*(1-t)**2,dp=2*t*(1-t)*(1-2*t);
                    z[k]+=p*(a+t*b);dz[k]+=(dp*(a+t*b)+p*b)/h;
                }
            }
            for(let j=0;j<n;j++){
                const J=1+w*qp[j],V=wp*q[j],adv=V/J;
                let M=0,N=z[K]+meanShift,Mx=0,Nx=0,Ml=0,Nl=dz[K];
                for(let k=0;k<K;k++){
                    const s=sin[k][j],c=cos[k][j],m=2*k+2;
                    M+=s*z[k];N+=c*z[K+k+1];
                    Mx+=m*c*z[k];Nx-=m*s*z[K+k+1];
                    Ml+=s*dz[k];Nl+=c*dz[K+k+1];
                }
                if(!(J>0 && N<0 && r>0))throw Error('Original chart or negative N branch lost.');
                const L=(M*M-r*rpp)/N;
                const f=Ml-adv*Mx-(2*M*Mx-L*Nx)/(J*N)+rp*M/r;
                const k=Nl-adv*Nx-Mx/J-r*rp*L-rp*N/r;
                out[j]=L;out[n+j]=M/r;out[2*n+j]=f;out[3*n+j]=k/r;out[4*n+j]=adv;
                minJ=Math.min(minJ,J);minAbsN=Math.min(minAbsN,-N);
                maxForcing=Math.max(maxForcing,Math.hypot(f,k/r));
            }
        }
        function rhs(z,c,out) {
            derivatives(z);
            for(let j=0;j<n;j++){
                const L=c[j],p=c[n+j],adv=c[4*n+j];
                for(let a=0;a<3;a++){
                    const k=a*n+j,A=z[k+3*n],T=z[k+6*n],N=z[k+9*n];
                    out[k]=adv*dstate[k]+A;
                    out[k+3*n]=adv*dstate[k+3*n]+L*N;
                    out[k+6*n]=adv*dstate[k+6*n]+p*N;
                    out[k+9*n]=adv*dstate[k+9*n]-L*A-p*T;
                }
            }
        }
        function read(l) {
            for(let j=0;j<n;j++){
                const vectors=Array.from({length:4},(_,a)=>Array.from({length:3},(_,k)=>state[(3*a+k)*n+j]));
                const dot=(a,b)=>a.reduce((v,x,k)=>v+x*b[k],0);
                maxRadius=Math.max(maxRadius,Math.hypot(...vectors[0]));
                minSupport=Math.min(minSupport,dot(vectors[0],vectors[3]));
                for(let a=1;a<4;a++)for(let b=a;b<4;b++)
                    maxFrameDefect=Math.max(maxFrameDefect,Math.abs(dot(vectors[a],vectors[b])-(a===b?1:0)));
            }
        }
        let left=new Float64Array(5*n),mid=left.slice(),right=left.slice();
        for(let i=0;i<g.length-1;i++){
            const rightEnd=i===g.length-2?physicalEnd:g[i+1],h=rightEnd-g[i],fraction=h/(g[i+1]-g[i]);
            const samples=sampleDegree*sampleSubcells;
            let count=Math.max(sub,Math.ceil(h/(options.maxStep||.0005)),Math.ceil(h*n/2));
            if(samples)count=Math.ceil(count/samples)*samples;
            const dt=h/count,stride=samples?count/samples:0;
            if(samples)options.onSample({index:i,sample:0,samples,l:g[i],state,n,theta});
            original(i,0,left);
            for(let s=0;s<count;s++){
                original(i,fraction*(s+.5)/count,mid);original(i,fraction*(s+1)/count,right);
                rhs(state,left,stage[0]);
                for(let j=0;j<state.length;j++)temp[j]=state[j]+dt*stage[0][j]/2;
                rhs(temp,mid,stage[1]);
                for(let j=0;j<state.length;j++)temp[j]=state[j]+dt*stage[1][j]/2;
                rhs(temp,mid,stage[2]);
                for(let j=0;j<state.length;j++)temp[j]=state[j]+dt*stage[2][j];
                rhs(temp,right,stage[3]);
                for(let j=0;j<state.length;j++)state[j]+=dt*(stage[0][j]+2*stage[1][j]+2*stage[2][j]+stage[3][j])/6;
                steps++;read(g[i]+(s+1)*dt);[left,right]=[right,left];
                if(samples&&(s+1)%stride===0)options.onSample({index:i,sample:(s+1)/stride,samples,l:g[i]+(s+1)*dt,state,n,theta});
            }
            if(options.onCell) options.onCell({index:i,l:rightEnd,state,stats:{maxRadius,minSupport,maxFrameDefect}});
        }
        if(options.onFinish) options.onFinish({state,n,theta});
        return {kind:'finite Cartesian frame and position trial; no continuous certificate',
            rays:n,nodes:g.length,steps,maxRadius,minFrameSupport:minSupport,maxFrameDefect,minJ,minAbsN,
            meanShift,initial_axis_gap:initial.G,physicalEnd,storedGridEnd:g.at(-1),
            endpointExtension:physicalEnd-g.at(-1)};

    };
    reader.supportsDense=true;
    return reader;
}
module.exports={fixedChartCartesian};
