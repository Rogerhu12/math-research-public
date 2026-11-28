"use strict";
// FIRST original W/b0, P02 residue zero, k^2+3k+8=0, f=1, row1=0.
// Exact functions.exec V8; fixed p=1009; K dimension2, quotient K dimension4.
// Fixed eight H/NV columns; ordinary q2/E2/E3/NV return only target1.
// 30-second internal limit, fixed polynomial exponent cap12, no retry.
const started=Date.now(),limit=30000,p=1009;
const counts={fieldProducts:0,fieldInverses:0,polynomialProducts:0,originalIdentities:0,monicReductions:0,columns:0,gaussianPivots:0};
function need(b,m){if(!b)throw Error(m||"exact identity failed");}
function tick(){need(Date.now()-started<limit,"absolute30");}
function mod(n){return ((n%p)+p)%p;}
function pow(a,n){let b=1;a=mod(a);while(n){if(n&1)b=mod(b*a);n=Math.floor(n/2);if(n)a=mod(a*a);}return b;}
class K{
 constructor(a=0,b=0){if(a instanceof K){this.a=a.a;this.b=a.b;}else{this.a=mod(a);this.b=mod(b);}}
 add(v){v=new K(v);return new K(this.a+v.a,this.b+v.b);}
 neg(){return new K(-this.a,-this.b);}
 sub(v){return this.add(new K(v).neg());}
 mul(v){v=new K(v);counts.fieldProducts++;if((counts.fieldProducts&1023)===0)tick();return new K(this.a*v.a-8*this.b*v.b,this.a*v.b+this.b*v.a-3*this.b*v.b);}
 inv(){need(!this.zero(),"zero field inverse");let n=mod(this.a*this.a-3*this.a*this.b+8*this.b*this.b);need(n!==0,"nonfield modulus");let z=new K(this.a-3*this.b,-this.b).mul(pow(n,p-2));need(this.mul(z).eq(1),"field inverse return");counts.fieldInverses++;return z;}
 div(v){return this.mul(new K(v).inv());}
 eq(v){v=new K(v);return this.a===v.a&&this.b===v.b;}
 zero(){return this.a===0&&this.b===0;}
 pair(){return [this.a,this.b];}
}
class P{
 constructor(v=0){this.c=new Map();if(v instanceof P){for(const [e,c]of v.c)this.c.set(e,c);}else if(v instanceof Map){for(const [e,c0]of v){let c=new K(c0);if(!c.zero())this.c.set(e,c);}}else{let c=new K(v);if(!c.zero())this.c.set("0,0",c);}}
 add(v){v=new P(v);let z=new Map(this.c);for(const[e,c]of v.c){let t=(z.get(e)||new K()).add(c);if(t.zero())z.delete(e);else z.set(e,t);}return new P(z);}
 neg(){return this.scale(-1);}
 sub(v){return this.add(new P(v).neg());}
 scale(v){v=new K(v);let z=new Map();for(const[e,c]of this.c){let t=c.mul(v);if(!t.zero())z.set(e,t);}return new P(z);}
 mul(v){v=new P(v);let z=new Map();counts.polynomialProducts++;tick();for(const[e,c]of this.c)for(const[f,d]of v.c){let a=e.split(",").map(Number),b=f.split(",").map(Number),i=a[0]+b[0],j=a[1]+b[1];need(i<=12&&j<=12,"fixed exponent capacity");let key=i+","+j,t=(z.get(key)||new K()).add(c.mul(d));if(t.zero())z.delete(key);else z.set(key,t);}return new P(z);}
 pow(n){let a=new P(1);for(let i=0;i<n;i++)a=a.mul(this);return a;}
 eq(v){return this.sub(v).c.size===0;}
 zero(){return this.c.size===0;}
 coefficient(i,j){return this.c.get(i+","+j)||new K();}
 profile(){let a=-1,b=-1;for(const e of this.c.keys()){let t=e.split(",").map(Number);a=Math.max(a,t[0]);b=Math.max(b,t[1]);}return {muDegree:a,sigmaDegree:b,terms:this.c.size};}
}
function mono(i,j,c=1){return new P(new Map([[i+","+j,new K(c)]]));}
function id(a,b,label){need(new P(a).eq(b),label);counts.originalIdentities++;}
function say(stage,data={}){emit({stage,...data,milliseconds:Date.now()-started,statistics:{...counts}});}
need(pow(-23,(p-1)/2)===p-1,"complete quadratic field irreducibility");
const k=new K(0,1),u=new K(2),ell=new K(1).div(2),m=new K(3).div(2),Q=k,delta=new K(1).sub(k),aw=new K(1).sub(ell);
const M=k.add(8).neg().div(4),bc=M.div(delta.mul(4));
const J=u.mul(2).mul(new K(1).sub(u)).add(ell.mul(Q));
const Ast=u.mul(Q).mul(4).sub(J),kap=u.mul(Q).mul(ell).div(Ast);
const T0=u.mul(2).sub(ell.mul(Q)).sub(u.mul(u).mul(2)),Phi=T0.add(u.mul(4)).sub(4).add(Q);
const P02=new K(2).sub(u.mul(3)).mul(u.mul(2).sub(ell.mul(Q))).sub(Q.mul(u)).add(u.mul(u).mul(u).mul(2));
need(P02.zero(),"complete original P02 zero");need(M.eq(delta.mul(ell.mul(ell)).sub(m.mul(m))),"original M");
need(kap.eq(k.add(15).div(94)),"original kappa identity");
for(const v of [k,u,Q,delta,ell,M,m,bc,Phi,Ast,T0,k.add(2),Q.sub(2),k.add(4),J.sub(Q),u.mul(2).sub(1)])need(v.mul(v.inv()).eq(1),"paid support");
const mu=mono(1,0),sig=mono(0,1),lam=mu.add(3).scale(new K(1).div(2)),T=mu.scale(kap);
const A2=mu.pow(2).add(mu.scale(4)).add(5).scale(new K(1).div(2));
const B3=mu.pow(3).add(mu.pow(2).scale(6)).add(mu.scale(12)).add(7).scale(new K(1).div(2));
const D=A2.scale(ell).sub(T.pow(2)),Kv=B3.scale(ell.mul(ell)).sub(A2.mul(T).scale(ell.mul(3))).add(T.pow(3).scale(2));
const Cst=Ast.mul(m.mul(m)).add(J.mul(delta).mul(ell.mul(ell)));
const q2=A2.scale(Cst.mul(2)).add(new P(3).sub(lam.scale(4)).scale(M.mul(ell).mul(Q).mul(2))).sub(T.pow(2).scale(u.mul(Q).mul(delta).mul(ell).mul(8)));
const qb=D.scale(delta.mul(8)).sub(mu.scale(2).add(3).add(A2.scale(kap.inv().mul(2))).scale(M));
id(q2,qb.scale(Q),"complete q2 to qb");
const qs=sig.pow(2).scale(M).sub(D),H=Kv.add(D.mul(sig).scale(3));
const N=T.pow(2).scale(4).add(mu.add(1).mul(T).scale(4)).sub(mu.pow(2).scale(3)).sub(mu.scale(10)).sub(11).add(T.add(new K(1).div(2)).mul(sig).scale(M.mul(4)));
class Rho{
 constructor(a=0,b=0){if(a instanceof Rho){this.a=a.a;this.b=a.b;}else{this.a=new P(a);this.b=new P(b);}}
 add(v){v=new Rho(v);return new Rho(this.a.add(v.a),this.b.add(v.b));}
 neg(){return new Rho(this.a.neg(),this.b.neg());}
 sub(v){return this.add(new Rho(v).neg());}
 mul(v){v=new Rho(v);return new Rho(this.a.mul(v.a).add(this.b.mul(v.b).scale(delta)),this.a.mul(v.b).add(this.b.mul(v.a)));}
 scale(v){return new Rho(this.a.scale(v),this.b.scale(v));}
 pow(n){let z=new Rho(1);for(let i=0;i<n;i++)z=z.mul(this);return z;}
 conj(){return new Rho(this.a,this.b.neg());}
 real(){need(this.b.zero(),"full rho odd part retained");return this.a;}
}
const rho=new Rho(0,1),pp=new Rho(1).add(rho),qq=new Rho(1).sub(rho);
const b=new Rho(ell,m.div(delta)).scale(new K(1).div(2)),c=b.conj();
id(b.mul(c).real(),bc,"original b*c");id(b.mul(pp).add(c.mul(qq)).real(),u,"original singleton mean");
const z=new Rho(),rows=[[z,z,pp,qq],[z,z,z,z],[pp,z,z,z],[qq,z,z,z]],one=[new Rho(1),z,new Rho(1),new Rho(1)];
function vm(a,b){return [a[0].mul(b[0]),a[0].mul(b[1]).add(a[1].mul(b[0])),a[2].mul(b[2]),a[3].mul(b[3])];}
function tr(v){return v[0].scale(aw).add(v[1]).add(b.mul(v[2])).add(c.mul(v[3]));}
function DK(v){return rows.map(row=>tr(vm(row,v)));}
const dv=DK(one),F2=tr(dv),Kd=DK(dv);
id(F2.real(),2,"original f=1");
for(let j=0;j<4;j++){let sq=j===1?tr(vm(rows[0],rows[1])).scale(2):tr(vm(rows[j],rows[j]));let mean=sq.sub(Kd[j].scale(2)).sub(vm(dv,dv)[j].scale(2)).add(F2.mul(dv[j]).scale(2));id(mean.real(),0,"true original mean "+j);}
function N4(v){const vv=vm(v,v),tv=tr(v);return tr(vm(dv,vv)).scale(2).sub(F2.mul(tr(vv))).sub(tv.mul(tr(vm(dv,v))).scale(4)).add(F2.mul(tv.pow(2)).scale(2)).add(tr(vm(v,DK(v))));}
const w=lam.sub(1).sub(T),hv=new Rho(new P(1).add(T.scale(2)).sub(sig.scale(3)),sig),kv=hv.conj();
const vphys=[new Rho(1),new Rho(w),hv,kv];
id(tr(vphys).real(),lam,"same original isolated trace");
const E2=b.mul(hv.sub(1).pow(2)).add(c.mul(kv.sub(1).pow(2))).sub(new Rho(A2)).real();
const E3=b.mul(hv.sub(1).pow(3)).add(c.mul(kv.sub(1).pow(3))).sub(new Rho(B3)).real();
const NV=N4(vphys).real();
id(qs,E2.scale(ell),"full original E2");
id(H,T.scale(3).sub(sig.scale(3)).mul(E2).scale(ell).sub(E3.scale(ell.mul(ell))),"full original E3");
id(N,NV.add(E2.scale(4)),"complete original NV");
say("new_P02_half_ell_complete_raw_original_definitions",{prime:p,fieldModulus:[8,3,1],fieldDegree:2,firstTarget:"Only entire k quadratic, f=1, row1=0 original residue component",rawNames:["q2","E2","E3","NV"],rawProfiles:[q2,E2,E3,NV].map(v=>v.profile()),allOriginalEmbeddingsKept:true,noP02DOrSigmaInverse:true});
const qhead=qb.coefficient(2,0);need(!qhead.zero(),"actual mu quadratic head");
const qm=qb.scale(qhead.inv()),sm=qs.scale(M.inv());
function reduce(v){
 let r=new P(v),aq=new P(),as=new P();let steps=0;
 for(;;){let found=null;for(const[e,co]of r.c){let a=e.split(",").map(Number);if(a[1]>=2&&(!found||a[1]>found[1]||(a[1]===found[1]&&a[0]>found[0])))found=[a[0],a[1],co];}
  if(!found)break;need(++steps<200,"fixed division cap");const t=mono(found[0],found[1]-2,found[2]);r=r.sub(t.mul(sm));as=as.add(t.scale(M.inv()));
 }
 for(;;){let found=null;for(const[e,co]of r.c){let a=e.split(",").map(Number);if(a[0]>=2&&(!found||a[0]>found[0]||(a[0]===found[0]&&a[1]>found[1])))found=[a[0],a[1],co];}
  if(!found)break;need(++steps<200,"fixed division cap");const t=mono(found[0]-2,found[1],found[2]);r=r.sub(t.mul(qm));aq=aq.add(t.scale(qhead.inv()));
 }
 id(v,r.add(aq.mul(qb)).add(as.mul(qs)),"ordinary monic remainder return");counts.monicReductions++;
 return {r,aq,as};
}
const basis=[new P(1),mu,sig,mu.mul(sig)],columns=[];
for(let i=0;i<2;i++)for(let j=0;j<4;j++){let v=basis[j].mul(i===0?H:N),red=reduce(v);columns.push({i,j,v,...red});counts.columns++;}
const exps=[[0,0],[1,0],[0,1],[1,1]],mat=exps.map((a,row)=>columns.map(c=>c.r.coefficient(...a)).concat([new K(row===0?1:0)]));
let rank=0,piv=[];
for(let col=0;col<8&&rank<4;col++){let rr=-1;for(let j=rank;j<4;j++)if(!mat[j][col].zero()){rr=j;break;}if(rr<0)continue;
 [mat[rank],mat[rr]]=[mat[rr],mat[rank]];let iv=mat[rank][col].inv();for(let j=0;j<9;j++)mat[rank][j]=mat[rank][j].mul(iv);
 for(let row=0;row<4;row++)if(row!==rank){let cc=mat[row][col];if(cc.zero())continue;for(let j=0;j<9;j++)mat[row][j]=mat[row][j].sub(cc.mul(mat[rank][j]));}
 piv.push(col);rank++;counts.gaussianPivots++;
}
let inconsistent=false;for(let row=rank;row<4;row++)if(!mat[row][8].zero())inconsistent=true;
if(inconsistent){say("new_P02_half_ell_target_not_returned",{rank,columns:8,quotientDimensionOverK:4,quotientDimensionOverFp:8,entireComponentRetained:true});return;}
const sol=Array.from({length:8},()=>new K());for(let row=0;row<rank;row++)sol[piv[row]]=mat[row][8];
let aq=new P(),as=new P(),ah=new P(),an=new P(),normal=new P();
for(let j=0;j<8;j++){const co=sol[j],cc=columns[j];normal=normal.add(cc.r.scale(co));aq=aq.sub(cc.aq.scale(co));as=as.sub(cc.as.scale(co));if(cc.i===0)ah=ah.add(basis[cc.j].scale(co));else an=an.add(basis[cc.j].scale(co));}
id(normal,1,"all fixed columns target1");
id(aq.mul(qb).add(as.mul(qs)).add(ah.mul(H)).add(an.mul(N)),1,"ordinary K[mu,sigma] original necessary return");
const omega=[aq.scale(Q.inv()),as.scale(ell).add(ah.mul(T.scale(3).sub(sig.scale(3))).scale(ell)).add(an.scale(4)),ah.scale(ell.mul(ell).neg()),an];
id(omega[0].mul(q2).add(omega[1].mul(E2)).add(omega[2].mul(E3)).add(omega[3].mul(NV)),1,"ordinary full q2 E2 E3 NV identity1");
say("new_P02_half_ell_complete_original_unit_return",{rank,columns:8,quotientDimensionOverK:4,quotientDimensionOverFp:8,originalOrder:["q2","E2","E3","completeNV"],ordinaryMultiplierProfiles:omega.map(v=>v.profile()),originalUnitReturned:true,entireNamedQuadraticComponentExcluded:true,allOtherP02WeightsRetained:true,noModNilpotenceOrQQPromotion:true});
