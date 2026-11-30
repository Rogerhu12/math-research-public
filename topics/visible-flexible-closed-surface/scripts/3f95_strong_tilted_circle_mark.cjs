'use strict';
const B=typeof process==='undefined' ? .36 : Number(process.env.TILTED_DISK_AMPLITUDE || .36);
if(![.36,.45,.5,.52].includes(B))throw Error('unregistered amplitude');
const TARGET=typeof process==='undefined' ? B : Number(process.env.TILTED_TARGET_AMPLITUDE || B);
if(![.36,.45,.5,.52].includes(TARGET))throw Error('unregistered target amplitude');
function basis(x,n,order=1) {
 let p=[1],d=[0];for(let k=0;k<n;k++){let v=Array(k+2).fill(0),w=v.slice();for(let j=0;j<=k;j++){v[j]+=(1-x)*p[j];v[j+1]+=x*p[j];w[j]+=(1-x)*d[j]-p[j];w[j+1]+=x*d[j]+p[j];}p=v;d=w;}
 let b=x*(1-x)**3,db=(1-x)**2*(1-4*x);
 return [p.map(v=>v*b),p.map((v,i)=>v*db+b*d[i])];
}
function build(n,nr,nu,shift=0) {
 let sites=[];for(let i=0;i<nr;i++){let r=(i+shift)/(nr-1+2*shift),x=r*r,[P,D]=basis(x,n),w=-6*TARGET*x*(1-x)**2,e=1+w*w/2;
 for(let j=0;j<nu;j++){let u=(j+shift)*Math.PI/(2*(nu-1+2*shift));sites.push({x,u,P,D,e,c:Math.cos(2*u),s:Math.sin(2*u)});}}return sites;
}
function site(z,c,jac=false) {
 let {x,u,P,D,e,c:C,s:S}=z,n=P.length,d=1,A=0,H=0,D0=0,D1=0;
 for(let j=0;j<n;j++){A+=P[j]*c[j]; D0+=D[j]*c[j];H+=P[j]*c[j+n];D1+=D[j]*c[j+n];}
 d=1+A*C;let y=x*d*d,U=u+H*S,p=1+(A+2*x*D0)*C,q=2*x*D1*S,k=-2*A*S,l=1+2*H*C;
 let w=-6*B*y*(1-y)**2,M=1+w*w*Math.sin(U)**2;
 let R=[(M*p*p+d*d*q*q)/e-1,(M*p*k+d*d*q*l)/Math.sqrt(e),M*k*k+d*d*l*l-1];
 let peak=(Math.abs(R[0]+R[2])+Math.hypot(R[0]-R[2],2*R[1]))/2;
 if(!jac)return peak;
 let J=[[],[],[]],dw=-6*B*(1-y)*(1-3*y);
 for(let h=0;h<2*n;h++){let j=h%n,isA=h<n,dd=isA?P[j]*C:0,du=isA?0:P[j]*S,dp=isA?(P[j]+2*x*D[j])*C:0,dq=isA?0:2*x*D[j]*S,dk=isA?-2*P[j]*S:0,dl=isA?0:2*P[j]*C;
 let dM=2*w*dw*(2*x*d*dd)*Math.sin(U)**2+w*w*Math.sin(2*U)*du;
 J[0].push((dM*p*p+2*M*p*dp+2*d*dd*q*q+2*d*d*q*dq)/e);
 J[1].push((dM*p*k+M*(dp*k+p*dk)+2*d*dd*q*l+d*d*(dq*l+q*dl))/Math.sqrt(e));
 J[2].push(dM*k*k+2*M*k*dk+2*d*dd*l*l+2*d*d*l*dl);}
 return {R,J,peak};
}
function solve(A,b) {
 let n=b.length,T=A.map((r,j)=>[...r,b[j]]);
 for(let j=0;j<n;j++){let h=j;for(let i=j+1;i<n;i++)if(Math.abs(T[i][j])>Math.abs(T[h][j]))h=i;[T[j],T[h]]=[T[h],T[j]];let a=T[j][j];for(let k=j;k<=n;k++)T[j][k]/=a;for(let i=0;i<n;i++)if(i!=j){a=T[i][j];for(let k=j;k<=n;k++)T[i][k]-=a*T[j][k];}}return T.map(a=>a[n]);
}
function prolong(c,n) {if(!c)return Array(2*(n+1)).fill(0);let k=c.length/2-1,p=[c.slice(0,k+1),c.slice(k+1)];while(k<n){p=p.map(v=>[v[0],...Array.from({length:k},(_,j)=>((j+1)*v[j]+(k-j)*v[j+1])/(k+1)),v[k]]);k++;}return p.flat();}
function fit(n,last,iterations=10) {
 let Tr=build(n,61,23,.13),Gu=build(n,173,47,.29),c=prolong(last,n),D=c.length;
 const xmax=(g,h)=>g.reduce((a,z)=>Math.max(a,site(z,h)),0);
 let hist=[];
 for(let it=0;it<iterations;it++){let peaks=[xmax(Tr,c),xmax(Gu,c)],best=Math.max(...peaks),next=null;
 for(let power of [2,8,20]){let H=Array.from({length:D},()=>Array(D).fill(0)),b=Array(D).fill(0);
 for(let z of Tr){let {R,J,peak}=site(z,c,true),w=.00001+(peak/best)**power;
 for(let j=0;j<3;j++){let v=J[j],t=w*(j==1?2:1);for(let a=0;a<D;a++){b[a]-=t*R[j]*v[a];for(let k=0;k<=a;k++)H[a][k]+=t*v[a]*v[k];}}}
 for(let a=0;a<D;a++){for(let k=0;k<a;k++)H[k][a]=H[a][k];H[a][a]+=1e-7;}
 let dx=solve(H,b);for(let h of [1,.75,.5,.3,.15,.075,.025,.008]){let trial=c.map((v,j)=>v+h*dx[j]);let key=Math.max(xmax(Tr,trial),xmax(Gu,trial));if(key<best-1e-11){next=trial;best=key;}}}
 if(!next)break;c=next;hist.push(best);}
 return {n,c,hist,actual:[xmax(Tr,c),xmax(Gu,c)]};
}

if(typeof module!=='undefined')module.exports={fit,site,build};
if(typeof require!=='undefined' && require.main===module) {
 const fs=require('fs'),path=require('path'),hash=require('crypto').createHash;
 const out=process.argv[2];if(!out)throw Error('temporary output directory required');
 fs.mkdirSync(out,{recursive:true});let coefficients=null;
 for(let n of [1,3,5]){let r=fit(n,coefficients,7);coefficients=r.c;
 let file=path.join(out,'tilted-mark-'+n+'.json'),bytes=Buffer.from(JSON.stringify(B!==TARGET?{degree:n,amplitude:B,targetAmplitude:TARGET,coefficients:r.c}:B===.36?{degree:n,coefficients:r.c}:{degree:n,amplitude:B,coefficients:r.c})+'\n');
 fs.writeFileSync(file,bytes);console.log(JSON.stringify({degree:n,steps:r.hist.length,observed:r.actual,sha256:hash('sha256').update(bytes).digest('hex'),file}));}
}

