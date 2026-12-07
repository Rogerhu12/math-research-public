// Positive rational majorants for the normalized R536 nonlinear Dirichlet panels.
const U=10n**36n;
const ceil=(x,y)=>(x+y-1n)/y;
function q(x){
 const [a,ep='0']=String(x).toLowerCase().split('e'),[b,c='']=a.split('.');
 const n=BigInt(b+c),e=Number(ep)-c.length;
 return e>=0?n*10n**BigInt(e)*U:ceil(n*U,10n**BigInt(-e));
}
const add=(...x)=>x.reduce((a,b)=>a+b,0n),mul=(...x)=>x.reduce((a,b)=>ceil(a*b,U),U),
 div=(a,b)=>ceil(a*U,b),sq=x=>mul(x,x),max=(...xs)=>xs.reduce((a,b)=>a>b?a:b),
 show=(x,n=24)=>{const s=10n**BigInt(n),y=ceil(x*s,U);return String(y/s)+'.'+String(y%s).padStart(n,'0');};
export function priceModerate(m,contained=false,config={}){
const h=div(U,q(1449)),phi=q(m===3?'2.646':'3.874'), n=q(3*m),eu=q('1.0014'),u=q('1.002'),w=q('1.724'),w2=q('2.973');
const fBare=q('4.017e-8'), wmin=q('1.5816'), fN=q(config.projected ?? (m===3?'2.748e-8':'4.329e-8'));
const total=config.sum === undefined ? add(q(m===3?'4.752e-7':'7.737e-7'),q(m===3?'4.515e-6':'7.439e-6')) : q(config.sum),d=div(q(7),q(2048)),d0=sq(d),gam=mul(total,d0),gp=mul(total,d),ggp=div(gp,wmin),gpp=div(total,sq(wmin)),exp=mul(q('2.00002'),gam);
const ym=q('2.85e-12'),pm=q('2.048e-11'),am=q('2.437e-12'),hsm=q('1.006e-9'),aa=q('2.319474'),ab=q('.788363'),ac=q('3.131725');
const vz=add(ym,mul(gam,aa)),pp=add(pm,mul(ggp,aa)),ap=add(am,div(mul(gam,ab),wmin));
const P=q('1.512'),A=q('.513'),pc=add(P,pp),ac0=add(A,ap);
const hss=add(hsm,div(mul(add(total,gp),aa),sq(wmin)),mul(ggp,pc),exp);
const hst=add(hsm,div(mul(add(gam,gp),ab),sq(wmin)),mul(ggp,ac0));
const htt=add(hsm,div(add(mul(gam,ac),mul(gp,aa)),sq(wmin)),mul(ggp,pc),exp);
const X0=q('.038912'),C0=q('1.095497'),M0=q('.177081'),K0=q('2.477'),V0=q('1.550698');
const dw=add(mul(q(2),vz),mul(add(U,exp),add(mul(q(2),P,pp),mul(q(2),A,ap),sq(pp),sq(ap))),mul(exp,q('2.55')));
const dc=add(mul(exp,C0),mul(add(U,exp),htt)), dM=add(mul(exp,M0),mul(add(U,exp),hst)),dX=add(mul(exp,X0),mul(add(U,exp),hss));
const dJ=mul(q('4.78'),dw),dD=add(mul(q(2),dc),mul(C0,dJ));
const fb=add(q('1.885e-9'),mul(C0,hss),mul(X0,htt),mul(q(2),M0,hst),mul(hss,htt),sq(hst),mul(K0,add(dw,mul(exp,q('5')))),mul(gpp,q('4.4251')));
const Fall=mul(q('1.00001'),fb);
if(dD>q('.0000324')||Fall>q('.000040')||dw>q('4e-7')||dX>q('.000009')||dc>q('.0000001')||dM>q('.00000004'))throw Error([dD,Fall,dw,dX,dc,dM].map(x=>show(x)).join('/'));
const denom=q(contained?'.38682':'.10050'),start=contained?div(fN,denom):max(div(fN,q('.38682')),div(fBare,denom)), val=div(mul(eu,sq(h)),q(8)),slope=div(mul(eu,h),q(2));
const tangent=mul(n,val),p1=mul(w,slope),p2=mul(w,tangent),v0=mul(w2,val);
const ys=mul(u,slope),yc=add(mul(sq(n),val),ys),ymix=add(mul(n,slope),mul(u,tangent));
const scale=q('.000002'),P1=q('1.513'),A1=q('.514'),K1=q('2.478'),C=q('7.526'),X=q('8.153'),M=q('1.142'),J=q(2);
const wlin=mul(q(2),add(v0,mul(P1,p1),mul(A1,p2))),wq=add(sq(p1),sq(p2));
const Lw=mul(phi,add(wlin,mul(q(2),phi,scale,wq))),LJ=mul(q('4.78'),Lw);
const L0=add(mul(X,yc),mul(q(2),M,ymix),mul(C,ys),mul(K1,wlin)),Q0=mul(phi,add(mul(ys,yc),sq(ymix),mul(K1,wq)));
const LE=add(L0,mul(q(2),scale,Q0)),emax=add(Fall,mul(scale,add(L0,mul(scale,Q0))));
const LA=add(mul(C,LJ),mul(phi,yc,add(J,mul(scale,LJ))));
const contract=div(add(mul(LJ,emax),mul(J,LE),mul(q(2),scale,LA)),denom);
if(mul(Lw,scale)>q('.0001')||contract>=U||start+mul(contract,scale)>=scale)throw Error('fixed point ball');
const radius=div(start,U-contract);
return Object.fromEntries(Object.entries({m:q(m),union:q('.01708984375'),strongProjected:fN,unprojectedF:Fall,deltaD:dD,deltaW:dw,deltaC:dc,deltaM:dM,deltaX:dX,contract,radius,physicalHss:mul(phi,radius,add(U,ys)),mixed:mul(phi,radius,ymix),tt:mul(phi,radius,yc),slopeOverW2:mul(phi,radius,slope),valueOverW2:mul(phi,radius,val)}).map(([k,v])=>[k,show(v)]));
}

