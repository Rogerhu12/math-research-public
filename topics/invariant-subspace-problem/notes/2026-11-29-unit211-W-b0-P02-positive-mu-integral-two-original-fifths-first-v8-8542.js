function W_P02_two_fifths_first_V8() {
"use strict";
function sha256_UTF8_JS(text){
 const s=unescape(encodeURIComponent(text)),bytes=Array.from(s,c=>c.charCodeAt(0)),n=bytes.length;
 bytes.push(128);while(bytes.length%64!==56)bytes.push(0);
 const hi=Math.floor(n/0x20000000),lo=(n*8)>>>0;
 for(let j=3;j>=0;j--)bytes.push((hi>>>(8*j))&255);
 for(let j=3;j>=0;j--)bytes.push((lo>>>(8*j))&255);
 const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
 const H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
 const ro=(v,k)=>(v>>>k)|(v<<(32-k));
 for(let off=0;off<bytes.length;off+=64){
  const w=new Array(64);
  for(let j=0;j<16;j++)w[j]=((bytes[off+4*j]<<24)|(bytes[off+4*j+1]<<16)|(bytes[off+4*j+2]<<8)|bytes[off+4*j+3])>>>0;
  for(let j=16;j<64;j++){const a=w[j-15],b=w[j-2];w[j]=(w[j-16]+(ro(a,7)^ro(a,18)^(a>>>3))+w[j-7]+(ro(b,17)^ro(b,19)^(b>>>10)))>>>0;}
  let [a,b,c,d,e,f,g,h]=H;
  for(let j=0;j<64;j++){
   const t1=(h+(ro(e,6)^ro(e,11)^ro(e,25))+((e&f)^((~e)&g))+K[j]+w[j])>>>0;
   const t2=((ro(a,2)^ro(a,13)^ro(a,22))+((a&b)^(a&c)^(b&c)))>>>0;
   h=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0;
  }
  for(let j=0;j<8;j++)H[j]=(H[j]+[a,b,c,d,e,f,g,h][j])>>>0;
 }
 return H.map(v=>v.toString(16).padStart(8,"0")).join("");
}
const PRIME=1009, START=Date.now(), DEADLINE=START+30000;
const records=[];
const STAT={baseInverseReturns:0,polynomialProducts:0,divisionReturns:0,
  bezoutReturns:0,rawGramReturns:0,ordinaryOriginalReturns:0,
  paidDenominatorReturns:0};
function ck(ok,msg){if(!ok)throw new Error(msg||"exact identity failed");}
function tick(){if(Date.now()>DEADLINE)throw new Error("fixed30sDeadline");}
function say(stage,extra){records.push(Object.assign({stage:stage,milliseconds:Date.now()-START},extra||{}));}
function mod(x){x%=PRIME;return x<0?x+PRIME:x;}
function trim(a){a=a.map(mod);while(a.length&&a[a.length-1]===0)a.pop();return a;}
function peq(a,b){a=trim(a);b=trim(b);return a.length===b.length&&a.every((x,i)=>x===b[i]);}
function padd(a,b){const c=Array(Math.max(a.length,b.length)).fill(0);for(let i=0;i<a.length;i++)c[i]=a[i];for(let i=0;i<b.length;i++)c[i]=mod(c[i]+b[i]);return trim(c);}
function psc(a,s){return trim(a.map(x=>mod(x*s)));}
function psub(a,b){return padd(a,psc(b,-1));}
function pmul(a,b){tick();if(!a.length||!b.length)return [];const c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);STAT.polynomialProducts++;return trim(c);}
function fpow(a,n){let z=1;while(n){if(n&1)z=mod(z*a);n=Math.floor(n/2);if(n)a=mod(a*a);}return z;}
function inv(a){a=mod(a);ck(a!==0,"zero Fp inverse");const b=fpow(a,PRIME-2);ck(mod(a*b)===1,"Fp inverse return");STAT.baseInverseReturns++;return b;}
function pdiv(a,b){tick();a=trim(a);b=trim(b);ck(b.length,"zero polynomial divisor");const before=a.slice(),q=Array(Math.max(0,a.length-b.length+1)).fill(0),iv=inv(b[b.length-1]);while(a.length>=b.length&&a.length){tick();const j=a.length-b.length,c=mod(a[a.length-1]*iv);q[j]=mod(q[j]+c);a=psub(a,Array(j).fill(0).concat(psc(b,c)));}const qq=trim(q);ck(peq(padd(pmul(qq,b),a),before),"ordinary polynomial division return");STAT.divisionReturns++;return [qq,a];}
function pgcd(a,b){while(b.length){const t=pdiv(a,b)[1];a=b;b=t;}return a.length?psc(a,inv(a[a.length-1])):[];}
function pxgcd(a,b){const aa=trim(a),bb=trim(b);let r0=aa.slice(),r1=bb.slice(),s0=[1],s1=[],t0=[],t1=[1];while(r1.length){const qr=pdiv(r0,r1),q=qr[0];r0=r1;r1=qr[1];const s=psub(s0,pmul(q,s1)),t=psub(t0,pmul(q,t1));s0=s1;s1=s;t0=t1;t1=t;ck(peq(padd(pmul(s0,aa),pmul(t0,bb)),r0),"two original Bezout return");STAT.bezoutReturns++;}ck(r0.length,"both original fifths zero");const iv=inv(r0[r0.length-1]),g=psc(r0,iv),s=psc(s0,iv),t=psc(t0,iv);ck(peq(padd(pmul(s,aa),pmul(t,bb)),g),"final two original Bezout return");STAT.bezoutReturns++;return [g,s,t];}
function pexact(a,b){const qr=pdiv(a,b);ck(!qr[1].length,"nonexact polynomial division");return qr[0];}
function plcm(a,b){return pexact(pmul(a,b),pgcd(a,b));}
function prof(a){a=trim(a);const text=JSON.stringify(a);return {degree:a.length-1,terms:a.filter(x=>x!==0).length,bytes:text.length,sha256:sha256_UTF8_JS(text)};}
class Rat{
 constructor(n,d){if(n instanceof Rat){this.n=n.n.slice();this.d=n.d.slice();return;}n=trim(Array.isArray(n)?n:[n===undefined?0:n]);d=trim(d===undefined?[1]:(Array.isArray(d)?d:[d]));ck(d.length,"zero rational denominator");if(!n.length){this.n=[];this.d=[1];return;}const g=pgcd(n,d);n=pexact(n,g);d=pexact(d,g);const iv=inv(d[d.length-1]);this.n=psc(n,iv);this.d=psc(d,iv);}
 add(v){v=R(v);return new Rat(padd(pmul(this.n,v.d),pmul(v.n,this.d)),pmul(this.d,v.d));}
 neg(){return new Rat(psc(this.n,-1),this.d);}
 sub(v){return this.add(R(v).neg());}
 mul(v){v=R(v);return new Rat(pmul(this.n,v.n),pmul(this.d,v.d));}
 div(v){v=R(v);ck(v.n.length,"zero weight inverse");return new Rat(pmul(this.n,v.d),pmul(this.d,v.n));}
 pow(n){ck(Number.isInteger(n)&&n>=0,"invalid rational power");let z=R(1),a=this;while(n){if(n&1)z=z.mul(a);n=Math.floor(n/2);if(n)a=a.mul(a);}return z;}
 eq(v){v=R(v);return peq(this.n,v.n)&&peq(this.d,v.d);}
 zero(){return !this.n.length;}
}
function R(v){return v instanceof Rat?v:new Rat(v);}
class XP{
 constructor(v){if(v instanceof XP){this.c=v.c.slice();return;}this.c=(Array.isArray(v)?v:[v===undefined?0:v]).map(R);while(this.c.length&&this.c[this.c.length-1].zero())this.c.pop();}
 add(v){v=X(v);const c=Array.from({length:Math.max(this.c.length,v.c.length)},()=>R(0));for(let i=0;i<this.c.length;i++)c[i]=this.c[i];for(let i=0;i<v.c.length;i++)c[i]=c[i].add(v.c[i]);return new XP(c);}
 neg(){return new XP(this.c.map(x=>x.neg()));}
 sub(v){return this.add(X(v).neg());}
 mul(v){v=X(v);tick();if(!this.c.length||!v.c.length)return X(0);const c=Array.from({length:this.c.length+v.c.length-1},()=>R(0));for(let i=0;i<this.c.length;i++)for(let j=0;j<v.c.length;j++)c[i+j]=c[i+j].add(this.c[i].mul(v.c[j]));return new XP(c);}
 scale(v){v=R(v);return new XP(this.c.map(x=>x.mul(v)));}
 divW(v){v=R(v);return new XP(this.c.map(x=>x.div(v)));}
 pow(n){let z=X(1),a=this;while(n){if(n&1)z=z.mul(a);n=Math.floor(n/2);if(n)a=a.mul(a);}return z;}
 eq(v){v=X(v);return this.c.length===v.c.length&&this.c.every((a,i)=>a.eq(v.c[i]));}
 coeff(i){return i<this.c.length?this.c[i]:R(0);}
 zero(){return !this.c.length;}
 eval(v){v=R(v);let z=R(0);for(let i=this.c.length-1;i>=0;i--)z=z.mul(v).add(this.c[i]);return z;}
}
function X(v){return v instanceof XP?v:new XP(v);}
let DELTA;
class RH{
 constructor(a,b){if(a instanceof RH){this.a=a.a;this.b=a.b;}else{this.a=X(a);this.b=X(b===undefined?0:b);}}
 add(v){v=H(v);return new RH(this.a.add(v.a),this.b.add(v.b));}
 neg(){return new RH(this.a.neg(),this.b.neg());}
 sub(v){return this.add(H(v).neg());}
 mul(v){v=H(v);return new RH(this.a.mul(v.a).add(this.b.mul(v.b).scale(DELTA)),this.a.mul(v.b).add(this.b.mul(v.a)));}
 scale(v){return new RH(this.a.scale(v),this.b.scale(v));}
 pow(n){let z=H(1),a=this;while(n){if(n&1)z=z.mul(a);n=Math.floor(n/2);if(n)a=a.mul(a);}return z;}
 eq(v){v=H(v);return this.a.eq(v.a)&&this.b.eq(v.b);}
 conj(){return new RH(this.a,this.b.neg());}
}
function H(v,b){return v instanceof RH?v:new RH(v,b);}
function rawEq(a,b,label){ck(H(a).eq(b),label);STAT.rawGramReturns++;}
function ordinaryEq(a,b,label){ck(X(a).eq(b),label);STAT.ordinaryOriginalReturns++;}
function xprof(v){v=X(v);const data=v.c.map(c=>[c.n,c.d]),txt=JSON.stringify(data);return {chiDegree:v.c.length-1,bytes:txt.length,sha256:sha256_UTF8_JS(txt)};}
function dot(tags,original){let z=X(0);for(let i=0;i<tags.length;i++)z=z.add(tags[i].mul(original[i]));return z;}
function tagScale(a,v){return a.map(x=>x.mul(v));}
function tagSub(a,b){return a.map((x,i)=>x.sub(b[i]));}
try{
 const k=R([0,1]),e=k.pow(2).add(k.mul(5)).add(8).div(k.mul(2)),u=e.add(1);
 const Q=e.mul(k),delta=R(1).sub(Q),Vbar=u.mul(k).add(2);
 const ell=u.mul(-2).div(k.mul(k.add(3))),m=u.sub(ell);
 const M=delta.mul(ell.pow(2)).sub(m.pow(2)),bc=M.div(delta.mul(4));
 const J=u.mul(2).mul(R(1).sub(u)).add(ell.mul(Q));
 const theta=u.sub(ell.mul(Q)),T0=u.mul(2).sub(ell.mul(Q)).sub(u.pow(2).mul(2));
 const Phi=T0.add(u.mul(4)).sub(4).add(Q),Ast=u.mul(Q).mul(4).sub(J);
 const P02=R(2).sub(u.mul(3)).mul(u.mul(2).sub(ell.mul(Q))).sub(Q.mul(u)).add(u.pow(3).mul(2));
 ck(P02.zero(),"P02 exact weight parameterization");
 ck(ell.mul(k).mul(Vbar).eq(u.mul(k.add(2).pow(2).sub(e.mul(k).mul(2)))),"entire W weight return");
 const C3=k.pow(3).add(k.pow(2).mul(4)).add(k.mul(7)).add(8);
 const h=C3.div(k.pow(2).mul(k.add(3)).mul(2));
 const beta=u.mul(k.add(2).pow(2)).mul(2).div(k.mul(k.add(3)));
 const gamma=u.sub(beta),l=ell.sub(R(1).div(2));
 ck(bc.eq(u.pow(2).mul(C3).div(k.pow(2).mul(k.add(3).pow(3)).mul(2))),"bc compact weight return");
 ck(gamma.eq(u.mul(e).mul(-2).div(k.add(3))),"gamma compact return");
 ck(theta.eq(beta),"theta beta return");
 const chi=X([R(0),R(1)]),f=chi.add(u.div(2));
 const G=e.mul(T0),Pc=e.mul(T0.pow(2)).neg(),Pf=T0.mul(J.sub(Q));
 const t=f.scale(Pf).add(Pc).neg().divW(bc.mul(Q).mul(Phi));
 const V=f.scale(J).sub(G).add(t.scale(bc.mul(Q))).divW(Q);
 const W1=f.scale(u.mul(2)).add(T0.div(2));
 const xm=V.scale(theta).sub(W1.scale(m)).divW(M);
 const ym=W1.scale(ell).sub(V.scale(u)).divW(M);
 const A1=f.scale(2).sub(V.scale(2)).add(t.scale(bc.mul(2)));
 ordinaryEq(t.scale(bc),chi.scale(beta),"true centered t");
 ordinaryEq(V,chi.scale(u.mul(2)).add(u.div(2)),"true centered V");
 ordinaryEq(A1,chi.scale(e.add(gamma).mul(-2)),"true centered A1");
 DELTA=delta;
 const b=H(ell.div(2),m.div(delta.mul(2))),c=b.conj(),a=H(R(1).sub(ell));
 const p=H(1,1),q=p.conj(),xx=H(xm,ym),yy=xx.conj();
 const rb=xx.sub(a.mul(p)).sub(c.mul(H(t))),rc=yy.sub(a.mul(q)).sub(b.mul(H(t)));
 rawEq(b.mul(c),bc,"rho bc return");
 rawEq(xx,p.scale(R(1).div(2)).add(c.mul(H(chi)).scale(u.div(bc))),"true centered X");
 rawEq(yy,q.scale(R(1).div(2)).add(b.mul(H(chi)).scale(u.div(bc))),"true centered Y");
 rawEq(rb,p.scale(l).add(c.mul(H(chi)).scale(gamma.div(bc))),"true centered rB");
 rawEq(rc,q.scale(l).add(b.mul(H(chi)).scale(gamma.div(bc))),"true centered rC");
 const rows=[[H(0),H(0),p,q],[H(0),H(A1),rb,rc],[p,rb,H(0),H(t)],[q,rc,H(t),H(0)]];
 const one=[H(1),H(0),H(1),H(1)];
 function va(v,w){return v.map((x,i)=>x.add(w[i]));}
 function vs(s,v){return v.map(x=>H(s).mul(x));}
 function vm(v,w){return [v[0].mul(w[0]),v[0].mul(w[1]).add(v[1].mul(w[0])),v[2].mul(w[2]),v[3].mul(w[3])];}
 function tau(v){return a.mul(v[0]).add(v[1]).add(b.mul(v[2])).add(c.mul(v[3]));}
 function DK(v){return rows.map(row=>tau(vm(row,v)));}
 const dv=DK(one),F2=tau(dv),Kd=DK(dv);
 rawEq(F2,H(f.scale(2)),"F2 true return");
 rawEq(dv[1],H(chi.scale(e.mul(-2)).add(u.mul(l))),"true centered d1");
 function mean(j){const sq=j===1?tau(vm(rows[0],rows[1])).scale(2):tau(vm(rows[j],rows[j]));return sq.sub(Kd[j].scale(2)).sub(vm(dv,dv)[j].scale(2)).add(F2.mul(dv[j]).scale(2));}
 rawEq(mean(0),0,"raw E0");
 const E1h=mean(1),EB=mean(2),EC=mean(3);
 ck(E1h.b.zero(),"E1 even");rawEq(EC,EB.conj(),"conjugate full singleton mean");
 function N4(v){return tau(vm(dv,vm(v,v))).scale(2).sub(F2.mul(tau(vm(v,v)))).sub(tau(v).mul(tau(vm(dv,v))).scale(4)).add(F2.mul(tau(v).pow(2)).scale(2)).add(tau(vm(v,DK(v))));}
 rawEq(N4(rows[0]),0,"true N0 at P02 zero");
 const N1h=N4(va(rows[0],rows[1])).sub(N4(rows[0])).sub(N4(rows[1]));
 ck(N1h.b.zero(),"N1 even");
 const E1=E1h.a,EBe=EB.a,EBo=EB.b,N1=N1h.a,original=[E1,EBe,EBo,N1];
 const a0=l.mul(T0),a1=R(2).mul(u.mul(2).add(1)).mul(gamma).add(u.mul(e).mul(8));
 const a2=u.mul(ell).mul(gamma).mul(-2).div(bc).sub(e.mul(8));
 ordinaryEq(E1,X([a0,a1,a2]),"full original E1 coefficients");
 const n0=gamma.mul(4).mul(e.pow(2).mul(2).add(ell.sub(1).mul(Q)));
 const n1=gamma.mul(u).mul(2).div(bc).mul(ell.mul(R(2).sub(u)).mul(2).sub(u).sub(gamma)).sub(gamma.mul(8));
 ordinaryEq(N1,X([R(0),n0,n1]),"full original N1 coefficients");
 const n=gamma.mul(k).mul(e).mul(k.add(2).pow(2)).mul(32).div(C3);
 ck(n1.eq(n)&&n0.eq(n.mul(h)),"two complete N1 coefficients");
 ordinaryEq(N1,chi.mul(chi.add(h)).scale(n),"full original N1 factorization");
 const C=EBe.scale(m).add(EBo.scale(ell.mul(delta)));
 const c0=l.mul(T0.add(u.mul(l).mul(Q).mul(2)));
 const c1=u.mul(2).sub(1).mul(theta).sub(beta.mul(delta)).mul(2);
 const c2=u.mul(gamma).mul(m).mul(2).div(bc);
 ordinaryEq(C,X([c0,c1,c2]),"full rho-weighted two original mean coefficients");
 rawEq(H(0,1).mul(b.mul(EB).sub(c.mul(EC))),H(C),"rho weighted original mean return");
 say("new_P02_mu_integral_entire_parameter_and_true_raw_mean_returns",{
  prime:PRIME,originalNames:["E1","EBe","EBo","N1"],
  degreesChi:original.map(x=>x.c.length-1),allOriginalGramReturned:true,
  P02ExactlyZero:true,muOnlyAssumedIntegral:true,
  noLambdaSigmaValueGateExecuted:true,noEightDimensionalReplay:true,
  statistics:Object.assign({},STAT)});
 const zero=X(0),line=chi.add(h);
 const tagL=[line.divW(a0),zero,zero,chi.scale(a2).add(a1).neg().divW(a0.mul(n))];
 ordinaryEq(dot(tagL,original),line,"ordinary four-source chi+h identity");
 const qe=chi.scale(a2).add(a1.sub(a2.mul(h)));
 const qc=chi.scale(c2).add(c1.sub(c2.mul(h)));
 const se=e.mul(k.add(2)).neg().div(k.pow(3).mul(k.add(3).pow(2)).mul(2)),sc=se.mul(u);
 const P5=trim([-128,-112,-40,13,10,1]),Q5=trim([96,260,274,165,54,7]);
 const tagP=tagSub([X(1),zero,zero,zero],tagScale(tagL,qe)).map(x=>x.divW(se));
 const tagQ=tagSub([zero,X(m),X(ell.mul(delta)),zero],tagScale(tagL,qc)).map(x=>x.divW(sc));
 ordinaryEq(E1.sub(qe.mul(line)),X(R(P5).mul(se)),"first exact fifth remainder");
 ordinaryEq(C.sub(qc.mul(line)),X(R(Q5).mul(sc)),"second exact fifth remainder");
 ordinaryEq(dot(tagP,original),X(R(P5)),"full first fifth four-original-source return");
 ordinaryEq(dot(tagQ,original),X(R(Q5)),"full second fifth four-original-source return");
 const paid=[
  ["k",[0,1]],["k_plus_one",[1,1]],["k_plus_two",[2,1]],["k_plus_three",[3,1]],["k_plus_four",[4,1]],
  ["e_numerator",[8,5,1]],["u_numerator",[8,7,1]],["M_C3",[8,7,4,1]],
  ["Astar_numerator",[4,7,2]],["prior_entire_P02_ellhalf_quadratic",[8,3,1]]
 ];
 function paidDen(poly){let rem=trim(poly);ck(rem.length,"zero terminal denominator");for(const item of paid){while(rem.length>1){const g=pgcd(rem,item[1]);if(g.length<=1)break;rem=pexact(rem,g);}}ck(rem.length===1,"unpaid final pure-k denominator");inv(rem[0]);STAT.paidDenominatorReturns++;return true;}
 function payXP(poly){for(const cf of X(poly).c)paidDen(cf.d);}
 for(const v of original.concat(tagL,tagP,tagQ))payXP(v);
 say("new_P02_two_explicit_fifths_complete_four_original_sources",{
  first:prof(P5),second:prof(Q5),sameChi:true,oldPaidDenominatorsOnly:true,
  chiPlusH: xprof(line),lineAndBothFifthsReturned:true,
  priorEllHalfChartReusedAsUnitOnly:true,statistics:Object.assign({},STAT)});
 const ans=pxgcd(P5,Q5),g=ans[0],s=ans[1],tt=ans[2];
 const finalTag=tagP.map((x,i)=>x.scale(R(s)).add(tagQ[i].scale(R(tt))));
 ordinaryEq(dot(finalTag,original),X(R(g)),"final full four original rational return");
 finalTag.forEach(payXP);
 const rawDen=original.map(F=>{let den=[1];for(const cf of F.c)den=plcm(den,cf.d);paidDen(den);return den;});
 const rawNum=original.map((F,i)=>F.scale(R(rawDen[i])));
 rawNum.forEach(F=>F.c.forEach(c=>ck(peq(c.d,[1]),"raw mean not ordinary Fp[k,chi]")));
 const rawTags=finalTag.map((v,i)=>v.divW(R(rawDen[i])));
 let finalDen=[1];for(const tag of rawTags)for(const cf of tag.c)finalDen=plcm(finalDen,cf.d);
 paidDen(finalDen);
 const ordinaryTags=rawTags.map(tg=>tg.scale(R(finalDen)));
 ordinaryTags.forEach(F=>F.c.forEach(c=>ck(peq(c.d,[1]),"final tag not ordinary Fp[k,chi]")));
 const ordinaryTarget=R(pmul(finalDen,g));
 ordinaryEq(dot(ordinaryTags,rawNum),X(ordinaryTarget),"final ordinary four original numerator identity");
 const cert={originalNames:["E1","EBe","EBo","N1"],g:g,bezoutP:s,bezoutQ:tt,
  rawDenominators:rawDen,ordinaryTarget:ordinaryTarget.n,
  ordinaryMultipliers:ordinaryTags.map(F=>F.c.map(c=>c.n)),
  rawOriginalNumerators:rawNum.map(F=>F.c.map(c=>c.n))};
 const certText=JSON.stringify(cert);
 tick();
 say("new_P02_mu_integral_two_fifths_final_original_unit_or_full_cover",{
  gcd:prof(g),gcdIsOne:peq(g,[1]),fullNonconstantGRetained:!peq(g,[1]),
  twoOriginalBezoutReturned:true,allFourOrdinaryOriginalNumeratorsReturned:true,
  finalPureKDenominator:prof(finalDen),allFinalDenominatorsOldPaid:true,
  finalNonzeroOriginalIndices:ordinaryTags.map((v,i)=>v.zero()?null:i).filter(i=>i!==null),
  certificateBytes:certText.length,certificateSHA256:sha256_UTF8_JS(certText),
  noSpectrumRootSelected:true,noRankOrFieldTargetReplay:true,
  statistics:Object.assign({},STAT)});
 return {status:"completed",executionKind:"functions.exec V8",prime:PRIME,
  fixedDeadlineMilliseconds:30000,elapsedMilliseconds:Date.now()-START,records:records,
  entireNamedChartExcluded:peq(g,[1])};
}catch(error){
 say("new_P02_two_fifths_first_V8_incomplete",{error:String(error&&error.stack||error),statistics:Object.assign({},STAT)});
 return {status:"incomplete",executionKind:"functions.exec V8",prime:PRIME,
  fixedDeadlineMilliseconds:30000,elapsedMilliseconds:Date.now()-START,records:records,
  entireNamedChartExcluded:false};
}
}