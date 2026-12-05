/* Verification of the complete radial/angular Darboux residual and meridian barrier budget.
   Usage: node <this-file> [--layers] */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function readTrial(){
 const input=readFileSync(new URL("./2026-12-06-e68bc6c3-positive-dirichlet-rim-nodes.json",import.meta.url));
 if(createHash("sha256").update(input).digest("hex")!=="f3effff6bc25f6a57fab75b5f1ad35103c5a91e7835e4db720d18d9b733ec5ea")throw Error("dyadic trial digest");
 const {N,start,m:count,c0,data}=JSON.parse(input),buf=Buffer.from(data,"base64");
 if(buf.length!==97*16*3*8)throw Error("trial storage");
 let at=0;
 const vals=Array.from({length:97},()=>Array.from({length:count},()=>Array.from({length:3},()=>{
  const v=buf.readDoubleLE(at);at+=8;
  if(!Number.isFinite(v))throw Error("nonfinite trial");
  return v;
 })));
 for(let j=0;j<count;j++)if(vals[0][j][0]!== (j===0?c0:0)||vals[0][j][1]!==0||vals[0][j][2]!==0)throw Error("inner constant jet");
 return {N,start,m:count,c0,vals};
}

function readPinned(name,digest){
 const source=readFileSync(new URL(name,import.meta.url),"utf8");
 const hash=createHash("sha1").update("blob "+Buffer.byteLength(source)+"\0").update(source).digest("hex");
 if(hash!==digest) throw Error("source digest "+name);
 return source;
}
const base=readPinned("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs","632ac4030ed6600fdee62ded283645cfce44d82d");
const polar=readPinned("./2026-12-06-e68bc6c3-amplitude-fourmode-polar.mjs","c2aba72637e2c165b1cc67b115645439464cf628");
const arithmetic=base.slice(0,base.indexOf("function field("))+base.slice(base.indexOf("const decimalPi="),base.indexOf("function yaw("));
const cert=polar.split("const cert=String.raw`")[1].split("function geo(")[0];
const trajectory=String.raw`function models(){
 let y=[f0,sub(div(b0,f0),rat(4)),a0,e0],ms=[];
 function exportI(x){let a=show(x);return [a[0]-1e-14*(1+Math.abs(a[0])),a[1]+1e-14*(1+Math.abs(a[1]))]}
 for(let i=1024;i>256;i--){
  let t=rat(i,1024),step=rat(-1,1024),rt=hull(t,rat(i-1,1024)),start=y,box;
  [y,box]=advance(rt,t,step,y,15);
  const lo=series(t,start,2),hi=series(rt,box,3);
  ms.push(lo.map((row,j)=>[...row,hi[j][3]].map(exportI)));
 }return ms;
}`;
const polarModels=new Function(arithmetic.replace("(S>>154n)","(abs(mid)<S/100n?4n:(S>>154n))")+cert+trajectory+"return models;")();
const polarField=new Function(cert.slice(cert.indexOf("function field("),cert.indexOf("function series("))+"return field;")();

const eps=2**-49;
const down=x=>x-eps*(Math.abs(x)+1e-35), up=x=>x+eps*(Math.abs(x)+1e-35);
const pt=x=>[x,x], a=(x,y)=>[down(x[0]+y[0]),up(x[1]+y[1])], ng=x=>[-x[1],-x[0]],
 sub=(x,y)=>a(x,ng(y)), mag=x=>Math.max(-x[0],x[1]), widen=(x,r)=>[down(x[0]-r),up(x[1]+r)];
function m(x,y){const v=x[0]*y[0],w=x[0]*y[1],t=x[1]*y[0],s=x[1]*y[1];
 return [down(Math.min(v,w,t,s)),up(Math.max(v,w,t,s))]}