function root(a){let l=0n,r=a>U?a:U;while(l+1n<r){const m=(l+r)/2n;if(m*m>=a*U)r=m;else l=m}return r}
export function nodeTransfer(m,config={}){
 const r=priceModerate(m,false,config),n=q(3*m),phi=q(m===3?'2.646':'3.874'),R=config.smooth ? 0n : q(r.radius),h=div(U,q(1449)),trace=q('1.000008'),w2=q('2.973');
 const core=q('.01709'),edge=mul(q(2),h),shell=q(config.sum ?? (m===3?'4.991e-6':'8.213e-6')),n0=q(config.unprojected ?? (m===3?'1.071e-7':'1.719e-7'));
 const field0=q(m===3?'.000033612':'.000078393'),eta0=q(m===3?'.000088530':'.000160706'),kw=q('3.5e-7'),old=q(m===3?'4678.08':'3086.18');
 function region(coreCell){
  const L=coreCell?core:edge,Sn=coreCell?q('1.1490'):q('.6313'),j=coreCell?q('.813'):q(2),jl=coreCell?q('1.066'):q('4.78');
  const D=coreCell?q('.892'):q('3.17'),S=coreCell?q('.145'):q('.777'),G=coreCell?q('.033'):q(20),X=coreCell?q('.039'):q('8.155'),C=coreCell?q('1.096'):q('7.527'),M=coreCell?q('.178'):q('1.143');
  const w=q('1.724'),pc=coreCell?q('2.095'):mul(w,q('1.514')),ac=coreCell?q('.179'):mul(w,q('.514')),v=q('2.213'),kk=q('2.478');
  const yy=config.smooth ? 0n : q(r.valueOverW2),yP=config.smooth ? 0n : q(r.slopeOverW2),d0=mul(w2,yy),dp=mul(w2,yP),da=mul(w2,n,yy);
  const dw=mul(q(2),add(d0,mul(q('1.515'),w,yP),mul(q('.515'),w,n,yy))),dJ=mul(jl,dw);
  const hy=config.smooth ? 0n : q(r.physicalHss),hm=config.smooth ? 0n : q(r.mixed),hc=config.smooth ? 0n : q(r.tt);
  const dfy=add(mul(D,hy),mul(G,hc),mul(q(2),S,hm),mul(j,add(mul(hy,hc),sq(hm),mul(kk,dw))),mul(q('.00004'),dJ));
  let dt=dw,dc=hc,dm=hm,dx=hy,N=dfy,vv=d0,dpraw=dp,daraw=da,ge=0n;
  if(coreCell){
   dt=add(dt,q(r.deltaW));dc=add(dc,q(r.deltaC));dm=add(dm,q(r.deltaM));dx=add(dx,q(r.deltaX));N=add(N,n0,q('4.0271e-8'));
   const shape=div(q(7),q(2048)),gam=mul(shell,sq(shape)),gp=mul(shell,shape);ge=mul(q('2.00002'),gam);
   vv=add(vv,mul(gam,q('2.32')),q('6e-12'));dpraw=add(dpraw,mul(gp,q('2.32')),q('8e-11'));daraw=add(daraw,mul(gam,q('.789')),q('9e-12'));
  }
  const DJ=mul(jl,dt),DD=add(mul(j,dc),mul(C,DJ)),DS=add(mul(j,dm),mul(M,DJ)),DG=add(mul(j,dx),mul(X,DJ));
  const V=add(mul(q(2),add(mul(q('9.55'),DJ),coreCell?mul(j,shell):0n)),mul(q(3),w2,add(div(N,Sn),mul(q('.000001'),add(div(ge,Sn),div(dt,sq(Sn)))))));
  const field=add(DD,mul(q(2),DS,trace,root(mul(n,L))),mul(DG,n,sq(trace),L),mul(V,sq(trace),L));
  // End midpoint weights of nodes belonging to the positive-measure support pay at most L+2h.
  const nodalL=add(L,mul(q(2),h)),jump=mul(phi,R,q('1.0014'),nodalL,sq(trace),add(mul(j,n),div(mul(q(3),w2,D),Sn)));
  const dK=coreCell?add(mul(ge,kk),div(shell,q('2.50'))):0n;
  const Dg=add(mul(DD,pc),mul(D,dpraw),mul(DS,ac),mul(S,daraw));
  const dg=mul(q(2),add(DG,DD,mul(q(2),add(mul(kk,add(mul(j,vv),mul(v,DJ))),mul(j,v,dK)))));
  const oxy=add(q(2),div(mul(q(3),q('2.56')),Sn));
  const eN=add(mul(N,oxy),mul(q('.000001'),q(3),add(div(add(mul(q(2),vv),dt),Sn),div(mul(q('2.56'),dt),sq(Sn)))));
  const metricG=mul(w2,add(dg,eN,mul(ge,q(150))));
  const c1=q('22.87'),g=q('1.234');const eta=div(add(mul(root(L),c1,div(dt,mul(q(2),Sn,root(Sn)-1n))),mul(L,trace,add(mul(c1,Dg),mul(g,metricG))),mul(g,q('49.1'),q('1.0014'),R,w2,nodalL,trace)),q(16));
  return {field,jump,eta,N,DD,DS,DG,V};
 }
 const inner=region(true),halo=region(false);
 const a=add(field0,inner.field,inner.jump,halo.field,halo.jump),b=add(eta0,inner.eta,halo.eta);const full=root(add(sq(a),sq(b),sq(kw)));
 const factor=mul(old,full);if(factor>=U)throw Error([a,b,factor].map(x=>show(x)).join('/'));
 const inverse=div(old,U-factor);
 if(config.smooth)return Object.fromEntries(Object.entries({field:a,metric:b,kw,relative:factor,fullInverse:inverse}).map(([k,v])=>[k,show(v)]));
 const interp=add(U,div(mul(root(add(U,sq(n))),h),q('3.14')));
 const trueCore=q(config.projected ?? (m===3?'2.748e-8':'4.329e-8')), strongBase=q('4.017e-8'), weakBase=q(m===3?'1.1874e-10':'1.9299e-10');
 const outsideY=q(m===3?'3.547e-11':'3.542e-11'), z0=div(h,q('3.14')), hz=root(add(U,mul(add(U,sq(n)),sq(z0))));
 const Ys=div(mul(z0,q('2.973'),root(add(mul(core,sq(trueCore)),mul(edge,sq(strongBase))))),q(m===3?'.096':'.092')),Y=root(add(sq(outsideY),sq(Ys)));
 const rhs=mul(interp,add(weakBase,q('1e-15'),mul(q('.036'),Y))),response=mul(inverse,interp,rhs);
 const row={m:q(m),signedInterface:rhs,rhsStep:response,outerY:Ys,Y:Y,field:a,metric:b,relative:factor,fullInverse:inverse,nodeInverse:mul(inverse,sq(interp)),incore:inner.field,inhalo:halo.field,seamcore:inner.jump,seamhalo:halo.jump};
 return Object.fromEntries(Object.entries(row).map(([k,v])=>[k,show(v)]));
}
export const receipt={input:'R540 dual moderate shell, full raw primitive rows',panels:[priceModerate(3),priceModerate(7)],containedShellPanels:[priceModerate(3,true),priceModerate(7,true)],nodes:[nodeTransfer(3),nodeTransfer(7)]};

if (import.meta.url===new URL(process.argv[1],'file:').href) console.log(JSON.stringify(receipt,null,2));
