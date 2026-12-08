'use strict';
// n is hoop curvature, m mixed; frame columns X,U,T,N are in fixed Cartesian axes.
// Only half-turn symmetry is enforced. Each reflected planar axis is free.
const W=require('./weak_asymmetric_true_waist');
const c=.43,r0=.47,fd=[.8,-.2,4/105,-1/280],fd2=[8/5,-1/5,8/315,-1/560];
function run(amp=.000006,Q=1024,steps=640,depth=.11,samples=24,collect=false){
 if(!Number.isInteger(Q)||Q<16||!Number.isInteger(steps)||steps<1||!(depth>0))throw Error('invalid grid');
 const w=W.family(amp),dq=Math.PI/Q,dt=depth/steps,dim=14,y=new Float64Array(Q*dim);
 const wrap=j=>(j%Q+Q)%Q,dimAt=(a,j,k)=>{const t=wrap(j);const flip=((j-t)/Q)%2&&k>=2&&(k-2)%3!==2?-1:1;return flip*a[dim*t+k];};
 for(let j=0;j<Q;j++){const v=w.at(j*dq),k=dim*j;y[k]=v.n;y[k+1]=0;y.set(v.X,k+2);y.set([0,0,1],k+5);y.set(v.T,k+8);y.set(v.N,k+11);}
 const ell=new Float64Array(Q),ks=Array.from({length:4},()=>new Float64Array(y.length)),u=new Float64Array(y.length);
 function rate(s,a,b){const r=r0*Math.cosh(c*s),p=c*r0*Math.sinh(c*s);
 for(let j=0;j<Q;j++){const k=j*dim;ell[j]=(a[k+1]*a[k+1]-c*c)/a[k];}
 for(let j=0;j<Q;j++){const k=dim*j,n=a[k],m=a[k+1],l=ell[j];let dl=0,dm=0;
 for(let h=1;h<=4;h++){const j1=wrap(j+h),j2=wrap(j-h);dl+=fd[h-1]*(ell[j1]-ell[j2]);dm+=fd[h-1]*(a[j1*dim+1]-a[j2*dim+1]);}
 b[k]=(dm/dq+p*(l-n))/r;b[k+1]=(dl/dq-2*p*m)/r;
 for(let v=0;v<3;v++){const U=a[k+5+v],T=a[k+8+v],N=a[k+11+v];b[k+2+v]=U;b[k+5+v]=l*N;b[k+8+v]=m*N;b[k+11+v]=-l*U-m*T;}
 }}
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],saved=[],sum={amp,Q,steps,depth,G:0,C:0,Cform:0,nmin:1e99,Kgap:0,mirrorDeparture:0,frameDeparture:0};
 function record(s,last){const r=r0*Math.cosh(c*s),p=c*r0*Math.sinh(c*s),row=[];for(let j=0;j<Q;j++){const k=dim*j,m=y[k+1],n=y[k],l=(m*m-c*c)/n,U=Array.from(y.slice(k+5,k+8)),N=Array.from(y.slice(k+11,k+14)),V=[],B=[],C=[],X=Array.from(y.slice(k+2,k+5)),T=Array.from(y.slice(k+8,k+11));
 for(let v=0;v<3;v++){let a=0,b=0,d=-205/72*X[v];for(let h=1;h<=4;h++){const hi=dimAt(y,j+h,2+v),lo=dimAt(y,j-h,2+v);a+=fd[h-1]*(hi-lo);b+=fd[h-1]*(dimAt(y,j+h,5+v)-dimAt(y,j-h,5+v));d+=fd2[h-1]*(hi+lo);}V[v]=a/(dq*r);B[v]=b/(dq*r);C[v]=d/(dq*dq*r*r);}
 const E=dot(U,U),F=dot(U,V),G=dot(V,V),d=E*G-F*F,N0=cross(U,V),nn=Math.sqrt(dot(N0,N0));for(let v=0;v<3;v++)N0[v]/=nn;
 const a=dot(N,N0)*l,b=dot(B,N0),cc=dot(C,N0),H=(G*a-2*F*b+E*cc)/(2*d),K=(a*cc-b*b)/d,cv=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K)),ge=(Math.abs(E+G-2)+Math.hypot(E-G,2*F))/2;
 sum.G=Math.max(sum.G,ge);sum.C=Math.max(sum.C,cv);sum.Kgap=Math.max(sum.Kgap,Math.abs(K+c*c));sum.Cform=Math.max(sum.Cform,Math.abs(l+n)/2+Math.hypot((l-n)/2,m));sum.nmin=Math.min(sum.nmin,n);
 if(last){const js=wrap(-j);sum.mirrorDeparture=Math.max(sum.mirrorDeparture,Math.abs(n-y[js*dim]));sum.frameDeparture=Math.max(sum.frameDeparture,Math.abs(U[2]-y[js*dim+7]));}
 if(collect)row.push({q:j*dq,X,U,T,N,l,m,n});}
 if(collect)saved.push({s,r,p,rows:row});}
 record(0,false);let next=1;for(let i=0;i<steps;i++){const s=i*dt;rate(s,y,ks[0]);for(let j=1;j<=3;j++){const h=dt*(j===3?1:.5);for(let k=0;k<y.length;k++)u[k]=y[k]+h*ks[j-1][k];rate(s+h,u,ks[j]);}
 for(let k=0;k<y.length;k++)y[k]+=dt/6*(ks[0][k]+2*ks[1][k]+2*ks[2][k]+ks[3][k]);if((i+1)*samples>=next*steps||i+1===steps){record((i+1)*dt,i+1===steps);next++;}}
 if(!Number.isFinite(sum.G)||!(sum.nmin>0))throw Error('singular positive hoop-curvature chart');
 return collect?{summary:sum,rings:saved}:sum;
}
module.exports={run};if(require.main===module)process.stdout.write(JSON.stringify(run(...process.argv.slice(2).map(Number)))+'\n');