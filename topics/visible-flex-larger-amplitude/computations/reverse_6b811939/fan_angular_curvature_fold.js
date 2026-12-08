'use strict';
const dot=(a,b)=>a[0]*b[0]-a[1]*b[1],add=(a,b,t=1)=>[a[0]+t*b[0],a[1]+t*b[1]],sc=(a,t)=>[a[0]*t,a[1]*t],sub=(a,b)=>add(a,b,-1);
function solve(a,b,u,v){const det=a[1]*b[0]-a[0]*b[1];return [(-u*b[1]+v*a[1])/det,(a[0]*v-b[0]*u)/det];}
function step(x){if(x<=0)return 0;if(x>=1)return 1;return 1/(1+Math.exp(1/x-1/(1-x)));}
function run(delta=.002,nx=40,nq=80,mu=4.5,tm=-13/15,x0=.82,x1=.855){
 const dx=(x1-x0)/nx,V=2.5,dq=delta*V/nq,d=2*mu,alpha=-1;
 const X=Array.from({length:nx+1},(_,i)=>x0+i*dx);
 const S0=.5-mu*(1+tm),T=x=>.5+mu*(1-tm-2*x),beta=q=>1-2*step((q/delta-.2)/.65);
 const y0=new Float64Array(2+6*(nx+1));y0[0]=S0;
 X.forEach((x,i)=>{const o=2+6*i;y0[o+1]=1/Math.sqrt(x);y0[o+3]=1/(2*x**1.5);y0[o+5]=mu*Math.sqrt(x);});
 const combine=(y,f,h)=>Float64Array.from(y,(v,i)=>v+h*f[i]);
 function rate(q,y,save){
 const S=y[0],s=y[1],be=beta(q),Sp=be*s,sp=4*mu*(be-1),out=new Float64Array(y.length),rows=[];
 out[0]=Sp;out[1]=sp;
 function at(i,v,z,keep){
 const j=Math.min(nx,i+1),x=X[i]+v*(X[j]-X[i]),I=2+6*i,J=2+6*j,ar=k=>y[I+k]*(1-v)+y[J+k]*v;
 const p=[ar(0),ar(1)],A=[ar(2),ar(3)],l=[ar(4),ar(5)],B=z.slice(0,2),Bq=z.slice(2,4),L=T(x)-S,P=-1-dot(p,p),pq=sc(B,be),Pq=-2*dot(p,pq);
 const f=-d/(2*L)-dot(p,A)/P,g=s/(2*L)-dot(p,B)/P,H=add(sc(B,f),A,g),Aq=sc(H,be);
 const fq=-d*Sp/(2*L*L)-(dot(pq,A)+dot(p,Aq))/P+dot(p,A)*Pq/(P*P);
 const gq=sp/(2*L)+s*Sp/(2*L*L)-(dot(pq,B)+dot(p,Bq))/P+dot(p,B)*Pq/(P*P);
 const Hq=add(add(sc(B,fq),Bq,f),add(sc(A,gq),Aq,g));
 if(keep){const la=L/(2*P),laq=-Sp/(2*P)-L*Pq/(2*P**2),lq=sc(B,la*be);
 out[I]=pq[0];out[I+1]=pq[1];out[I+2]=Aq[0];out[I+3]=Aq[1];out[I+4]=lq[0];out[I+5]=lq[1];
 if(save){const b=solve(A,B,d/2+la*dot(p,A),s/2-la*dot(p,B));
 const u=laq*dot(p,A)+la*dot(pq,A)-dot(sub(b,sc(p,la)),Aq),w=sp/2-laq*dot(p,B)-la*dot(pq,B)-dot(add(b,sc(p,la)),Bq);
 const bq=solve(A,B,u,w),flat=sub(b,l),flatq=sub(bq,lq);
 rows.push({x,p,A,B,flat,flatq,P,L,S,T:T(x),be});}}
 return [...sc(H,alpha),...sc(Hq,alpha)];}
 let z=[Math.cosh(q)/Math.sqrt(x0),Math.sinh(q)/Math.sqrt(x0),Math.sinh(q)/Math.sqrt(x0),Math.cosh(q)/Math.sqrt(x0)];
 for(let i=0;i<=nx;i++){const f1=at(i,0,z,true);if(i===nx)break;const zc=(f,h)=>z.map((u,k)=>u+h*f[k]),f2=at(i,.5,zc(f1,dx/2),false),f3=at(i,.5,zc(f2,dx/2),false),f4=at(i,1,zc(f3,dx),false);z=z.map((u,k)=>u+dx*(f1[k]+2*f2[k]+2*f3[k]+f4[k])/6);}
 return{out,rows};}
 let y=y0,detmin=Infinity,support=Infinity,Cmax=0,errXq=0,errG=0,errII=0,Kpos=0,Kneg=0;
 for(let j=0;j<=nq;j++){const q=dq*j,s=rate(q,y,true),rs=s.rows;
 for(let i=0;i<=nx;i++){const a=rs[i],x=a.x,p=a.p,dxq=a.flatq;
 
 const derv=k=>i===0?(-3*rs[0].flat[k]+4*rs[1].flat[k]-rs[2].flat[k])/(2*dx):i===nx?(3*rs[i].flat[k]-4*rs[i-1].flat[k]+rs[i-2].flat[k])/(2*dx):(rs[i+1].flat[k]-rs[i-1].flat[k])/(2*dx);
 const dxx=[derv(0),derv(1)],met=(u,v)=>dot(u,v)+dot(u,p)*dot(v,p),E=met(dxx,dxx),F=met(dxx,dxq),G=met(dxq,dxq),de=E*G-F*F;
 detmin=Math.min(detmin,Math.abs(dxx[0]*dxq[1]-dxx[1]*dxq[0]));errXq=Math.max(errXq,Math.hypot(dxq[0]+2*mu*x**1.5,dxq[1]));errG=Math.max(errG,Math.abs(E/(9*mu*mu*(1-x))-1),Math.abs(G/(4*mu*mu*x**3)-1),Math.abs(F/Math.sqrt(E*G)));
 for(let h=0;h<=8;h++){const t=h/8,ht=Math.sqrt((a.T-t)*(t-a.S)/a.P),u=(t-a.S)*alpha/(a.P*ht),v=-(a.T-t)*a.be/(a.P*ht),l=u*dot(a.A,dxx),m=u*dot(a.A,dxq),n=v*dot(a.B,dxq),H=(l*G+n*E-2*m*F)/(2*de),K=(l*n-m*m)/de,C=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K));support=Math.min(support,ht);Cmax=Math.max(Cmax,C);if(a.be<-.98)Kpos=Math.max(Kpos,K);if(a.be>.98)Kneg=Math.min(Kneg,K);
 const th=tm+(t-.5)/mu,Cx=Math.sqrt((1+th)/(36*mu*mu*x*(1-x)**3*(1-th-2*x))),Cq=Math.sqrt((1-th-2*x)/(4*mu*mu*(1+th)*x**3*(1-x)));errII=Math.max(errII,Math.abs(C-Math.max(Cx,Math.abs(a.be)*Cq)));}
 }
 if(j===nq)break;const a=s.out,b=rate(q+dq/2,combine(y,a,dq/2),false).out,c=rate(q+dq/2,combine(y,b,dq/2),false).out,d4=rate(q+dq,combine(y,c,dq),false).out;y=Float64Array.from(y,(u,k)=>u+dq*(a[k]+2*b[k]+2*c[k]+d4[k])/6);}
 return{delta,nx,nq,nt:9,mu,tm,x0,x1,detmin,support,Cmax,errXq,errG,errII,Kpos,Kneg};}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run(...process.argv.slice(2).map(Number))));