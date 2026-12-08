import {I,U,Z,ONE,scale,add,sub,mul,div,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...x)=>x.map(I).reduce(add),P=(...x)=>x.map(I).reduce(mul),D=(x,y)=>div(I(x),I(y)),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1],lo=x=>toFloat(I(x))[0],sq=x=>P(x,x);
const lt=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('gate '+up(a)+' >= '+lo(b));};
const pi=I('3.141593'),delta=I('.000475'),tube=I('.000865');
const drift=I('.267336'),M=exp(drift),qmean=P('.919528',exp(I('.259'))),reserve=I('.000020');
const ps=I('1.723'),y0=I('.00076'),y1=I('.00084'),R0=I('.00384893'),m0=I('.89830158'),M0=I('1.14360110'),B0=I('1.671'),logg=I('.030308');
function old(y){
 const s=D(P(pi,exp(I('.0305')),y),P(4,R0)),ss=sq(s); // tan <= x/(1-x^2/2).
 const t=D(s,sub(U,D(ss,2))),t2=sq(t);
 const mn=D(sub(m0,P(B0,t2)),sub(U,P(D(m0,B0),t2)));
 const mx=D(A(M0,P(B0,t2)),A(U,P(D(M0,B0),t2)));
 return [mn,mx,P(B0,t)];
}
function bounds(y){
 const [mn,mx,im]=old(y);
 // log(sec + tan) = log(cot(pi*(1-y/tube)/4)), cot x < 1/x.
 const arg=P(D(P(2,logg),'3.141592'),log(D(4,P('3.141592',sub(U,D(y,tube))))));
 const lower=P(exp(P(-1,logg)),sub(P(mn,sub(U,D(sq(arg),2))),P(im,arg)));
 const upper=P(exp(logg),A(mx,P(im,arg))),imag=P(exp(logg),A(im,P(mx,arg)));
 return [lower,upper,imag,S(A(sq(upper),sq(imag)))];
}
const [l0,h0,i0,abs0]=bounds(y0);
const [real,upper,imPsi,wideNorm]=bounds(y1);
const primary=P(delta,M);
lt(primary,P(y0,l0)); lt(A(y0,reserve),y1);
const nearby=A(delta,P(M,reserve,wideNorm));
const last=P(M,nearby);
lt(last,P(y1,real));
const dmax=D(primary,l0),small=D(D(delta,M),h0);
const qInv=D(S('7.278'),P('.898','.457')),theta=D(P(qmean,last,qInv),3);
lt(theta,'.002'); lt(P(3,theta),'.006');
const argH=P(D(drift,'3.141592'),log(D(4,P('3.141592',sub(U,D(theta,'.002352'))))));
const rpos=P(D(exp(I('-.259')),P('.919528',sq(wideNorm))),sub(P(real,sub(U,D(sq(argH),2))),P(imPsi,argH)));
const rabs=D(exp(I('.259')),P('.919527',real));
lt('.101',rpos);lt(rabs,'2.94');
const J=P(qmean,rabs);
const tanH=D(argH,sub(U,D(sq(argH),2)));
const angleSlope=D(A(imPsi,P(upper,tanH)),sub(real,P(imPsi,tanH)));
const son=exp(P(D(P(S(5),pi),12),angleSlope));
const d=I('3e-7'),s=S(d);
const dates=[0,2,3,4];function prod(x,y){
 const z=[Z,Z,Z,Z];for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const k=dates[i]+dates[j],n=k===0?0:k===2?1:k===3?2:3;
  z[n]=A(z[n],P(x[i],y[j],...(k>4?Array(k-4).fill(s):[])));}return z;}
const sum=(...t)=>dates.map((_,i)=>A(...t.map(x=>x[i])));
const sc=(t,k)=>t.map(x=>P(x,k)),iv=(f,c)=>{
 const m=D(1,c),v=P(m,m),b=A(f[1],P(s,f[2]));
 return [m,P(v,f[1]),P(v,f[2]),P(m,A(P(f[3],m),P(v,b,A(b,P(d,f[3])))))];};
