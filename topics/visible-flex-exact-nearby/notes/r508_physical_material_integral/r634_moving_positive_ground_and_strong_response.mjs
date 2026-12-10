import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {positiveReferenceCurvature} from '../2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
function file(name,sha,parse=true){
 const buf=readFileSync(new URL('../2026-12-06-e68bc6c3-'+name,import.meta.url));
 if(createHash('sha1').update('blob '+buf.length+'\0').update(buf).digest('hex')!==sha)throw Error('clock provenance');
 return parse?JSON.parse(buf):null;
}
file('R487-positive-tail-supersolution.mjs','1dd41de7766b88f247185a251758fadd8ffdf9eb',false);
const original=file('R487-final-physical-turning-circles-receipt.json','d593df4b9ce3130ca00fc10c3c2facbc354ae243');
const data=file('amplitude-frozen-conformal-metric-data.json','b844742506799542ecd964a445608022326d098d');
const ONE=1n<<128n,fl=(a,b)=>a<0n&&a%b?a/b-1n:a/b,ce=(a,b)=>-fl(-a,b);
function I(x){const [a,b='']=String(x).replace('-','').split('.');const k=BigInt((a||'0')+b)*(String(x)[0]==='-'?-1n:1n),t=10n**BigInt(b.length);return [fl(k*ONE,t),ce(k*ONE,t)];}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function div(a,b){if(b[0]<=0n)throw Error('positive time');const v=[fl(ONE*ONE,b[1]),ce(ONE*ONE,b[0])],p=[a[0]*v[0],a[0]*v[1],a[1]*v[0],a[1]*v[1]].sort((x,y)=>x<y?-1:x>y?1:0);return [fl(p[0],ONE),ce(p[3],ONE)];}
function roots(){const J=[I("4.63176731631272577816090963726")[0],I("4.63176731631272577816090963727")[1]];const res=[];for(const [a,b] of [["4.6714182148","4.6714182149"],["6.2309203310","6.2309203312"]]){const r=sub([I(a)[0],I(b)[1]],J);const cs=positiveReferenceCurvature(data,0,true),ch=positiveReferenceCurvature(data,1,true);const h=sub(ch.k(r),cs.k(r));const eta=Number(original.eta),sl=[eta-1.336e-10,eta+1.336e-10].map(e=>positiveReferenceCurvature(data,e,true).rootSlope(r));res.push({a,b,dKdEta:h.map(String),negKprimeBound:sl.map(c=>c.map(String))});}return res;}
function collars(){const j=[I('4.63176731631272577816090963726')[0],I('4.63176731631272577816090963727')[1]],res=[];for(const [ra,rb,sign] of [['4.67141821484','4.67141821486',-1],['6.230920331054','6.23092033111',1]])for(const e of [original.eta-1.336e-10,original.eta+1.336e-10]){const z=sub([I(ra)[0],I(rb)[1]],j),m=positiveReferenceCurvature(data,e,true),cut=I('.000010')[1],queue=[[0n,cut],[cut,I('.005999')[1]]];let count=0,low=null,high=null;while(queue.length){const [p,q]=queue.pop(),time=[p,q],cell=sign>0?add(z,time):sub(z,time);let v;if(q<=cut){v=m.rootSlope(cell);if(sign<0)v=neg(v);}else v=div(m.k(cell),time);if(v[0]>=ONE&&v[1]<=80n*ONE){count++;if(low===null||low>v[0])low=v[0];if(high===null||high<v[1])high=v[1];continue;}const mid=(p+q)>>1n;if(mid===p||mid===q)throw Error('unproved curvature ratio');queue.push([p,mid],[mid,q]);}res.push({e,ra,rb,checked:count,min:String(low),max:String(high)});}return res;}
const control=roots(),curvature=collars();
function prices(){
const SCALE=10n**60n;
function R(x){if(typeof x==='bigint')return x;const [a,b='']=String(x).split('.');if(!/^[0-9]*$/.test(a+b)||b.length>60)throw Error('decimal');return BigInt((a||'0')+b.padEnd(60,'0'));}
const sum=(...x)=>x.map(R).reduce((a,b)=>a+b,0n);
const ceil=(a,b)=>(a+b-1n)/b;
const mul=(...x)=>x.map(R).reduce((a,b)=>ceil(a*b,SCALE),SCALE);
const div=(a,b)=>ceil(R(a)*SCALE,R(b));
function sqrt(x){let n=R(x)*SCALE;if(!n)return 0n;let h=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const t=(h+n/h)/2n;if(t>=h)return h*h===n?h:h+1n;h=t;}}
const lt=(a,b)=>{if(R(a)>=R(b))throw Error('strict price');};
const r=R('.00000040'),e=R('.00000000001'),b=R('.4723'),W=R('.6443'),Z=R('3.043'),w=R(2),P=R('1.602'),A=R('.75'),C=R('12.252'),M=R('1.477'),X=R('8.218'),K=R('2.511'),U0=R('1.002'),FA=R('.000279');
const ds=mul('2.00001','1.236',e),du=mul('13.261',e),dp=r,shift=sum(1,ds);
const dW=sum(mul(2,r),mul(shift,sum(mul(2,sum(P,A),r),mul(2,r,r))),mul(sum(mul(P,P),mul(A,A)),ds));
function frame(B,g){return sum(mul(ds,B),mul(shift,sum(r,div(mul(du,sum(g,r)),'.898'))));}
const dX=frame(sum(1,X),P),dC=frame(sum(1,C),P),dM=frame(M,A);
const dK=sum(mul(ds,K),mul(shift,2502,e));
const dF=sum(mul(C,dX),mul(X,dC),mul(2,M,dM),mul(dX,dC),mul(dM,dM),mul(K,dW),mul(dK,sum('4.427',dW)));
const V=sum(mul(2,K),div(mul(3,FA),W)),dV=sum(mul(2,dK),div(mul(3,sum(dF,div(mul(FA,dW),W))),sum(W,-dW)));
const E0=sum(mul(w,w),mul(P,w,Z)),dE=sum(mul(ds,w,w),mul(r,w,Z));
const ric=div(sum(mul(dV,sum(E0,dE)),mul(V,dE),mul(Z,sum(mul(du,sum(X,C)),mul(sum(U0,du),sum(dX,dC)))),div(mul(dC,sum(mul(V,E0),mul(U0,sum(X,C),Z))),b)),sum(b,-dC));
const minW=R('.644'),rtW=R('.802'),dD=sum(div(dC,mul(minW,rtW)),div(mul('1.5',C,dW),mul(minW,minW,rtW)));
lt(dW,sum(W,-minW));lt(mul(rtW,rtW),minW);lt(ric,'.00248');lt(dD,'.000151');
lt(0,sum('.002753838',-ric));lt(mul('2.41','.235','1.000001'),mul(16,sum('.06',-dD,-R('.000000005'))));
lt(sum(dF,FA),'.000300');
function up(v){return String(ceil(v,10n**44n)).padStart(16,'0').replace(/(.{16})$/,'.$1');}
const material=Object.fromEntries(Object.entries({deltaW:dW,deltaC:dC,deltaM:dM,deltaX:dX,deltaK:dK,deltaF:dF,deltaV:dV,deltaNormal:dD,additionalRiccati:ric}).map(([k,v])=>[k,up(v)]));

