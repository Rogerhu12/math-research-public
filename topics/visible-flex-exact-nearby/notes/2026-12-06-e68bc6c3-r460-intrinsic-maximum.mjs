/* New observation on the exact R460 metric. No prior geometric certificate is rerun.
   Scientific arithmetic uses outward 224-bit dyadic intervals; displayed numbers are diagnostics. */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function pinned(name,expected){
 const b=readFileSync(new URL(name,import.meta.url));
 if(createHash("sha256").update(b).digest("hex")!==expected)throw Error("source digest "+name);
 return b.toString("utf8");
}
const base=pinned("./2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs","6f579cca5e2827d5b7331e1827ea3c7e62d120178d59ff07332cd498cfeeeaac");
const source=pinned("./2026-12-06-e68bc6c3-scale86-polar-core.mjs","fbe93b362a47af9f9c08b4d8fd46fbe889cdc384ddca1b482b8cb551d8f372a9");

function advanceObservation(base,source,saved,limit){

const arithmetic=base.slice(0,base.indexOf("function field("))+base.slice(base.indexOf("const decimalPi="),base.indexOf("function yaw("));
const sharp=arithmetic.replace("(S>>154n)","(abs(mid)<S/100n?4n:(S>>154n))");
const cert=source.slice(source.indexOf("\nconst sq="),source.lastIndexOf(String.fromCharCode(96)+";\nnew Function"));
let definitions=cert.slice(0,cert.indexOf("const signs="));
const needle="return [lo.map((v,i)=>{let z=hi[i][n];for(let j=n-1;j>=0;j--)z=add(v[j],mul(step,z));return z;}),box];";
if(definitions.split(needle).length!==2)throw Error("model anchor");
definitions=definitions.replace(needle,"return [lo.map((v,i)=>{let z=hi[i][n];for(let j=n-1;j>=0;j--)z=add(v[j],mul(step,z));return z;}),box,lo.map((v,i)=>v.concat([hi[i][n]]))];");
const e=new Function(sharp+definitions+"return {S,one,zero,f0,b0,e0,a0,r0,rat,I,add,sub,neg,mul,div,sq,sqrt,hull,abs,mn,mx,advance,show,need,field,series,jets,op};")();
function intrinsic(rt,box){
 const Y=e.series(rt,box,2),ops=e.jets(3),rj=[rt,e.one,e.zero];
 const G=e.field(rj,Y,ops,true)[0],K=ops[3](G,Y[3]);
 const gam=e.mul(rt,G[0]);
 const lap=e.div(e.add(e.mul(e.rat(2),K[2]),e.mul(e.sub(e.div(e.one,rt),gam),K[1])),Y[3][0]);
 const B=e.sub(e.mul(e.rat(4),K[0]),e.div(lap,K[0]));
 return {B,K:K[0],lap};
}
const specs=[[100,85,180,15],[85,70,160,15],[70,55,180,15],[55,35,230,15],[35,20,180,15],[20,10,160,15],[10,5,120,15],[5,2,170,15],[2,1,120,15]];
const asBig=a=>a.map(BigInt),asText=a=>a.map(String);
let y,peak,where,kmin,kmax,si,j,steps,samples;
if(saved){ y=saved.y.map(asBig);peak=BigInt(saved.peak);where=saved.where;kmin=BigInt(saved.kmin);kmax=BigInt(saved.kmax);si=saved.si;j=saved.j;steps=saved.steps;samples=saved.samples;}
else{y=[e.div(e.f0,e.sq(e.sq(e.r0))),e.sub(e.div(e.mul(e.r0,e.b0),e.f0),e.rat(4)),e.div(e.a0,e.r0),e.e0];peak=-1000000n*e.S;where=null;kmin=1000000n*e.S;kmax=0n;si=0;j=0;steps=0;samples=[];}
let used=0;
while(si<specs.length&&used<limit){
 const [start,end,count,ord]=specs[si];
 const time=i=>e.rat(count*start+i*(end-start),100*count),step=e.rat(end-start,100*count);
 
 const rt=e.hull(time(j),time(j+1));let box,models;
 [y,box,models]=e.advance(rt,time(j),step,y,ord);
 const subdivisions=si===0?256:si<3?64:si<6?32:16;
 let val={B:[1000000n*e.S,-1000000n*e.S],K:[1000000n*e.S,0n],lap:[1000000n*e.S,-1000000n*e.S]};
 for(let sub=0;sub<subdivisions;sub++){
  const h=e.hull(e.mul(step,e.rat(sub,subdivisions)),e.mul(step,e.rat(sub+1,subdivisions)));
  const rr=e.add(time(j),h);
  const yy=models.map(a=>{let z=a[a.length-1];for(let t=a.length-2;t>=0;t--)z=e.add(a[t],e.mul(h,z));return z;});
  const v=intrinsic(rr,yy);
  for(const name of ["B","K","lap"]){val[name][0]=e.mn(val[name][0],v[name][0]);val[name][1]=e.mx(val[name][1],v[name][1]);}
 }
 e.need(val.K[0]>0n,"positive intrinsic K");
 if(val.B[1]>peak){peak=val.B[1];where={si,j,r:e.show(rt),B:e.show(val.B),K:e.show(val.K),lap:e.show(val.lap)};}
 kmin=e.mn(kmin,val.K[0]);kmax=e.mx(kmax,val.K[1]);
 if(j===0)samples.push({si,r:e.show(rt),B:e.show(val.B),K:e.show(val.K),lap:e.show(val.lap)});
 j++;steps++;used++;
 if(j===count){si++;j=0;}
}
const state={y:y.map(asText),peak:String(peak),where,kmin:String(kmin),kmax:String(kmax),si,j,steps,samples};
return {state,progress:{steps,si,j,peak:e.show(e.I(peak))[0],where,kmin:e.show(e.I(kmin))[0],kmax:e.show(e.I(kmax))[0],finished:si===specs.length}};

}
function poleObservation(base,source){

const arithmetic=base.slice(0,base.indexOf("function field("))+base.slice(base.indexOf("const decimalPi="),base.indexOf("function yaw("));
const sharp=arithmetic.replace("(S>>154n)","(abs(mid)<S/100n?4n:(S>>154n))");
const cert=source.slice(source.indexOf("\nconst sq="),source.lastIndexOf(String.fromCharCode(96)+";\nnew Function"));
let definitions=cert.slice(0,cert.indexOf("const signs="));
const needle="return [lo.map((v,i)=>{let z=hi[i][n];for(let j=n-1;j>=0;j--)z=add(v[j],mul(step,z));return z;}),box];";
if(definitions.split(needle).length!==2)throw Error("model anchor");
definitions=definitions.replace(needle,"return [lo.map((v,i)=>{let z=hi[i][n];for(let j=n-1;j>=0;j--)z=add(v[j],mul(step,z));return z;}),box,lo.map((v,i)=>v.concat([hi[i][n]]))];");
const e=new Function(sharp+definitions+"return {S,one,zero,f0,b0,e0,a0,r0,rat,I,add,sub,neg,mul,div,sq,sqrt,hull,abs,mn,mx,advance,show,need,field,series,jets,op};")();

const a=e.add,sub=e.sub,m=e.mul,d=e.div,pt=x=>e.rat(x),c=(x,n)=>e.mul(x,e.rat(n)),one=e.one,zero=e.zero,hlf=x=>e.div(x,e.rat(2)),makeJetOps=()=>e.jets(3);
function decimal(s){let neg=false;if(s[0]==="-"){neg=true;s=s.slice(1);}const z=s.split("."),digits=z.join("")||"0",den=10n**BigInt(z[1]?.length||0);const v=e.rat(BigInt(digits),den);return neg?e.neg(v):v;}
const iv=(lo,hi)=>[decimal(lo)[0],decimal(hi)[1]];
function par(t,y,ops){
 const [A,B,M,D,C]=ops,[p,v,H,E]=y,o=C(1),t2=M(t,t),q=M(M(t2,t),M(p,p)),d=A(C(3),v),inv=D(o,E),w=B(M(A(C(4),v),inv),C(16)),w2=M(w,w),d2=M(d,d);
 const G=B(M(w2,B(o,M(C(16),q))),M(C(16),M(t,M(M(H,H),M(inv,B(C(16),inv))))));
 const factor=D(M(C(16),d2),G),g=M(factor,B(M(M(H,inv),M(H,inv)),M(t2,M(M(p,p),w2))));
 const L=B(M(factor,B(inv,M(C(256),q))),o);
 const vx=D(M(d,A(M(inv,B(M(v,A(C(8),v)),M(C(16),B(E,o)))),M(C(16),M(t,g)))),B(C(0),w));
 return {g,L,vx,K:D(g,E),w,G,d,inv,q,d2,w2};
}
function near(){
 const [ja,js,jm,jd,jc]=makeJetOps(),jsop=[ja,js,jm,jd,jc],op=[a,sub,m,d,pt];
 const t=iv("0",".000100000000000001"),p=iv(".0118",".0121"),H=iv(".985",".987"),V=iv(".5",".8"),J=iv("-.611",".611"),v=m(t,V),W=a(m(H,H),m(t,J)),E=a(one,m(t,W)),y=[p,v,H,E],tv=[t,one,zero];
 const X=u=>[u,zero,zero],tj=tv,Pj=X(p),Hj=X(H),Vj=X(V),Jj=X(J),Wj=ja(jm(Hj,Hj),jm(tj,Jj)),Ej=ja(jc(1),jm(tj,Wj)),vj=jm(tj,Vj);
 const st=par(tj,[Pj,vj,Hj,Ej],jsop),du=jd(st.d,jm(jc(-1),st.w)),alpha=js(jm(jm(du,st.inv),ja(jc(8),vj)),jc(2)),chi=js(st.g,jm(st.inv,Wj)),Vt=hlf(a(m(alpha[1],V),c(m(du[0],chi[1]),16)));
 const st0=par(t,y,op),{d2,w,w2,inv,G,g}=st0;
 const ss=m(sub(V,c(W,4)),inv),lovert=d(a(a(a(c(m(inv,sub(a(c(V,6),m(t,m(V,V))),c(W,9))),16),sub(c(ss,24),m(t,m(ss,ss)))),c(m(m(m(t,t),m(p,p)),sub(w2,c(d2,256))),16)),c(m(m(H,H),m(inv,sub(pt(16),inv))),16)),G);
 const yt=[hlf(m(p,V)),a(V,m(t,Vt)),hlf(m(H,lovert)),m(E,g)];
 const yj=y.map((v,i)=>[v,yt[i],zero]),z=par(tj,yj,jsop),Bt=[jm(yj[0],yj[1]),z.vx,jm(yj[2],z.L),jm(jm(jc(2),tj),jm(yj[3],z.g))].map(k=>hlf(k[1]));
 const ty2=Bt.map((v,i)=>sub(v,yt[i]));
 const r=iv("0",".01000000000000001"),k2=par([t,r,zero],y.map((v,i)=>[v,m(r,yt[i]),hlf(ty2[i])]),jsop).K,kt=z.K[1];
 const lap=d(c(a(m(sub(one,hlf(m(t,g))),kt),c(k2[2],2)),4),E),B=sub(c(z.K[0],4),d(lap,z.K[0]));
 return {Vt,lovert,yt,ty2,K:z.K[0],Kt:kt,tKtt:c(k2[2],2),lap,B};
}
const r=near();const shown={};const exact={};for(const [k,v]of Object.entries(r)){if(Array.isArray(v[0])){shown[k]=v.map(e.show);exact[k]=v.map(a=>a.map(String));}else{shown[k]=e.show(v);exact[k]=v.map(String);}}return {shown,exact};
}

let state=null;
for(const n of [2,100,160,300,400,538]){
 const r=advanceObservation(base,source,state,n);state=r.state;
 console.error(JSON.stringify(r.progress));
}
const tail=poleObservation(base,source),S=1n<<224n;
const gates={
 complete:state.steps===1500&&state.si===9&&state.j===0,
 compact_k:BigInt(state.kmin)*10000n>5446n*S&&BigInt(state.kmax)*100000n<97175n*S,
 tail_k:BigInt(tail.exact.K[1])*10000n<9744n*S,
 compact:BigInt(state.peak)*1000n<11666n*S,
 tail:BigInt(tail.exact.B[1])*1000n<10651n*S,
 continuation:BigInt(tail.exact.Vt[0])*1000n> -1276n*S&&BigInt(tail.exact.Vt[1])*1000n<2131n*S,
 positive:BigInt(state.kmin)>0n&&BigInt(tail.exact.K[0])>0n
};
console.log(JSON.stringify({runtime:process.version,dyadic_bits:224,subcells:92640,state,tail,gates}));
if(!Object.values(gates).every(Boolean))throw Error("intrinsic maximum gate");
