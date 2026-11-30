"use strict";
// Uniform fourth-order removal in the six-jet Gram proof for the shaped eight-packet field.
function fourth(source,show=false){
 const P=Function('module','require',source+'\nreturn {q,z,one,add,ng,sub,mul,div,sc,sum,sq,pow,rt,D,bigN,conv,integ,evalP,ajet,phasebasis,moments};')({},undefined);
 const {q,z,one,add,ng,sub,mul,div,sc,sum,sq,pow,rt,D,bigN,conv,integ,evalP,ajet,phasebasis,moments}=P;
 const [m,Q]=moments(),ph=phasebasis(),T=q(83,2000),w=q(1,100),abs=a=>[0n,-a[0]>a[1]?-a[0]:a[1]],hull=a=>[a.reduce((u,v)=>u<v[0]?u:v[0],a[0][0]),a.reduce((u,v)=>u>v[1]?u:v[1],a[0][1])],upper=a=>[a[1],a[1]];
 const pp=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||z,b[i]||z));
 const ps=(a,c)=>a.map(x=>mul(c,x)),plus=(...a)=>a.reduce(pp,[]),pw=(a,k)=>{let p=[one];while(k-->0)p=conv(p,a);return p};
 const rev=p=>{let a=[z];for(let j=p.length-1;j>=0;j--){a=conv(a,[one,q(-1)]);a[0]=add(a[0],p[j])}return a};
 const p0=[z,z,z,q(1,24),q(-1,48)],p1=[q(1,48),q(23,24)],p2=p0.map(ng);p2[0]=one;
 const shape=[p0,p1,rev(p2),[one],p2,rev(p1),rev(p0)],kn=[0,188,4512,4700,5300,5488,9812,10000].map(n=>q(n,10000));
 function bin(n,k){let p=1n;for(let i=1;i<=k;i++)p=p*BigInt(n-i+1)/BigInt(i);return p}
 const deg=20,weight=Array.from({length:deg+1},(_,i)=>Array.from({length:i+1},(_,j)=>q(bin(i,j),bin(deg,j))));
 const ber=p=>{if(p.length>deg+1&&p.slice(deg+1).some(a=>a[0]!==0n||a[1]!==0n))throw Error('polynomial degree '+p.length);return weight.map(row=>sum(row.map((a,j)=>mul(a,p[j]||z))))};
 let u=rt(sc(add(one,rt(sc(add(one,rt(sc(add(one,z),1,2))),1,2))),1,2)),v=rt(sub(one,sq(u)));
 // u=cos(pi/16). Its 16 equally spaced samples of pi-periodic fourth-order terms give the exact mean.
 let co=one,si=z,rows=[];
 for(let t=0;t<16;t++){
   let c=ph.map(([a,b])=>mul(T,sub(mul(co,a),mul(si,b)))),c2=sc(sum(c.map(sq)),1,4),c4=sc(sum(c.map(a=>pow(a,4))),1,4);
   const b2=div(sc(mul(m[2],c2),1,2),Q[0]),b4=div(sub(sc(mul(mul(b2,Q[2]),c2),1,2),sc(mul(m[4],c4),1,24)),Q[0]);
   let first=[z,z,z,z,z,z],out=[];
   for(let jj=3;jj>=0;jj--)for(let s=0;s<7;s++){
     const f=shape[s],L=mul(w,sub(kn[s],kn[s+1])),qq=ps(conv(f,pp([one],ps(f,q(-1)))),q(4)),z1=ps(f,c[jj]),z1sq=pw(z1,2);
     let l2=pp(ps(qq,b2),ps(z1sq,q(-1,2))),l4=plus(ps(qq,b4),ps(conv(qq,z1sq),sc(b2,-1,2)),ps(pw(z1,4),q(1,24))),z3=pp(ps(conv(qq,z1),b2),ps(pw(z1,3),q(-1,6)));
     let primitive=(p,k)=>pp([first[k]],ps(integ(p),L));
     let Y=primitive(l2,0),YY=primitive(l4,1),Z=primitive(z1,2),ZZ=primitive(z3,3);
     let Uy=pp(ps(Y,q(2)),conv(Z,z1)),U3y=plus(ps(YY,q(4)),ps(conv(Y,l2),q(2)),conv(Z,z3),ps(conv(ZZ,z1),q(3)));
     let U=primitive(Uy,4),U3=primitive(U3y,5);
     let coef=[U3,conv(U,U),conv(Y,Y),conv(Z,ZZ),conv(U,Uy),ps(qq,sc(b4,2)),conv(Uy,Uy)].map(ber);
     out.push(coef);first=[Y,YY,Z,ZZ,U,U3].map(sum)
   }
   rows.push(out);[co,si]=[sub(mul(co,u),mul(si,v)),add(mul(si,u),mul(co,v))];
 }
 let peak=[0n,0n,0n],at=[],Dmean=Array.from({length:28},(_,j)=>Array.from({length:7},(_,k)=>Array.from({length:21},(_,l)=>sc(sum(rows.map(g=>g[j][k][l])),1,16))));
 const endpoints=[0,8,25,50,75,92,100,108,125,150,175,192,200];
 let ranges=[];
 function inv(n){let a=[];for(let i=0;i<=n;i++){let s=q(2*i+1,2*(n+1));a.push([...Array.from({length:n+1},(_,j)=>mul(q(bin(n,j)),mul(pow(s,j),pow(sub(one,s),n-j)))),...Array.from({length:n+1},(_,j)=>q(Number(i===j)))])}
 for(let i=0;i<=n;i++){const p=a[i][i];a[i]=a[i].map(v=>div(v,p));for(let j=0;j<=n;j++)if(i!==j){let h=a[j][i];a[j]=a[j].map((v,k)=>sub(v,mul(h,a[i][k])))}}return a.map(r=>r.slice(n+1))}
 let invs=[7,6,5].map(inv);
 for(let j=0;j<12;j++)for(let k=0;k<3;k++){
 let a0=q(endpoints[j],200),dz=q(endpoints[j+1]-endpoints[j],600),lo=add(a0,sc(dz,k));
 let [a,ap,app]=[0,1,2].map(d=>{let N=7-d;let v=Array.from({length:N+1},(_,i)=>ajet(add(q(27,250),mul(q(133,500),add(lo,mul(dz,q(2*i+1,2*N+2))))))[d]);return hull(invs[d].map(row=>sum(row.map((k,i)=>mul(k,v[i])))))});
 ranges.push([a,ap,app])
 }
 ranges.push([one,z,z]);
 for (let t=0;t<16;t++)for(let j=0;j<28;j++)for(let l=0;l<=deg;l++){
  let X=rows[t][j].map((a,k)=>sub(a[l],Dmean[j][k][l]));
  for(let ix=0;ix<ranges.length;ix++){
   let [a,p,b]=ranges[ix],A=add(mul(a,b),sq(p)),aa=sq(a),ppp=sq(p),B=mul(aa,add(A,sc(ppp,2)));
   const e=sum([sc(mul(B,X[0]),-2),mul(sq(A),X[1]),mul(mul(aa,ppp),add(sc(X[2],4),sc(X[3],6)))]),f=mul(mul(mul(a,p),A),X[4]),g=mul(aa,add(mul(aa,X[5]),mul(ppp,X[6])));
   for(let i=0;i<3;i++){let a=abs([e,f,g][i])[1];if(a>peak[i]){peak[i]=a;at[i]=[ix,j,l,t]}}
  }
 }
 // Each control is a trigonometric polynomial of degree at most four. The composed spatial approximation can be bounded at fixed x,y using its sampled maximum and Bernstein's second derivative bound.
 const normFactor=sub(one,q(16*355*355,2*32*32*113*113));
 const fourth=peak.map(n=>upper(div([n,n],normFactor)));
 // All terms of orders six and higher at theta: independently via a complex-size R=24 contour.
 const R=24n,theta=sc(T,R),coMax=q(154,100),siMax=q(118,100); // cosh(.996)<1.54, sinh(.996)<1.18; checked by positive Taylor.
 let cosh=one,sinh=z,term=one;
 for(let n=1;n<=30;n++){term=sc(mul(term,theta),1,n);if(n%2)sinh=add(sinh,term);else cosh=add(cosh,term)}
 if(cosh[1]+sc(term,2).at(1)>coMax[0]||sinh[1]+sc(term,2).at(1)>siMax[0])throw Error('complex cosine bound');
 const d=sub(Q[0],sc(mul(sub(coMax,one),Q[2]),1,2)),b0=div(sc(mul(sub(coMax,one),m[2]),1,2),d);
 const mm=add(m[2],mul(b0,Q[2])),ba=div(sc(mul(mul(theta,siMax),mm),1,2),d),baa=div(add(sc(mul(mul(sq(theta),coMax),mm),1,2),mul(mul(mul(ba,theta),siMax),Q[2])),d);
 const ww=q(4,100),avg=q(71,100);
 const y1=mul(ww,add(mul(mul(ba,Q[0]),coMax),sc(mul(mul(mm,theta),siMax),1,2)));
 const z1=mul(mul(ww,avg),add(mul(mul(ba,Q[1]),siMax),mul(mul(theta,add(m[1],mul(b0,Q[1]))),coMax)));
 const y2=mul(ww,sum([mul(mul(baa,Q[0]),coMax),mul(mul(mul(ba,Q[2]),theta),siMax),sc(mul(mul(mm,sq(theta)),coMax),1,2)]));
 const z2=mul(ww,sum([mul(mul(mul(baa,Q[1]),siMax),avg),sc(mul(mul(mul(mul(ba,Q[1]),theta),coMax),avg),2),sc(mul(mul(mm,sq(theta)),siMax),1,2)]));
 const h=add(one,b0),U=mul(mul(ww,h),add(mul(coMax,y1),mul(siMax,z1)));
 const Ua=add(mul(mul(ww,h),add(mul(coMax,y2),mul(siMax,z2))),add(sq(y1),sq(z1)));
 const dx=add(sc(U,242),mul(sq(q(612,100)),Ua)),dy=mul(mul(q(612,100),h),add(mul(coMax,y1),mul(siMax,z1)));
 const M=[sum([sc(dx,2),sq(dx),mul(sq(q(612,100)),add(sq(y1),sq(z1)))]),mul(dx,dy),sum([sc(b0,2),sq(b0),sq(dy)])];
 const tail=M.map(v=>sc(v,2n,R**6n-R**4n));
 return {quartic:fourth.map(v=>String(v[1])),tail:tail.map(v=>String(v[1])),total:fourth.map((v,i)=>bigN(v[1]+tail[i][1])),scale:String(D),worst:at}
}
if(typeof require==="function"&&require.main===module)console.log(JSON.stringify(fourth(require('fs').readFileSync(require('path').join(__dirname,'3f95_strong_eight_packet_boundary_point.cjs'),'utf8'))));
if(typeof module!=="undefined")module.exports={fourth};
