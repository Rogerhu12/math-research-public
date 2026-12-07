// Current R556 field. The complete positive cap, actual metric roots and all intermediate modes are retained.
function airyPolynomial(x,U){
 const lo=(a,b)=>a*b/U,x3=lo(lo(x,x),x);let term=U,sum=U;
 for(let k=1n;k<=38n;k++){term=lo(term,x3)/(3n*k*(3n*k-2n));sum+=term;}
 return sum;
}
function airyBoxes(X,a,U){
 const ceil=(v,d)=>(v+d-1n)/d,lo=(p,q)=>p*q/U,up=(p,q)=>ceil(p*q,U),div=(p,q)=>ceil(p*U,q),
 S=airyPolynomial(X,U),H=airyPolynomial(X/2n,U),x2=up(X,X),x4=up(x2,x2),p=S-U,h=H-U;
 if(h<=0n||p<=0n||X<U)throw Error('Airy threshold');
 return {E:div(div(X,lo(S,p)),a),G:div(div(X,lo(p,H)),a),
  halfE:div(div(X,lo(h,H)),a),fourth:div(x4,lo(p,p))};
}

function tailPrice(all,part,firstOrder){
 const U=1n<<128n,ceil=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ceil(a*b,U),div=(a,b)=>ceil(a*U,b),lo=(a,b)=>a*b/U;
 const cf=part.cmin,J=BigInt(firstOrder),s0=8n*J*J*U*U, a=part.L,L=all.L,al=all.alpha;
 const cube=(p)=>{let l=0n,r=2n*U;while(r**3n<=p)r*=2n;while(r-l>1n){const m=(l+r)/2n;if(m**3n<=p)l=m;else r=m;}return l;};
 // floor in Q128 units of (c s0)^(1/3), where s0 denotes 8 J^2.
 const lambda=cube(cf*s0),X=lo(a,lambda);
 if(X<U)return null;
 const box=airyBoxes(X,a,U),E=box.E,F=box.G,norm=9n*U/16n+mul(L,E),tail=mul(L+a,E)+mul(2n*a,F);
 const wa=z=>{const A=div(mul(z.ca,z.ca),al),D=div(mul(z.cd,z.cd),z.dmin);return A>D?A:D;};
 const price=3n*(mul(wa(part),norm)+mul(wa(all),tail)
 +div(mul(mul(L,L),mul(mul(part.qmax,part.qmax),norm)+mul(mul(mul(all.qmax,all.qmax),L-a),E)),2n*al)
 +div(mul(L,E),lo(al,lo(L-a,L-a))));
 const K=cube(cf*U*U), coef=div(price,K);return {L:a,cmin:cf,Ca:part.ca,Cd:part.cd,dmin:part.dmin,qmax:part.qmax,atLeast:X,rawCoefficient:coef,normalizedCoefficient:ceil(coef,4n)};
}
function priceFirstPolar(all,model,rates,root,liou,poisson,side,order,physical){
 const U=1n<<128n,ceil=(a,b)=>(a+b-1n)/b,up=(a,b)=>ceil(a*b,U),lo=(a,b)=>a*b/U,div=(a,b)=>ceil(a*U,b),max=(a,b)=>a>b?a:b,
  ratio=(p,q)=>ceil(p*U,q),cube=n=>{let l=0n,r=U;while(r**3n<=n)r*=2n;while(r-l>1n){const m=(r+l)/2n;if(m**3n<=n)l=m;else r=m;}return l;},
  em=x=>{let p=U,s=U;for(let i=1n;i<=100n;i++){p=lo(p,x)/i;s+=p;}return div(U,s);},
  vmax=z=>max(-BigInt(z[0]),BigInt(z[1]));
 const N=BigInt(order),nu2=8n*N*N,omega=cube(nu2*U**3n),n13=cube(N*U**3n)+1n,d=BigInt(model.cQ128),
  L=U/16n,a=BigInt(model.aQ128),lambda=cube(d*nu2*U*U),X=lo(a,lambda);
 if(X<U)return null;
 const A=root.a.map(vmax),D=root.d.map(vmax),mx=BigInt(liou.potential),v1=BigInt(liou.derivative),p=BigInt(liou.logSlope),
  mv=max(mx,mx+ceil(up(p,p),2n)),dV=v1+up(p,2n*mx+ceil(up(p,p),2n)),
  ang=v=>{const ratio2=9n*U+ceil(3n*U+mv,N*N);
   // sqrt(ratio2)<3.001 for N>=978 and both actual potentials.
   if(ratio2>lo(ratio(3001n,1000n),ratio(3001n,1000n)))throw Error('upper spectral guard');
   return div(4n*up(ratio2,v[2])+ceil(4n*up(ratio(3001n,1000n),v[3]),N)+ceil(v[4]+2n*up(v[1],dV),N*N),lo(ratio(899n,100n),ratio(899n,100n)));};
 const CA=ang(A),CD=ang(D),LD=D[2]+up(p,D[1]),angle=ceil(up(ratio(252n,1000n),CA+2n*CD),2n*N-1n)+ceil(LD,35n*N*N);
 const box=airyBoxes(X,a,U),E=box.E,G=box.G,N0=9n*U/16n+up(L,E),B=up(L+a,E)+2n*up(a,G);
 const ga=BigInt(rates.a[0]),gd=BigInt(rates.d[0]),amu=U-up(a,ga),dmu=U-up(a,gd);
 if(amu<=0n||dmu<=0n)throw Error('positive exponential majorant');
 const C2=ceil(max(div(BigInt(rates.a[1]),amu),div(BigInt(rates.d[1]),dmu)),2n),
   Cfar=max(BigInt(all.ca)+A[0],BigInt(all.cd)+D[0]),
   bmin=BigInt(physical.bmin[0]),
   qa=div(2n*div(BigInt(model.maxKQ128),amu),bmin)+BigInt(physical.tiny[1]),qL=BigInt(all.qmax);
 const raw=up(C2+qa,N0)+div(up(Cfar,B),a)+up(up(qL,L-a),E);
 const d13=cube(d*U*U),firstCoefficient=ceil(div(raw,d13),4n)+ceil(div(angle,omega)*N*n13,U)+BigInt(poisson.normalizedCoefficient);
 // If the exact scalar moment is also replaced by its Airy limit, retain
 // the actual A1-D1 angular mean-amplitude budget rather than the sum.
 const a2=lo(a,a),X2=up(X,X),X4=up(X2,X2),v1term=4n*box.halfE,
   v2term=div(up(BigInt(model.maxKQ128),box.fourth),lo(d,a2)),
   vir=div(v1term+v2term+div(up(BigInt(model.tkprimeMinusKOverTSquaredQ128),N0),d)+3n*div(B,a),5n*U);
 const diff=vmax(root.difference[0]);
 const asymCoefficient=firstCoefficient+ceil(div(up(diff,vir),d13),4n);
 return {order,nearDistance:a.toString(),angularCauchyRaw:angle.toString(),radialTaylorHalf:C2.toString(),
  exactScalarMomentCoefficient:firstCoefficient.toString(),limitingAiryCoefficient:asymCoefficient.toString()};
}

