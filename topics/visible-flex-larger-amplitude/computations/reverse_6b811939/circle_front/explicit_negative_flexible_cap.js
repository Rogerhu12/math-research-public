'use strict';
// Negative-curvature partner of the R1421 cap. Units K0>0; outward orientation is +z at its pole.
function point(a,x,y,K0=1){
 if(!(a>0&&K0>0))throw Error('positive a,K0 required');
 const e=[a,-1/a],p=[x,y],d=x*x+y*y,k=1+d,t=[a*x,-y/a],c=e[0]+e[1],h=x*t[0]+y*t[1],tau=t[0]**2+t[1]**2,W=k-tau,rt=Math.sqrt(W),C=Math.sqrt(K0);
 if(!(W>0))throw Error('outside regular negative cap');const F=p.map((v,i)=>2*((1+d/3)*v-2*h*t[i]/3)/C);
 // (W^(3/2)-1)/c= -h(1+sqrt(W)+W)/(1+sqrt(W)), including c=0.
 F.push(-4*h*(1+rt+W)/(3*C*(1+rt)));
 const N=[2*rt*t[0]/k,2*rt*t[1]/k,1-2*tau/k],X=[],dN=[],F2=[];
 const dot=(a,b)=>a.reduce((z,p,i)=>z+p*b[i],0);
 for(let j=0;j<2;j++){const dt=[j===0?e[0]:0,j===1?e[1]:0],dk=2*p[j],dg=2*t[j]*e[j],dw=-c*t[j]/rt;
 X.push([0,1].map(i=>2/C*(k*Number(i===j)-2*t[i]*t[j])).concat(-4*rt*t[j]/C));
 dN.push([0,1].map(i=>2*(dw*t[i]+rt*dt[i])/k-2*rt*t[i]*dk/(k*k)).concat(-2*dg/k+2*tau*dk/(k*k)));F2.push([]);
 for(let l=0;l<2;l++)F2[j].push([0,1].map(i=>2/C*(2*p[l]*Number(i===j)-2*(e[l]*Number(i===l)*t[j]+t[i]*e[l]*Number(l===j)))).concat(-4/C*(-c*t[l]*t[j]/rt+rt*e[l]*Number(j===l))));}
 const g=4*k*k/K0,S=X.map(v=>dN.map(w=>dot(v,w)/g)),H=(S[0][0]+S[1][1])/2,sp=Math.hypot((S[0][0]-S[1][1])/2,(S[0][1]+S[1][0])/2);
 const er=Math.max(Math.abs(dot(X[0],X[0])/g-1),Math.abs(dot(X[1],X[1])/g-1),Math.abs(dot(X[0],X[1])/g));
 const dg=Math.abs(S[0][0]*S[1][1]-S[0][1]*S[1][0]+K0/k**4),b=S.map((row,j)=>row.map((v,l)=>Math.abs(v+dot(F2[j][l],N)/g)));
 return {F,N,X,F2,dN,shape:S,principal:[H-sp,H+sp],W,K:-K0/k**4,gramError:er,gaussError:dg,secondError:Math.max(...b.flat())};}
function rim(a,y,Q=256,K0=1){const scale=Math.sqrt(K0),r=2*y*(1+y*y)/scale,p=(1+3*y*y)/(1+y*y),s=2*(y+y**3/3)/scale,rec=[];
 for(let j=0;j<Q;j++){const q=j*2*Math.PI/Q,co=Math.cos(q),sn=Math.sin(q),v=point(a,y*co,y*sn,K0),U=v.X[0].map((x,i)=>(co*x+sn*v.X[1][i])*scale/(2*(1+y*y))),T=v.X[0].map((x,i)=>(-sn*x+co*v.X[1][i])*scale/(2*(1+y*y))),b=v.shape,l=co*co*b[0][0]+2*co*sn*b[0][1]+sn*sn*b[1][1],n=sn*sn*b[0][0]-2*co*sn*b[0][1]+co*co*b[1][1],m=co*sn*(b[1][1]-b[0][0])+(co*co-sn*sn)*b[0][1];
 rec.push({q,X:v.F,U,T,N:v.N,l,m,n,jet:{ss:U.map((z,i)=>-l*v.N[i]),sq:T.map((z,i)=>p*z-r*m*v.N[i]),qq:U.map((z,i)=>-r*p*z-r*r*n*v.N[i])}});}
 return {s,r,p,K:-K0/(1+y*y)**4,records:rec};}
function scan(a=1.7,y=.4,nr=80,nq=128,K0=1){let C=0,G=0,Kg=0,E2=0,mon=Infinity,Nz=Infinity;for(let i=0;i<=nr;i++)for(let j=0;j<nq;j++){
 const q=j*2*Math.PI/nq,x=y*i/nr*Math.cos(q),z=y*i/nr*Math.sin(q),v=point(a,x,z,K0),w=point(1/a,x,z,K0);
 const b=v.shape.map((row,i)=>row.map((v,j)=>v-w.shape[i][j])),f=(b[0][0]+b[1][1])/2-Math.hypot((b[0][0]-b[1][1])/2,b[0][1]);mon=Math.min(mon,f);C=Math.max(C,...v.principal.map(Math.abs));G=Math.max(G,v.gramError);Kg=Math.max(Kg,v.gaussError);E2=Math.max(E2,v.secondError);Nz=Math.min(Nz,v.N[2]);}
 return {a,y,nr,nq,K0,C,G,Kg,E2,Nz,minPairGap:mon};}
module.exports={point,rim,scan};if(require.main===module){const [a=1.7,r=.4,nr=80,nq=128,K0=1]=process.argv.slice(2).map(Number);console.log(JSON.stringify(scan(a,r,nr,nq,K0)));}