const hu=I(2700),dh=I('3.70e8'),ru=D(10,'.000009'),a0=P(6,6,10,ru),rt0=A(P(10,hu),P(s,a0));
const atu=P(6,A(P(50,10,ru),P(6,rt0,ru),P(6,10,D(rt0,'.000009'))));
const r=[I(10),P(10,hu),P(D(2,3),a0),A(D(A(P(10,dh),P(hu,rt0)),2),P(D(2,5),s,atu))],z=[6,50,0,2000].map(I),q=[22,36000,0,19].map(I);
const a=prod(z,r).map((t,i)=>P(t,[D(2,3),D(2,5),D(1,3),D(2,7)][i]));
const floorA='.085',floorR='.081';
const rz=iv(z,S(2)),ar=iv(a,floorA),rt=iv(r,floorR);
const q2=prod(q,q),q3=prod(rz,prod(rz,rz)),q5=prod(prod(rz,rz),q3);
const H=[hu,dh,Z,Z],hq=prod(H,q);
const tterm=[Z,A(36000,hq[0]),Z,A(38,hq[1],P(s,hq[2]),P(d,hq[3]))];
const main=prod(rt,sum(sc(prod(q2,q5),D(5,16)),sc(prod(tterm,q3),D(1,4)),[Z,Z,Z,P('3.43e8',rz[0])]));
const pst=prod(prod(r,z),sum(sc(prod(ar,ar),D(5,36)),[Z,Z,Z,P(100,d)]));
const remainder=A(main[3],pst[3]);

const c1=A(D(P(14,D(5,16),22,22),P(4,S(2))),P(60,sq(D('3.142',2)),D(D(5,36),sq(floorA))));
const c2=D(P(14,A(36000,P(hu,22))),P(8,S(2))),c3=D(P(14,'3.43e8'),S(2)),td=S(s);
lt(floorA,P(D(2,3),S(2),'.101'));lt(floorR,'.101');lt(D(1,floorR),14);
const rootMass=D(P(J,2,A(P(4,remainder,td),D(P(D(4,7),c1),P(d,s,td)),D(P(D(4,3),c2),P(s,td)),P(4,c3,S(S('.0008001'))))),S(S(2)));

const extq=I(625); // R617 exterior real metric: q^{-1/4}<5.
const tscalar=P(J,'1.561',D(1,'.101'),S(extq),
 A(P(D(5,16),30,30,sq(extq)),P(D(1,4),A(36000,P(2700,30)),extq),'3.43e8'));
const pole=P(J,'1.561',rabs,S('.93'),D(5,36),sq(D(pi,P(2,'.101',D(2,3),S(2),'.00079999',S('.00079999')))));
const v3=P(exp(P(354,'.006')),'.4700'),zmin=S(P('.0017','3e-7'));
// The full h''' outside both launch discs is time-integrable; this includes the punctured .0008 collars.
const accel=P(J,D(P(2.25,v3),P('.64','.99','.99','.101',zmin,S(zmin))));
const extMass=A(P(5,A(tscalar,pole)),accel);
const prime=D(P(4,sq(son)),S(P(sub(U,exp(P(-2,small))),sub(U,exp(P(-2,dmax))))));
const pref=P(prime,A(extMass,rootMass));

