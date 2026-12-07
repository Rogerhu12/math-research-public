'use strict';
const F=require('./c3_reference_family');
const base=[-.83,2.15,.94,2.265,.59,1.08,-.248,-.17,.121,-.39];
const limits=[-.195,-.145], bracket=[2.34,2.5];
function fixMean(N,template=base,slot=7,bounds=limits){
 function price(x){const word=template.slice();word[slot]=x;
 const f=F.compiler(word),C=f.get('c3_cubic_return'),M=C.setup(N,{Cs:f.southC,shape:f.shape,bracket}),z=C.one(M,3,0);
 return {word,f,C,M,z,price:z.price,det:M.w.det};
 }
 let lo=price(bounds[0]),hi=price(bounds[1]);if(!(lo.price*hi.price<0&&lo.det*hi.det>0))throw Error('third-order off-resonance endpoints '+[lo.price,hi.price,lo.det,hi.det]);
 for(let i=0;i<34;i++){let x=(lo.word[slot]+hi.word[slot])/2,mid=price(x);if(mid.det*lo.det<=0)throw Error('lost regular second-order return');if(mid.price*lo.price<0)hi=mid;else lo=mid;}
 return Math.abs(hi.price)<Math.abs(lo.price)?hi:lo;
}
function rebuild(N,word,eValues=[.002,.01,.03,.07,.12,.18,.23],Q=64){const f=F.compiler(word),C=f.get('c3_cubic_return'),A=f.get('c3_cubic_audit'),D=f.get('c3_active_cold'),M=C.setup(N,{Cs:f.southC,shape:f.shape,bracket}),z=C.one(M,3,0),y=C.one(M,9,0);
 const coeff=(t,cN)=>{let {u,v,gap}=t;const cS=u.reduce((s,p,j)=>s+p*(gap[j]+cN*v[j]),0)/(u[0]**2+u[1]**2);return {cN,cS,post:gap.map((v0,i)=>cS*u[i]-cN*v[i]-v0)};};
 // Fix the free resonant amplitude by minimizing the squared third-mode displacement over all grid rays.
 const m0=coeff(z,0),m1=coeff(z,1);let linear=0,quad=0;
 for(let k=0;k<3;k++){const side=[z.n,z,z.s][k],v0=k?m0.cS:0,v1=k?m1.cS:1;for(let i=0;i<side.part.length;i++){const a=side.part[i],h=side.hom[i],r=M.w.ps[k][i],g=(side.F||side.f)[i],w0=h.map((t,j)=>a[j]+t*v0),dl=h.map(t=>t*(v1-v0));const p=[g.A-3*w0[0],...w0],d=[-3*dl[0],...dl];for(let j=0;j<3;j++){linear+=r.r*p[j]*d[j];quad+=r.r*d[j]*d[j];}}}
 const fit3=coeff(z,-linear/quad),fit9=coeff(y,-(y.u[0]*y.gap[1]-y.u[1]*y.gap[0])/y.det),one={M,x:z,y,fit3,fit9},rows=A.compile(one);
 let geom=[];for(let e of eValues){let a=A.audit(one,rows,e,Q),d=D.diameter(a.cloud.concat([[0,0,0],[0,0,M.w.H]]));delete a.cloud;geom.push({e,G:a.G,arc:a.Garc,C:a.C,D:d.D,CD:d.D*a.C,mark:a.mark,ratio:a.mark/d.D,hmin:a.hmin,seams:a.seams});}
 return {N,Q,word,theta:M.w.th,scale:M.w.lambda,mu:M.w.mu,price3:z.price,det3:z.det,etaN:M.w.etaN,etaS:M.w.etaS,det6:M.w.det,det9:y.det,fit3,fit9,geom};
}
module.exports={fixMean,rebuild,base,limits,bracket};
if(require.main===module){const N=Number(process.argv[2]||100),q=Number(process.argv[3]||64),w=fixMean(N).word;console.log(JSON.stringify(rebuild(N,w,undefined,q)));}