const reserve=R('.00028');lt(sum(ric,reserve),'.002753838');
const rad=R('.005999'),qmin=R('.088'),qmax=R(26),expo=R('1.12'),wmin=R('.994'),wmax=R('1.612'),wcmin=R('.611'),wcmax=R('7.279'),bp=R('.241');
lt(qmin,div(mul(wmin,bp),'2.699'));lt(R('7.279'),mul('2.699','2.699'));lt(div(mul(wmax,'12.253'),'.781'),qmax);lt(mul('.781','.781'),wcmin);
lt(div(1,sum(1,-mul(rad,div(sum(mul('.392','8.22'),div(mul(wmax,'1.61','.15'),wcmin)),bp)))),expo);
lt(div(mul(qmax,expo),qmin),335);lt(div(mul(qmax,expo),mul(wmin,wcmin)),49);
lt(div(mul(wmax,wcmax,expo),qmin),151);lt(div(expo,mul(qmin,wmin,wcmin)),22);lt(mul(qmax,expo,wmax,wcmax),350);
const turnX=sum(mul(2,151),350,mul(sum(1,mul(2,Z,Z)),rad,rad,151,'1.05'));
lt(turnX,655);lt(mul(rad,151,'1.05'),1);lt(div(1,mul('.023',reserve)),160000);
const shear=div(mul(3,'.000021'),mul(2,'40000000000',rad,'.0774'));lt(mul('.0774','.0774'),rad);lt(shear,'.00000001');
lt(mul(660,sum(div(mul(2,3000),'100000000'),mul(49,sum(mul(2,shear),mul(shear,shear))))),'.04');
const far=R('600000000000');lt(mul(1100,far,'0.00000000000000001'),'.01');
const kprice=mul(100000000,410,800000,2);lt(mul(kprice,'.000000000000000001'),'.07');