const tau=I('.0003'),oldRoot=I('.0008'),invD=sq(I('1.370091')),gradA=I(1620),hRate=I(19500);
// Material a_x = 3/(qmean r); use the signed northern mean bounds.
lt(D(P(6,gradA,'1.370091'),P('.919527',exp(I('-.259')))),hRate);
const exterior=P(invD,A('8086400000',P(2,36409),P(hRate,42227)));
function poleTV(mu){const a=P(D(2,3),S(mu),I('.00029999'),S('.00029999'));return D(P(D(5,36),P('1.571','1.571','1.571'),'1.230'),P(sq(a),D(1,P(invD,'1.370091'))));}
const tex=A(exterior,poleTV('20.35'),poleTV('2.1964'));
const N=I(305),dtR=P(2,'1.60',D(5,36),A(D(P(D(4,3),200100),P('.653','.653','.653')),D(P(12,65,65),sq(sq(I('.653'))))));
const oldBody=I('30.578296'),oldFace=I('21.937659'),cs=D(oldBody,P(2,S(oldRoot))),cl=D(P('1.5',oldFace),P(oldRoot,S(oldRoot)));
const cw=D(P('1.166','1.00001',D(5,54)),'.49'),smooth=I('.005');
function firstR(J,t){
 const ll=log(D(tau,t));let variation=tex;for(const [mu,m1,DB] of [['20.35','115.62',709],['2.1964','47.861',178]]){
  const w=D(invD,mu);variation=A(variation,D(P(w,N),t),I('1e6'),P(w,A(D(A(P(D(5,16),1910),P(N,A(1,D(P(tau,m1),mu)))),t),P(A(20000,DB,P(N,20001)),ll))),P(dtR,ll),P(2000,tau));
 }
 const omit=P(D(2,3),A(sq(I('1.21583')),sq(I('1.166'))),A(P(oldBody,S(D(t,oldRoot))),P(oldFace,D(t,oldRoot),S(D(t,oldRoot)))));
 const wave=A(P(D(cw,J),A(D(cs,t),P(cl,ll))),P(2762,A(D(10,sq(J)),D(cw,P(J,tau,S(tau))))));
 return A(omit,P(D(2,3),A('1.21583','1.166'),wave),D(variation,P(18,S('.30'),J)),D('6.961e13',J),smooth);
}

const X=P('1.21582','1.21582',2762),Y=P('1.21582',14090);
const cuts=(j,k)=>{const F=exp(D(sub(P('.000749447',k),P('.000299227',j)),8));
 let e=I('5.13e20');for(let i=0;i<8;i++)e=mul(e,F);
 const r=D(1,P(3,k)),v=A('6.922',D(54000,k)),gp=v[1]<I('19.349')[1]?v:I('19.349');
 return [A(D(P(r,X,X),2),P(X,e)),A(P(r,X),e),A(P('96.086',Y,e),D(P(gp,Y,Y),P(2,k)))];};
const min=(x,y)=>x[1]<y[1]?x:y;
function repeat(a,b){return P(D(2,3),'1.000003',A(min(a[0],b[0]),min(P(a[1],b[2]),P(b[1],a[2]))));}
export function schur(j,k,T,hpower,edges=cuts,firstX=X){
 const H=I(2n**BigInt(hpower)),L=I(j),s=I('17.1'),B=I(27),beta=I('2.23'),K=I('150000000'),e=I(19),em=I('.508'),eh=I('.002436'),eps=I('1e-8');
 const glo=edges(j,k),ghi=edges(H,D(H,8)),goo=repeat(glo,glo),ghe=repeat(ghi,glo),gee=repeat(ghi,ghi);
 const Vo=A(6000,P(3,goo)),Ve=A(6000,P(3,ghe));
 const p=(eA,eB,vA,vB,one)=>A(D(P('.817',one?P(eA,vB):A(P(eA,vB),P(eB,vA))),L),D(P(eA,eB,A(1,D(Vo,L))),L));
 const fo=A(P(D(2,3),'1.000003',firstX),P(2,A(s,beta)),B);
 const fe=firstR(H,I('8e-11')),fc=firstR(D(H,8),I('2e-10'));
 const Coo=A(fo,goo,P('1.155',e),p(e,e,Vo,Vo,true)),Coe=A(fc,eps,ghe,P('1.155',em),p(e,em,Vo,Ve,false));
 const Cee=A(fe,gee,P(eh,A(D(1,S(3)),D(P(pi,A(T,'.708')),H))),p(em,em,Ve,Ve,true));
 const f=(x)=>A(D(A(P(s,x),P(A(s,beta),B),P(2,s,beta)),sub(L,s)),D(P(2,beta,beta,beta),P(3,L,L)),eps);
 const ho=f(A(Coo,Coe)),he=f(A(Coe,Cee));
 const t=D(P('3.141592',T),L),d=P(2,L,sub(t,D(P(t,t,t),6)));
 const dk=D(1,A(P(6,S(3),K),'846.5')),Dstar=P(4,sub(P(sub(H,K),sub(dk,D(A(T,'.708'),H))),I('.708')));
 lt(P(2,D(A(T,'.708'),H)),dk);
 const r=D(A(B,Coo,ho),d),v0=A(D(B,S(Dstar)),D(A(Coe,ho),S(d))),v1=A(D(B,S(Dstar)),D(A(Coe,he),S(d))),ir=D(1,sub(U,r)),m=sub(I('.5714555'),A(Cee,he,P(v0,v1,ir)));
 if(r[1]>=U[0]||m[0]<=0n) return [j,T,up(goo),up(r),lo(m),null];
 const norm=A(D(ir,d),D(P(A(1,D(P(v0,ir),S(d))),A(1,D(P(v1,ir),S(d)))),m));
 return [j,T,up(goo),up(r),lo(m),up(norm)];}
