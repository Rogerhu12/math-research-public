import {readFileSync} from 'node:fs';
import {I,U,Z,ONE,fromFloat,toFloat,neg,mul,add,sub,scale,div,sq,abs,hull,sym,max,min,exp,sqrt} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {amplitudeCells,generateAlignedCaps} from './2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
function pricePureRadial(data,old,graphWeight=false){
 const read=amplitudeCells(data,3), caps=generateAlignedCaps(data,old,{eta:'1.3351e-10',southShift:'2.501e-11',northShift:'4.501e-10'}),t0=I(1/1250),stop=I('.780'),eta=I('1.3351e-10');
 const E=x=>[fromFloat(x[0])[0],fromFloat(x[1])[1]],absQ=x=>[0n,abs(x)],N=512,g=[],gp=[],edges=[2,9,23,30],steps=[1,2,2,1];
 function bump(j){if(j===0||j===N)return Z;const a=I(j/N),p=mul(a,sub(U,a));return exp(sub(I(4),div(U,p)));}
 for(let j=0;j<N;j++){const a=hull(I(j/N),I((j+1)/N)),p=mul(a,sub(U,a));g[j]=hull(bump(j),bump(j+1));gp[j]=p[0]===0n?I('1e-70'):div(mul(g[j],absQ(sub(U,scale(a,2)))),sq(p));}
 const mass=scale(g.reduce(add,Z),1,N);if(mass[0]<=0n)throw Error('uncovered mollifier');for(let j=0;j<N;j++){g[j]=div(g[j],mass);gp[j]=div(gp[j],mass);}
 const x=I('3.25001e-6');
 return caps.map((cs,side)=>{
 const ep=side?-1:1,root=add(E(cs[0].root),sym(I(cs[0].rootShift))),rref=E(cs[0].root),k0=add(E(cs[0].kap[0]),E(cs[0].deltaKap[0]));
 const em=[];for(let j=0;j<3;j++){const r=cs[160];em.push(add(E(r.kap[j]),E(r.deltaKap[j])));}
 const mu=em[0],l=div(em[1],scale(mu,2)),lt=sub(div(em[2],mu),scale(sq(l),2)),C2=mul(add(absQ(lt),sq(l)),div(sqrt(mu),[sqrt(mu)[0],sqrt(mu)[0]]));
 const dz=add(scale(absQ(l),2,5),scale(mul(t0,C2),4,35)),dmax=mul(t0,dz);
 const cube=sq(sq(sub(U,dmax)));if(cube[0]<=0n)throw Error('root Taylor radius');
 const tail=mul(div(scale(sqrt(t0),2),sqrt(mu)),add(add(scale(absQ(lt),1,2),scale(sq(l),1,4)),scale(add(scale(C2,8,35),div(scale(sq(dz),3),cube)),5,16)));
 let weighted=Z;let A=Z,cost=Z,negative=Z,positive=Z,oldAbs=Z,cnt=0,minq=ONE,maxqpp=0n,groups=Array.from({length:9},()=>Z);const NN=256;
 for(let j=0;j<NN;j++){const y=scale(t0,j,NN),b=scale(t0,j+1,NN),T=hull(y,b),mf=add(k0,mul(T,em[1]));
  A=add(A,scale(mul(sqrt(mf),sub(mul(b,sqrt(b)),mul(y,sqrt(y)))),2,3));}
 function run(a,b,depth){if(depth>35)throw Error('radial subdivisions');const dt=[b-a,b-a],t=[a,b],time=add(root,scale(t,ep)),af=toFloat(time);let raw;
 const cut=()=>{const m=(a+b)>>1n;run(a,m,depth+1);run(m,b,depth+1)};
 if(dt[1]>I('.00012')[1]||a<I('.03')[1]&&dt[1]*1600n>a)return cut();
 try{raw=read(af[0],af[1]);}catch(e){return cut();}
 let q=neg(add(E(raw.k),mul(sym(eta),E(raw.eta[1])))),qp=scale(add(E(raw.kp),mul(sym(eta),E(raw.eta[2]))),-ep),qpp=neg(add(E(raw.kpp),mul(sym(eta),E(raw.eta[3]))));
 if(side){const targ=scale(sub(rref,time),2048);if(targ[1]>=2n*ONE&&targ[0]<=31n*ONE){q=add(q,sym(x));let g1=Z,g2=Z;
 for(let i=0;i<4;i++){let y=sub(targ,I(edges[i]));if(y[1]<0n||y[0]>ONE)continue;
  const L=Math.max(0,Math.min(N-1,Math.floor(toFloat(y)[0]*N)-1)),U0=Math.min(N-1,Math.max(0,Math.ceil(toFloat(y)[1]*N)+1));
  if(U0-L>5)return cut();let m=0n,p=0n;for(let j=L;j<=U0;j++){m=max(m,abs(g[j]));p=max(p,abs(gp[j]));}
  g1=add(g1,scale([0n,m],steps[i]*2048));g2=add(g2,scale([0n,p],steps[i]*2048**2));}
  qp=add(qp,sym(mul(x,g1)));qpp=add(qpp,sym(mul(x,g2)));}}
 if(q[0]<=0n||q[1]*100n>q[0]*104n)return cut();
 if(!(side&&a<I('.0153')[1]&&b>I('.00097')[0])&&dt[1]>I('0.00000015')[1]&&qpp[1]-qpp[0]>max(I(15)[0],abs(qpp)/20n))return cut();
 const z=sqrt(q),Abox=hull(A,add(A,mul(dt,z))),inv=div(U,q);
 const differenti=add(scale(mul(qpp,inv),-1,4),scale(sq(mul(qp,inv)),5,16)),geo=scale(div(q,sq(Abox)),5,36),rawdiff=sub(differenti,geo),fee=div(mul(dt,absQ(rawdiff)),z);
 if(graphWeight)weighted=add(weighted,div(fee,sqrt(z)));cost=add(cost,fee);positive=add(positive,div(mul(dt,[0n,max(0n,rawdiff[1])]),z));negative=add(negative,div(mul(dt,[0n,max(0n,-rawdiff[0])]),z));
 oldAbs=add(oldAbs,div(mul(dt,add(absQ(differenti),geo)),z));let group=b<I('.002')[0]?0:b<I('.016')[0]?1:b<I('.02093')[0]?2:b<I('.025')[0]?3:b<I('.030')[0]?4:b<I('.04')[0]?5:b<I('.05')[0]?6:b<I('.3')[0]?7:8;groups[group]=add(groups[group],fee);
 A=add(A,mul(dt,z));cnt++;minq=min(minq,q[0]);maxqpp=max(maxqpp,abs(qpp));}
 run(t0[0],stop[1],0);return {side,...(graphWeight?{exteriorGraphMass:toFloat(weighted)[1]}:{}),leaves:cnt,germ:toFloat(tail)[1],exterior:toFloat(cost)[1],positive:toFloat(positive)[1],negative:toFloat(negative)[1],fullUpper:toFloat(add(tail,cost))[1],separate:toFloat(oldAbs)[1],groups:groups.map(v=>toFloat(v)[1]),action:toFloat(A),minQ:toFloat([minq,minq])[0],maxQpp:toFloat([maxqpp,maxqpp])[1]};
 });}

const read=n=>JSON.parse(readFileSync(new URL(n,import.meta.url),'utf8'));
const data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),old=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
console.log(JSON.stringify(pricePureRadial(data,old,process.argv.includes('--graph-weight'))));