export function pricePrescribedNonlinearWholeForm(envelope,turns,collar){
 const Q=1n<<128n,ceil=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ceil(a*b,Q),div=(a,b)=>ceil(a*Q,b),max=(a,b)=>a>b?a:b,
 abs=z=>max(-BigInt(z[0]),BigInt(z[1])),dec=s=>{const[a,b='']=String(s).split('.');return ceil(BigInt(a+b)*Q,10n**BigInt(b.length));};
 if(turns.baseState!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||envelope.state!=='R556 actual root and nonlinear four-mode field over the strict box; frozen physical identity 27cddce / 86e3bde'||envelope.sides.length!==2||turns.roots.length!==2||collar.angleBoxes!==1024)throw Error('different physical input');
 const orders=[978,1120,1575,2048,4096,8192,16384,65536,262144,1048576,4194304,16777216],
  distances=[[1n,5000n],[1n,2500n],[1n,1000n],[3n,1000n],[3n,500n]],
  rounded=[
   [['.101','126','.116','123'],['.262','129','.251','125'],['.556','131','.534','127']],
   [['.400','27','.430','34'],['.453','110','.491','126'],['.480','110','.527','126']]
  ],rows=[],globals=[],gates=[];
 for(let side=0;side<2;side++){
  const e=envelope.sides[side],r=turns.roots[side],all=Object.fromEntries(Object.entries(e.whole).map(([k,v])=>[k,BigInt(v)])),
   parts=Object.entries(e.prefix).filter(([k])=>k!=='4096').map(([,p])=>Object.fromEntries(Object.entries(p).map(([k,v])=>[k,BigInt(v)])));
  for(let i=0;i<3;i++){const z=collar.sides[side][i],keys=['absArate','absAsecondOverA','absDrate','absDsecondOverD'];for(let k=0;k<4;k++)if(!(z[keys[k]]<Number(rounded[side][i][k])))throw Error('true collar rate gate');}
  gates.push({side,collarRates:rounded[side],newPotentialTinyUpper:Number(BigInt(e.form.tiny[1]))/2**128});
  if(BigInt(e.models[4].cQ128)<dec(side?'2.16':'19.17'))throw Error('new actual radial Airy lower slope');
  if(!(r.q0[1]<(side?.921:1.008)))throw Error('current density upper gate');
  const A0=abs(r.principalQ128.a[0]),D0=abs(r.principalQ128.d[0]),
   raw=3n*(mul(all.L,max(div(mul(all.ca,all.ca),all.alpha),div(mul(all.cd,all.cd),all.dmin)))
     +div(mul(mul(all.qmax,all.qmax),mul(mul(all.L,all.L),all.L)),2n*all.alpha)
     +div(Q,mul(all.alpha,all.L)))
     +ceil(max(all.ca+A0,all.cd+D0),2n)+mul(all.qmax,all.L);
  globals.push({side,...e.whole,rawAllOrderQ128:String(raw),rawAllOrderUpper:Number(raw)/2**128,finiteNormalizedUpper:Number(raw)/2**144});
  for(const N of orders){
   const poisson=parts.map(p=>tailPrice(all,p,N)).filter(Boolean).sort((a,b)=>a.rawCoefficient<b.rawCoefficient?-1:1)[0];
   if(!poisson)throw Error('no current actual complete Poisson tail');
   const models=e.models.map((m,i)=>({...m,aQ128:String(Q*distances[i][0]/distances[i][1])}));
   const opts=models.map((model,i)=>{
    const index=i<3?0:i-2,rr=rounded[side][index],
     rates={a:[String(dec(rr[0])),String(dec(rr[1]))],d:[String(dec(rr[2])),String(dec(rr[3]))]};
    return priceFirstPolar(all,model,rates,r.principalQ128,r.liouvilleQ128,poisson,side,N,e.form);
   }).filter(Boolean);
   if(!opts.length)throw Error('no current actual first-moment tail');
   const best=k=>opts.reduce((a,b)=>BigInt(a[k])<=BigInt(b[k])?a:b);
   rows.push({side,N,retained:best('exactScalarMomentCoefficient'),limit:best('limitingAiryCoefficient')});
  }
 }
 return {status:'Same actual R556 nonlinear radial zero and prescribed alpha: complete natural cap relative to its own true D0 and exact angular moment',state:turns.baseState,scaleBits:128,gates,rows,globals};
}
