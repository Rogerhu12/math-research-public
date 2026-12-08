'use strict';
const A=require('./chord_scaled_seed');
const dot=(a,b)=>a[0]*b[0]-a[1]*b[1],lin=(a,b,t=1)=>a.map((v,j)=>v+t*b[j]),rad=(s)=>Math.sqrt(s);
function describe(scale,ks,n=1200){
 const p=A.create(scale),g=k=>{if(k===0||k===12)return p.KH[k===0?0:1];return [ks[k-1],ks[k+10]];};
 const field=(s,y,t,only=false)=>{
 const z=p.fields(s),i=Math.min(11,Math.floor(s*12)),u=12*s-i,k0=g(i),k1=g(i+1),k=k0.map((v,j)=>v+(k1[j]-v)*u),dx=z.h1.map((v,j)=>k[0]*v+k[1]*z.h2[j]),alpha=s<=.25?1:s>=.75?-1:2-4*s,B=z.B,aa=z.A,P=z.P,R=z.R,
 a=dot(y,z.p)-y[3],T=a+y[2]*R,S=a-y[2]*R,pt=lin(B,aa,alpha),v=z.V,
 D=[dx[0]-y[2]*v[0],dx[1]-y[2]*v[1],dot(y,v),dot(z.p,dx)],
 h=Math.sqrt((T-t)*(t-S)/P),h1=alpha*(t-S)/(P*h),h2=(T-t)/(P*h),
 cov=[h1*aa[0]-h2*B[0],-h1*aa[1]+h2*B[1]],norm=[cov[0]+z.p[0]*(z.p[0]*cov[0]+z.p[1]*cov[1])/P,-cov[1]+z.p[1]*(z.p[0]*cov[0]+z.p[1]*cov[1])/P];
 const M=v=>dot(v,v)+dot(z.p,v)**2/P,mean=(h1*M(aa)/k[0]+h2*M(B)/k[1])/2,K=alpha*(z.D/P)**2/(k[0]*k[1]),C=Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-K));
 if(only)return {C,s,h,norms:k,rho:Math.sqrt(y[2]**2+dot(y,y)+(y[3]+t)**2)};
 
 let deriv=D.slice();
 for(let i=0;i<3;i++)deriv.push(dx[0]*y[7+i]+dx[1]*y[10+i]);
 for(let j=0;j<2;j++){
 const u=(j===0?pt[0]:-pt[1])/P;
 for(let i=0;i<3;i++)deriv.push(-u*(z.p[0]*y[7+i]+z.p[1]*y[10+i])-cov[j]*y[13+i]);
 }
 for(let i=0;i<3;i++)deriv.push(norm[0]*y[7+i]+norm[1]*y[10+i]);return deriv;
 };
 const out=[];
 for(const t of [0,.25,.5,.75,1]){
 let y=[...p.init,0,0,0,1,0,0,0,Math.sqrt(2),0,0,0,1],max=0,peak=0,minh=1e6,points=[],diam=0,length=0,mind=1e6,reachUpper=1e6;
 for(let i=0;i<=n;i++){
 const s=i/n,o=field(s,y,t,true);if(o.C>max){max=o.C;peak=s;}minh=Math.min(minh,o.h);let X=y.slice(4,7),N=y.slice(13,16);for(const old of points){const u=X.map((v,i)=>v-old.X[i]),r2=u.reduce((a,x)=>a+x*x,0),nn=Math.abs(u.reduce((a,x,j)=>a+x*old.N[j],0));diam=Math.max(diam,Math.sqrt(r2));if(nn>1e-10)reachUpper=Math.min(reachUpper,r2/(2*nn));}
 if(i&&points.length){let old=points.at(-1).X;length+=Math.hypot(...X.map((v,j)=>v-old[j]));}points.push({X,N});if(i===n)break;
 const f=field(s,y,t),v=field((i+.5)/n,lin(y,f,1/(2*n)),t),w=field((i+.5)/n,lin(y,v,1/(2*n)),t),e=field((i+1)/n,lin(y,w,1/n),t);
 y=y.map((x,j)=>x+(f[j]+2*v[j]+2*w[j]+e[j])/(6*n));
 }
 out.push({t,peak,C:max,minh,Dsample:diam,reachUpper,length,r4:y.slice(0,4).map((x,i)=>x-p.end[i]),Fend:y.slice(4,7)});
 }return out;
}
module.exports={describe};