function d(x,y){if(y[0]*y[1]<=0)throw Error("zero denominator");return m(x,[down(1/y[1]),up(1/y[0])])}
function rt(x){if(x[0]<=0)throw Error("sqrt sign");const lo=down(Math.sqrt(x[0])),hi=up(Math.sqrt(x[1]));if(up(lo*lo)>x[0]||down(hi*hi)<x[1])throw Error("sqrt enclosure");return [lo,hi]}
const c=(x,k)=>m(x,pt(k)), hlf=x=>c(x,.5), zero=pt(0), one=pt(1);
function kern(r,y,field){
 const [p,v,H,E]=y,[Gamma,vx,L]=field(r,y,[a,sub,m,d,pt],true),g=rt(E),gam=m(r,Gamma),K=d(Gamma,E),
 r2=m(r,r),rp=m(r2,p),r3p=m(r,rp),zr=m(r,H),fr=m(r3p,a(pt(4),v));
 return {E,g,gam,K,l0:d(sub(m(H,a(one,L)),m(gam,zr)),E),
  l1:d(sub(m(rp,a(m(a(pt(3),v),a(pt(4),v)),vx)),m(gam,fr)),E),
  c0:d(H,E),c1:sub(d(fr,m(r,E)),c(rp,16)),m1:d(c(sub(fr,r3p),-4),m(r,g)),
  u0:d(zr,g),u1:d(fr,g),t1:c(r3p,-4)};
}
function bern(nodes){
 const {N,start,m:count,vals}=nodes,h=1/N,pol=[];
 for(let i=0;i<vals.length-1;i++){
  const row=[];
  for(let j=0;j<count;j++){
   let [u,du,d2]=vals[i][j].map(pt),[v,dv,v2]=vals[i+1][j].map(pt);
   if(i===vals.length-2&&j===5)v=d(pt(-1),pt(100000));
   const e1=d(c(du,h),pt(5)),e4=d(c(dv,h),pt(5));
   let b=[u,a(u,e1),a(a(u,c(e1,2)),d(c(d2,h*h),pt(20))),a(sub(v,c(e4,2)),d(c(v2,h*h),pt(20))),sub(v,e4),v];
   const parts=[b],bound=[];
   for(let k=5;k>0;k--){b=b.slice(1).map((z,l)=>c(sub(z,b[l]),k*N));parts.push(b)}
   for(const t of parts)bound.push(Math.max(...t.map(mag)));
   row.push([parts,bound]);
  }pol.push(row);
 }return pol;
}
function bernAt(coeff,t){
 const q=coeff.slice(),st=pt(t),ct=pt(1-t);
 for(let n=q.length-1;n>0;n--)for(let j=0;j<n;j++)q[j]=a(m(q[j],ct),m(q[j+1],st));
 return q[0];
}
function makeJetOps(){
 const jc=x=>[pt(x),zero,zero],ja=(x,y)=>x.map((a0,i)=>a(a0,y[i])),js=(x,y)=>x.map((a0,i)=>sub(a0,y[i]));
 const jm=(x,y)=>[m(x[0],y[0]),a(m(x[0],y[1]),m(x[1],y[0])),a(a(m(x[0],y[2]),m(x[1],y[1])),m(x[2],y[0]))];
 const jd=(x,y)=>{let q=d(x[0],y[0]),s=d(sub(x[1],m(y[1],q)),y[0]);return[q,s,d(sub(sub(x[2],m(y[2],q)),m(y[1],s)),y[0])]};
 const jr=x=>{let q=rt(x[0]),s=d(x[1],c(q,2));return[q,s,d(sub(x[2],m(s,s)),c(q,2))]};
 return [ja,js,jm,jd,jc,jr];
}
function kernelJ(rr,y,field){
 const [ja,js,jm,jd,jc,jr]=makeJetOps(),r=[rr,one,zero],y1=field(rr,y,[a,sub,m,d,pt]),Y=y.map((x,k)=>[x,y1[k],zero]),
 ops=[ja,js,jm,jd,jc],y2=field(r,Y,ops);for(let k=0;k<4;k++)Y[k][2]=hlf(y2[k][1]);
 const [p,v,H,E]=Y,[Gamma,vx,L]=field(r,Y,ops,true),g=jr(E),gam=jm(r,Gamma),K=jd(Gamma,E);
 const r2=jm(r,r),rp=jm(r2,p),r3p=jm(r,rp),zr=jm(r,H),fr=jm(r3p,ja(jc(4),v));
 return {E,g,gam,K,l0:jd(js(jm(H,ja(jc(1),L)),jm(gam,zr)),E),
  l1:jd(js(jm(rp,ja(jm(ja(jc(3),v),ja(jc(4),v)),vx)),jm(gam,fr)),E),
  c0:jd(H,E),c1:js(jd(fr,jm(r,E)),jm(rp,jc(16))),m1:jd(jm(js(fr,r3p),jc(-4)),jm(r,g)),
  u0:jd(zr,g),u1:jd(fr,g),t1:jm(r3p,jc(-4))};
}
function plusNorm(x,y){return x.map((v,i)=>up(v+y[i]))}
function timesNorm(x,y){return [up(x[0]*y[0]),up(up(x[0]*y[1])+up(x[1]*y[0])),up(up(up(x[0]*y[2])+up(x[1]*y[1]))+up(x[2]*y[0]))]}
function secondBudget(rr,ys,field,pol,t,width){
 const z=kernelJ(rr,ys,field),[ja,js,jm,jd,jc]=makeJetOps(),r=[rr,one,zero],r2=jm(r,r);
 let U=[0,0,0],V=[0,0,0],L=[0,0,0],C=[0,0,0],M=[0,0,0];
 for(let k=0;k<pol.length;k++){
  const [bs,bnd]=pol[k],p=Array.from({length:5},(_,l)=>widen(bernAt(bs[l],t),up(width*bnd[l+1]/2))),j=4*k;
  const w=[p[0],p[1],hlf(p[2])],v=[p[1],p[2],hlf(p[3])],e=[p[2],p[3],hlf(p[4])];
  for(const pair of [[U,jd(v,z.g)],[V,jd(jm(jc(-j),w),r)],[L,jd(js(e,jm(z.gam,v)),z.E)],
   [C,js(jd(v,jm(r,z.E)),jd(jm(jc(j*j),w),r2))],[M,jd(jm(js(v,jd(w,r)),jc(-j)),jm(r,z.g))]]){
   for(let h=0;h<3;h++)pair[0][h]=up(pair[0][h]+mag(pair[1][h]));
  }
 }
 const sn=(x,y)=>plusNorm(z[x].map(mag),z[y].map(mag)), K=z.K.map(mag),sum=x=>x.reduce(plusNorm,[0,0,0]),tm=timesNorm;
 const mix=sum([tm(sn("c0","c1"),L),tm(sn("l0","l1"),C),tm(z.m1.map(mag),M),tm(z.m1.map(mag),M)]),
 gd=tm(K,sum([tm(sn("u0","u1"),U),tm(z.t1.map(mag),V)])),
 quad=sum([tm(L,C),tm(M,M),tm(K,sum([tm(U,U),tm(V,V)]))]);
 return sum([mix,gd,gd,quad])[2];
}
function residualCell(rr,y,field,poly,t,width,count){
    const z=kern(rr,y,field),r2=m(rr,rr),u=[],v=[],ll=[],cc=[],mm=[];
    let dn=0,hess=0,grad=0;
    for(let k=0;k<count;k++){
     const [bs,bnd]=poly[k],kl=4*k;
     const [w,dr,drr]=[0,1,2].map(l=>widen(bernAt(bs[l],t),up(width*bnd[l+1]/2)));
     const uu=d(dr,z.g),vv=d(c(w,-kl),rr),L=d(sub(drr,m(z.gam,dr)),z.E),C=sub(d(dr,m(rr,z.E)),d(c(w,kl*kl),r2)),M=d(c(sub(dr,d(w,rr)),-kl),m(rr,z.g));
     u.push(uu);v.push(vv);ll.push(L);cc.push(C);mm.push(M);
     dn=up(dn+mag(C));hess=up(hess+Math.max(mag(L)+mag(M),mag(M)+mag(C)));grad=up(grad+mag(uu)+mag(vv));
    }
    const row=Array.from({length:2*count+1},()=>zero);
    const plus=(i,e)=>{row[i]=a(row[i],e)};
    for(let k=0;k<count;k++){
     plus(k,a(a(m(z.c0,ll[k]),m(z.l0,cc[k])),c(m(z.K,m(z.u0,u[k])),2)));
     let co=hlf(a(a(m(z.c1,ll[k]),m(z.l1,cc[k])),c(m(z.K,m(z.u1,u[k])),2)));
     let si=a(ng(m(z.m1,mm[k])),m(z.K,m(z.t1,v[k])));
     plus(Math.abs(k-1),a(co,si));plus(k+1,sub(co,si));
     for(let l=0;l<count;l++){
      co=hlf(a(m(ll[k],cc[l]),m(z.K,m(u[k],u[l]))));
      si=hlf(a(ng(m(mm[k],mm[l])),m(z.K,m(v[k],v[l]))));
      plus(Math.abs(k-l),a(co,si));plus(k+l,sub(co,si));
     }
    }
    let res=0;for(const e of row)res=up(res+mag(e));
    const cmin=down(down(z.c0[0]-mag(z.c1))-dn);
    if(cmin<=0)throw Error("angular Hessian "+cmin);

return {res,cmin,hess,grad,z};
}
function rowsOn(models,nodes,field,subdiv){
 const pol=bern(nodes),N=nodes.N,count=nodes.m,per=1024/N;
 const groups=Array.from({length:pol.length},()=>({max:0,dn:0,minc:20,amount:0}));
 let furthest=0,worst=0,cost=0,corePert=0,gradPert=0,smallest=2,radH=0;
 for(let j=0;j<models.length;j++){
  const top=1-j/1024,idx=Math.floor((1023-j)/per)-nodes.start,group=groups[idx],poly=pol[idx],r0=(idx+nodes.start)/N;
  for(let f=0;f<subdiv;f++){
    const hi=top-f/(1024*subdiv),lo=top-(f+1)/(1024*subdiv),rr=[lo,hi],width=hi-lo,cr=(lo+hi)/2,delta=[lo-top,hi-top];
    const y=models[j].map(u=>a(u[0],m(delta,a(u[1],m(delta,a(u[2],m(delta,u[3])))))));
    const z=kern(rr,y,field),t=(cr-r0)*N;
    const stateAt=(p0)=>models[j].map(u=>{let dx=pt(p0-top);return a(u[0],m(dx,a(u[1],m(dx,a(u[2],m(dx,u[3]))))))});
    const xlo=residualCell(pt(lo),stateAt(lo),field,poly,(lo-r0)*N,0,count);
    const xhi=residualCell(pt(hi),stateAt(hi),field,poly,(hi-r0)*N,0,count);
    const cap=secondBudget(rr,y,field,poly,t,width);
    const env=residualCell(rr,y,field,poly,t,width,count);
    const res=up(Math.max(xlo.res,xhi.res)+up(cap*width*width/4)),cmin=env.cmin,hess=env.hess,grad=env.grad;
    if(res>furthest){furthest=res;worst=hi}
    // Supremum on each fixed smooth-barrier layer; accumulate meridian lengths independently.
    group.max=Math.max(group.max,res);group.minc=Math.min(group.minc,cmin);group.amount=up(group.amount+up(z.g[1]*width));
    corePert=Math.max(corePert,hess);gradPert=Math.max(gradPert,grad);
    smallest=Math.min(smallest,cmin);radH=Math.max(radH,z.K[1]);
  }
 }
 for(const gr of groups){gr.dn=up(gr.max/gr.minc);cost=up(cost+up(gr.dn*gr.amount))}
 return {mesh:[models.length,subdiv],maxResidual:furthest,worstRadius:worst,integratedResidualOverC:cost,minAngularHessian:smallest,
  maxHessianPerturbation:corePert,maxGradientPerturbation:gradPert,maxK:radH,groups};
}
const nodes=readTrial();
if(nodes.N!==128||nodes.start!==32||nodes.m!==16||nodes.vals.length!==97) throw Error("trial mesh");
const rim=nodes.vals.at(-1).map((q,j)=>{
 if(q[0]!== (j===5?-1e-5:0))throw Error("rim data");
 return q[1];
});
const report=rowsOn(polarModels(),nodes,polarField,8);
const {groups,...overview}=report;
const betaMax=Math.max(...groups.map(x=>x.dn));
if(!(groups.length===96&&report.maxResidual<1.205e-6&&report.integratedResidualOverC<2.49e-7&&
 report.minAngularHessian>.1422&&report.maxHessianPerturbation<.0175&&report.maxGradientPerturbation<.00055&&
 report.maxK<.927&&betaMax<8.47e-6))throw Error("geometric or residual enclosure failed");
for(const q of groups)if(!(q.amount>0&&q.dn>0&&q.minc>.1422))throw Error("barrier layer");
console.log(JSON.stringify({verified:true,...overview,betaMax,rimRadialDerivatives:rim,
 ...(process.argv.includes("--layers")?{groups}: {})}));
