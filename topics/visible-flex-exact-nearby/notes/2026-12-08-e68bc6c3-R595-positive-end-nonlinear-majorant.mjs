import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function positiveEndMajorants(A,input={}){

const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=A;
const sum=(...x)=>x.reduce(add,Z),pw=(x,n,d=1)=>exp(scale(log(x),n,d)),enc=x=>({Q160:x.map(String),range:toFloat(x)});
const c={a:I("8.153"),m:I("1.142"),b:I("7.526"),w:I("7.003"),d:I(".5688"),p:I("1.512"),q:I(".513"),k:I("9.583"),f:I(".001")};
function price(jets,metric){
 if(jets.length!==6||metric.length!==3||[...jets,...metric].some(x=>I(x)[0]<0n))throw Error('nonnegative jet and metric upper bounds required');
 const [z,p,q,h11,h12,h22]=jets.map(I),[g,g1,g2]=metric.map(I);
 const E=exp(scale(g,2)),Em=sub(E,U),Er=sub(Em,scale(g,2));
 const La=sum(h11,mul(g1,c.p),scale(mul(g,add(c.a,U)),2));
 const Lm=sum(h12,mul(g1,c.q),scale(mul(g,c.m),2));
 const Lc=sum(h22,mul(g1,c.p),scale(mul(g,add(c.b,U)),2));
 const Lw=sum(scale(z,2),scale(sum(mul(c.p,p),mul(c.q,q)),2),scale(mul(g,add(sq(c.p),sq(c.q))),2));
 const Lk=sum(g2,scale(mul(g,c.k),2));
 const Ra=sum(mul(Er,add(c.a,U)),mul(Em,add(h11,mul(g1,c.p))),mul(E,mul(g1,p)));
 const Rm=sum(mul(Er,c.m),mul(Em,add(h12,mul(g1,c.q))),mul(E,mul(g1,q)));
 const Rc=sum(mul(Er,add(c.b,U)),mul(Em,add(h22,mul(g1,c.p))),mul(E,mul(g1,p)));
 const Rw=sum(mul(Er,add(sq(c.p),sq(c.q))),scale(mul(Em,sum(mul(c.p,p),mul(c.q,q))),2),mul(E,add(sq(p),sq(q))));
 const Rk=add(mul(Er,c.k),mul(Em,g2));
 const f1=sum(mul(c.b,La),mul(c.a,Lc),scale(mul(c.m,Lm),2),mul(c.w,Lk),mul(c.k,Lw));
 const f2=sum(mul(c.b,Ra),mul(c.a,Rc),scale(mul(c.m,Rm),2),mul(c.w,Rk),mul(c.k,Rw),mul(add(La,Ra),add(Lc,Rc)),sq(add(Lm,Rm)),mul(add(Lk,Rk),add(Lw,Rw)));
 const beta1=div(Lw,c.d),beta2=div(Rw,c.d),reserve=sub(U,add(beta1,beta2));
 if(reserve[0]<=0n)throw Error("whole nonlinear W reserve");
 const P=div(E,pw(reserve,3,2)),first=add(scale(g,2),scale(beta1,3,2));
 const tail=sub(sub(P,U),first);
 if(tail[0]<0n)throw Error("positive denominator tail");
 const out=div(sum(mul(f2,P),mul(f1,sub(P,U)),mul(c.f,tail)),pw(c.d,3,2));
 return {jets,metric,reserve:enc(reserve),linearF:enc(f1),higherF:enc(f2),prefactor:enc(P),prefactorTail:enc(tail),remainder:enc(out)};
}
if(input.jets)return price(input.jets,input.metric??["0","0","0"]);
const e="0.001",fixed=price(Array(6).fill(e),["0","0","0"]),joint=price(Array(6).fill(e),[e,e,e]);
const fixedCoefficient=div(fixed.remainder.Q160.map(BigInt),sq(I(e))),jointCoefficient=div(joint.remainder.Q160.map(BigInt),sq(I(e)));
if(fixedCoefficient[1]>=I(3000)[0]||jointCoefficient[1]>=I(46300)[0])throw Error("choose honest rounded constants "+toFloat(fixedCoefficient)+" "+toFloat(jointCoefficient));
return {status:"R595 exact anisotropic Gauss remainder on every chi=0 positive end collar; no angular flow, all joint metric terms",radius:e,fixed, joint,fixedCoefficient:enc(fixedCoefficient),jointCoefficient:enc(jointCoefficient),strictBounds:{fixed:3000,joint:46300}};

}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const names={'2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9','2026-12-08-e68bc6c3-R595-forty-seven-nonlinear-receipt.json':'1dab59af8db9f237520974037aa9e79f09bb1363'};
 for(const [name,want] of Object.entries(names)){
  const s=readFileSync(new URL(name,import.meta.url),'utf8'),got=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
  if(got!==want)throw Error('different input '+name+' '+got);
 }
 const out=JSON.stringify(positiveEndMajorants(A))+'\n';process.stdout.write(out);process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(out),sha256:createHash('sha256').update(out).digest('hex')})+'\n');
}