const sig=R('.000021'),sx=div(sig,'40000000000'),rr=div(sx,16),farD=div(sig,'100000000000000000');
const evx=sqrt(sum(1,div(1,mul(3,rr)))),evp=sqrt(sum(1,div(4,mul(3,farD))));
const lift= sum(sqrt(sum(div(1,'.0005'),div('.0005',3))),div(sqrt(div(mul(80,'.0005','.0005'),12)),div(sig,800)));
const F0=R(2),H0=R(2),rhs=sum(1340,mul(400,sqrt(6),F0),mul(100000,H0),mul(3100,sqrt(655),lift));
const E=div(rhs,'.88'),Nr=sum(lift,mul(sqrt(655),E)),htH=mul(evx,sum(sqrt(2),mul(sqrt('.006'),2,Nr)));
const X1=div(htH,rr),X2=div(mul(2,htH),mul(rr,rr));
const pp1=sum(mul('.48',22,sum(X2,div(X1,rr))),mul(3000,htH),mul(335,F0),X1);
const pp0=mul(2,sum(mul(evx,sqrt(div(2,'.0029995')),49,2,Nr),mul('.003',pp1)));
const T1=mul(335,X1),T2=sum(mul(335,335,X2),mul(335,335,335,div(268000,sig),X1));
const RT=sum(mul(151,pp0),mul(7,T1)),RX=sum(mul(335,302,div(pp0,rr)),mul(div(14,sig),T1),mul(7,T2));
const ST=div(sum(RX,mul('.392',T1)),mul('.994','.994')),TT=div(sum(T2,mul('.392',RT)),mul('.994','.994'));
const SSc=div(sum(mul(9,TT),mul(3,ST),mul(4,sum(htH,mul(2,RT),T1)),mul(22,2,sum(T2,div(mul(2,T1),sig))),mul(22,sum(F0,RT,T1))),'.24');
const UF=mul(sqrt(2),sqrt(far),E),hf=mul(4,evp,UF),pf=sum(mul(200,evp,UF),mul(sqrt(6),sum(div(mul(800,evp,UF),farD),mul(101,evp,UF))),mul(6,F0));
const fth=div(mul(4,hf),farD),fthh=div(mul(32,hf),mul(farD,farD)),ft=mul(45,sum(pf,mul(100,fth))),ftth=div(mul(4,ft),farD);
const fS=mul(11010,sum(ftth,mul('1.003',fth))),fT=mul(11010,sum(fthh,mul('1.003',ft)));
const SSf=div(sum(mul(9,fT),mul(3,fS),mul(1400000,sum(hf,mul(170,ft),mul(80,fth))),mul(230000,5,sum(fthh,div(mul(2,fth),sig))),mul(230000,sum(F0,ft,fth))),'.47');
lt(SSc,'1'+'0'.repeat(85));lt(SSf,'1'+'0'.repeat(85));
return {material,allThreeUnitInputs:{turnHssCeil:String(ceil(SSc,SCALE)),farHssCeil:String(ceil(SSf,SCALE)),allEight:'1e85',input:'.000021',output:'5.25e-23'},turnEmbedding:'655',L2Squared:'160000',farEmbedding:'600000000000',movingCutTrace:'100000',realReserve:'.00028',turnNormalizedComplexLoss:'.04',farComplexLoss:'.02',auxiliaryFirstOrderLoss:'.08'};
}
console.log(JSON.stringify({control,curvature,...prices()}));