export {cuts as originalEdges,firstR,repeat};
export let enumerateDyadic;
{const abs=x=>x<0n?-x:x,ceil=(a,b)=>(a+b-1n)/b,mod=(a,q)=>(a%q+q)%q;
const a=add(U,div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693)));
function convergent(M){let b=(a[0]+a[1])/2n,c=ONE,p0=0n,q0=1n,p1=1n,q1=0n;
 for(;;){const k=b/c, p=k*p1+p0,q=k*q1+q0;if(q>M)return [p1,q1];[p0,p1,q0,q1]=[p1,p,q1,q];[b,c]=[c,b%c];}}
function inverse(p,q){let b=p,c=q,s=1n,t=0n;while(c){const k=b/c;[b,c,s,t]=[c,b-k*c,t,s-k*t];}if(b!==1n)throw Error('not coprime');return mod(s,q);}
function count(M,N,T,emit){const [p,q]=convergent(M),inv=inverse(p,q),B=I('.708')[1],diff=(a[0]*q-p*ONE),dif2=(a[1]*q-p*ONE),er=abs(diff)>abs(dif2)?abs(diff):abs(dif2);
 const W=ceil(2n*q*(BigInt(T)*ONE+B)+2n*N*M*er,M*ONE)+1n;
 let n=0;const bl=I('.69447969872')[0],bh=I('.70523388664')[1],tt=BigInt(T)*ONE;
 for(let r=-W;r<=W;r++){if((q+r)%2n)continue;
  let j=mod((q+r)/2n*inv,q);if(j<M)j+=ceil(M-j,q)*q;
  for(;j<N;j+=q){const k=(2n*p*j-r)/q;if(k%2n!==1n)throw Error('parity');
   const lo=(2n*j*a[0]-k*ONE)*j+2n*bl,hi=(2n*j*a[1]-k*ONE)*j+2n*bh;
   if(lo<=2n*tt&&hi>=-2n*tt){n++; if(emit)emit(j); }}}
 return n;}


enumerateDyadic=count;
const isEntry=typeof process!=='undefined'&&process.argv[1]?.endsWith('R617-effective-matching.mjs');
// The sparse part of the finite border, in ascending decimal magnitude, one per line.
// Node invocation: node THIS.mjs --emit 229376 1150 48 229376 281474976710656
// Last two integers select a half-open shard; the canonical dyadic sieve is unchanged.
if(isEntry&&process.argv[2]==='--emit'){
 const [start,T,power,from,to]=process.argv.slice(3).map(BigInt);
 if(!(0n<start&&start<=from&&from<=to&&to<=2n**power))throw Error('invalid finite-border shard');
 let m=start,n=1n;while(n<=m)n*=2n;
 for(;m<to;m=n,n*=2n){if(n<=from)continue;const rows=[];
  count(m,n,T,j=>{if(j>=from&&j<to)rows.push(j);});rows.sort((a,b)=>a<b?-1:a>b?1:0);
  for(const j of rows)process.stdout.write(j.toString()+'\n');}
}else if(isEntry){const table=[];for(const [j,k,T,h] of [[220000,17300,1500,48],[229376,20300,1150,48],[235000,22500,1020,48],[240000,24200,920,48],[246000,26300,830,48],[262144,32200,730,48],[240000,24200,920,49],[240000,24200,920,50]]){
 let M=BigInt(j),N=1n;while(N<=M)N*=2n;let ex=0;while(M<2n**BigInt(h)){ex+=count(M,N,T);M=N;N*=2n;}table.push([...schur(j,k,T,h),h,ex,j+ex]);
}
console.log(JSON.stringify(table));}}