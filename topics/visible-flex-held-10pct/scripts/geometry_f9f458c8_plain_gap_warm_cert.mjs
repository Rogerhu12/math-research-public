// Uniform material two-jet comparison for the accepted wide core and its plain finite projection.
// The directed elementary operations and the Machin bracket follow the existing R109 certificate.
function certifyPlainWarm(seed, plain, n) {
  if (n%2 || n<512 || n>131072) throw Error("Need an even normal grid from 512 to 131072");
  if (seed.seed_normal_support_coefficients.length!==48 || plain.length!==48)
    throw Error('Both complete physical M48 vectors are required');
  const f64=new Float64Array(1), u64=new BigUint64Array(f64.buffer);
  const next=(x,dir)=>{
    if(!Number.isFinite(x)) throw Error("non-finite endpoint");
    if(x===0) return dir*Number.MIN_VALUE;
    f64[0]=x;
    u64[0]+=(dir===Math.sign(x)?1n:-1n);
    return f64[0];
  };
  const lo=x=>next(x,-1), hi=x=>next(x,1);
  const C=x=>[x,x], add=(a,b)=>[lo(a[0]+b[0]),hi(a[1]+b[1])];
  const neg=a=>[-a[1],-a[0]], sub=(a,b)=>add(a,neg(b));
  const mul=(a,b)=>{const v0=a[0]*b[0],v1=a[0]*b[1],v2=a[1]*b[0],v3=a[1]*b[1];
    return [lo(Math.min(v0,v1,v2,v3)),hi(Math.max(v0,v1,v2,v3))];};
  const scale=(a,b)=>mul(a,C(b)), div=(a,b)=>{
    if(!(b[0]>0)) throw Error("positive denominator required");
    return mul(a,[lo(1/b[1]),hi(1/b[0])]);};
  const ratio=(a,b)=>div(C(a),C(b)), span=(a,b)=>[a[0],b[1]];
  const absmax=a=>Math.max(Math.abs(a[0]),Math.abs(a[1]));
  const PI=[3.141592653589793,3.141592653589794];
  // The machine literals in PI straddle pi. Verify that fact by Machin's
  // formula using rational BigInts (binary64 endpoints are exactly dyadic).
  function machinCheck() {
    const Q=1n<<110n;
    function atani(d) {
      let a=0n,b=0n,p=d,sign=1n;
      for(let j=0n;j<40n;j++){
        const den=(2n*j+1n)*p,t=Q/den;
        if(sign>0n){a+=t;b+=t+1n;}else{a-=t+1n;b-=t;}
        sign=-sign;p*=d*d;
      }
      return [a,b+Q/(81n*p)+1n];
    }
    const A=atani(5n),B=atani(239n);
    function dyadic(x){f64[0]=x;const v=u64[0],e=Number((v>>52n)&2047n)-1023-52;
      return ((1n<<52n)+(v&((1n<<52n)-1n)))<<(110n+BigInt(e));}
    if(!(dyadic(PI[0])<16n*A[0]-4n*B[1] && 16n*A[1]-4n*B[0]<dyadic(PI[1])))
      throw Error("Machin bracket failed");
  }
  machinCheck();
  const L=div(PI,C(3)), dx=div(L,C(n));
  function trig(z, sine) {
    // Sum through j=12; the signed next term encloses the alternating
    // tail since |z|<=pi+0.01 and all subsequent magnitudes decrease.
    const z2=mul(z,z);
    let term=sine?z:C(1),sum=term;
    for(let j=1;j<=13;j++){
      const d=sine?2*j*(2*j+1):2*j*(2*j-1);
      term=div(mul(term,z2),C(d));
      const signed=(j%2)?neg(term):term;
      if(j===13) return add(sum,[Math.min(0,signed[0]),Math.max(0,signed[1])]);
      sum=add(sum,signed);
    }
  }
  const quarter=[C(0)];
  for(let i=1;i<n/2;i++)quarter.push(trig(div(scale(PI,i),C(n)),true));
  quarter.push(C(1));
  function sinBin(i) {
    i=((i%(2*n))+2*n)%(2*n);
    if(i<=n/2) return quarter[i];
    if(i<=n) return quarter[n-i];
    if(i<=3*n/2) return neg(quarter[i-n]);
    return neg(quarter[2*n-i]);
  }

  const zero=C(0),one=C(1),lam=C(.256),S=C(.675),b=C(.3),k=C(.5);
  const symmetrise=a=>[-a[1],a[1]];
  const clamp01=a=>[Math.max(0,Math.min(1,a[0])),Math.max(0,Math.min(1,a[1]))];
  const sum=(rows)=>rows.reduce(add,zero);
  const mag=a=>C(absmax(a));
  const window=u=>{
    const t=clamp01(div(sub(u,S),b)), t2=mul(t,t),t4=mul(t2,t2);
    let H=C(70);
    for(const c of [-315,540,-420,126]) H=add(C(c),mul(t,H));
    return clamp01(mul(mul(t4,t),H));
  };
  function windowPrimitive(u) {
    const t=clamp01(div(sub(u,S),b)),t2=mul(t,t);
    let H=C(7);
    for(const c of [-35,67.5,-60,21]) H=add(C(c),mul(t,H));
    const surplus=sub(u,add(S,b));
    return add(mul(b,mul(mul(mul(t2,t2),t2),H)),
               [Math.max(0,surplus[0]),Math.max(0,surplus[1])]);
  }
  function geometryParameters(values) {
    const d=values.map((a,i)=>scale(C(a),(1-9*(i+1)**2)*(i%2===0?-1:1)));
    const primitive=d.map((a,i)=>div(a,C(3*(i+1))));
    const derivative=Array.from({length:4},(_,ell)=>sum(d.map((v,i)=>scale(mag(v),(3*(i+1))**ell))));
    return {d,primitive,derivative};
  }
  const old=geometryParameters(seed.seed_normal_support_coefficients),candidate=geometryParameters(plain);
  if (!old.derivative.every((v,i)=>v[1]<[.465,5.773,130,4401][i])
      || !candidate.derivative.every((v,i)=>v[1]<[.318,.977,3.304,40.4][i]))
    throw Error("The source-specific derivative guards fail");
  // On a clamped transition W is C4. Bernstein differences bound its first four
  // material derivatives by (9)_j max_i |Delta^j b_i| / b^j, b_i=1_{i>=5}.
  // Combining W(r(x))^(4) with the above guards gives strictly less than 1e7.
  const M4=C(1e7), dx2=mul(dx,dx);
  const simpsonRemainder=div(mul(mul(mul(M4,L),dx2),dx2),C(180));
  const nodes=[];
  for(let i=0;i<=n;i++){
    let u=scale(dx,i),r=one,rp=zero,rpp=zero;
    for(let j=1;j<=48;j++){
      const s=sinBin(i*j),c=sinBin(i*j+n/2),wc=mul(old.d[j-1],c);
      u=add(u,mul(old.primitive[j-1],s));
      r=add(r,wc);
      if(i%2===0){rp=sub(rp,scale(mul(old.d[j-1],s),3*j));rpp=sub(rpp,scale(wc,9*j*j));}
    }
    if(i===0)u=zero;
    if(i===n)u=L;
    nodes.push({u,r,rp,rpp,x:scale(dx,i),w:window(u)});
  }
  let total=zero;
  const prefixes=[zero];
  for(let i=2;i<=n;i+=2){
    total=add(total,div(mul(dx,add(add(nodes[i-2].w,scale(nodes[i-1].w,4)),nodes[i].w)),C(3)));
    prefixes.push(add(total,symmetrise(simpsonRemainder)));
  }
  const m=add(S,scale(b,.5));
  const beta=div(sub(sub(L,prefixes[n/2]),mul(k,m)),sub(L,m));
  if(!(beta[0]>0 && beta[1]<2))throw Error("Old scalar normalization out of range");
  // Certify arbitrary dyadic guesses with a nearest grid sine and a short Taylor
  // expansion of the exact remainder. Correctness is independent of the bin selected.
  function reducedTrig(phi,j,factor=3){
    const v=scale(C(phi),factor*j);
    const index=Math.round((factor*j*phi)*n/Math.PI);
    const z=sub(v,div(scale(PI,index),C(n)));
    if(absmax(z)>.01)throw Error("Trigonometric reduction is too wide");
    const z2=mul(z,z),z4=mul(z2,z2),ma=mag(z);
    const s=add(sub(z,div(mul(z,z2),C(6))),symmetrise(div(mul(ma,mag(z4)),C(120))));
    const c=add(sub(one,scale(z2,.5)),symmetrise(div(mag(z4),C(24))));
    const sb=sinBin(index),cb=sinBin(index+n/2);
    return [add(mul(sb,c),mul(cb,s)),sub(mul(cb,c),mul(sb,s))];
  }
  function evaluateCandidateAt(phi) {
    let arc=C(phi),rho=one,rp=zero,rpp=zero;
    for(let j=1;j<=48;j++) {
      const [ss,cc]=reducedTrig(phi,j);
      arc=add(arc,mul(candidate.primitive[j-1],ss));
      const wc=mul(candidate.d[j-1],cc);
      rho=add(rho,wc);rp=sub(rp,scale(mul(candidate.d[j-1],ss),3*j));rpp=sub(rpp,scale(wc,9*j*j));
    }
    return [arc,rho,rp,rpp];
  }
  function guessAngle(phi,u){
    for(let iter=0;iter<7;iter++){
      let a=phi,r=1;
      for(let j=1;j<=48;j++){
        const m=3*j,d=(1-m*m)*(j%2?-1:1)*plain[j-1];
        a+=d*Math.sin(m*phi)/m; r+=d*Math.cos(m*phi);
      }
      phi-=(a-u)/r;
    }
    return phi;
  }
  let nodeAngle=0,nodeK=0,maxInverseResidual=0;

  const signed=[];
  const broad=(v,r)=>add(v,symmetrise(r)),halfMat=scale(dx,1.465);
  function curveJets(r,p,pp){
    const ir=div(one,r),ir2=mul(ir,ir),ir3=mul(ir2,ir),ir4=mul(ir2,ir2);
    return {K:ir,K1:neg(mul(p,ir3)),
            K2:add(neg(mul(pp,ir4)),scale(mul(mul(p,p),mul(ir4,ir)),3))};
  }
  function windowJets(u) {
    const t=clamp01(div(sub(u,S),b)),v=mul(t,sub(one,t)),v2=mul(v,v);
    return [div(scale(mul(v2,v2),630),b),
            div(scale(mul(mul(v2,v),sub(one,scale(t,2))),2520),mul(b,b))];
  }
  let derivativeDifference=0,secondDerivativeDifference=0;

  for(let i=0;i<=n;i+=2) {
    const {u,r,rp,rpp,w,x}=nodes[i];
    const phi=add(add(mul(sub(one,lam),x),mul(lam,prefixes[i/2])),
      mul(lam,add(mul(k,u),mul(sub(beta,k),windowPrimitive(u)))));
    const seedPhi=guessAngle((phi[0]+phi[1])*.5,(u[0]+u[1])*.5);
    const [arc,rho,crp,crpp]=evaluateCandidateAt(seedPhi);
    const residual=mag(sub(arc,u));
    const dPhi=div(residual,sub(one,candidate.derivative[0]));
    const correctPhi=add(C(seedPhi),symmetrise(dPhi));
    const correctRho=add(rho,symmetrise(mul(dPhi,candidate.derivative[1])));
    const oldK=add(div(add(sub(one,lam),mul(lam,w)),r),
                   mul(lam,add(mul(k,sub(one,w)),mul(beta,w))));

    const [w1,w2]=windowJets(u);
    const oldNode=curveJets(r,rp,rpp), cn=curveJets(correctRho,
      broad(crp,mul(dPhi,candidate.derivative[2])),broad(crpp,mul(dPhi,candidate.derivative[3])));
    const mixed1=add(mul(oldNode.K1,add(sub(one,lam),mul(lam,w))),
      mul(lam,mul(w1,add(sub(oldNode.K,k),beta))));
    derivativeDifference=Math.max(derivativeDifference,absmax(sub(mixed1,cn.K1)));
    // Each x is within dx of a checked even node; its material label is
    // within halfMat and its plain normal is within halfMat/min(rho_plain).
    const candRadius=add(dPhi,div(halfMat,sub(one,candidate.derivative[0])));
    const oc=curveJets(broad(r,mul(dx,old.derivative[1])),
      broad(rp,mul(dx,old.derivative[2])),broad(rpp,mul(dx,old.derivative[3])));
    const cc=curveJets(broad(rho,mul(candRadius,candidate.derivative[1])),
      broad(crp,mul(candRadius,candidate.derivative[2])),
      broad(crpp,mul(candRadius,candidate.derivative[3])));
    const mixed2=add(mul(oc.K2,add(sub(one,lam),mul(lam,broad(w,scale(halfMat,31))))),
      mul(lam,add(scale(mul(broad(w1,scale(halfMat,801)),oc.K1),2),
                  mul(broad(w2,scale(halfMat,37400)),add(sub(oc.K,k),beta)))));
    secondDerivativeDifference=Math.max(secondDerivativeDifference,absmax(sub(mixed2,cc.K2)));

    nodeAngle=Math.max(nodeAngle,absmax(sub(phi,correctPhi)));
    nodeK=Math.max(nodeK,absmax(sub(oldK,div(one,correctRho))));

    const deltaPhi=sub(phi,correctPhi),md=mag(deltaPhi),md2=mul(md,md);
    const sDelta=add(deltaPhi,symmetrise(div(mul(md2,md),C(6))));
    const cMinus=[lo(-md2[1]/2),0];
    const [sGuess,cGuess]=reducedTrig(seedPhi,1,1);
    const sC=add(sGuess,symmetrise(dPhi)),cC=add(cGuess,symmetrise(dPhi));
    signed.push({u,tx:neg(add(mul(sC,cMinus),mul(cC,sDelta))),
      ty:sub(mul(cC,cMinus),mul(sC,sDelta))});

    maxInverseResidual=Math.max(maxInverseResidual,residual[1]);
  }
  // The absolute second material derivative of the curvature difference is <6500.
  // For a normal density R the base derivatives are -R'/R^3 and
  // -R''/R^4+3(R')^2/R^5. The old curvature mixture adds its two window terms.
  const materialCell=scale(dx,2*1.465);
  const curvature=add(C(nodeK),div(mul(mul(materialCell,materialCell),C(Math.min(6500,secondDerivativeDifference))),C(8)));
  const angle=add(C(nodeAngle),scale(mul(materialCell,curvature),.5));

  // Signed tangent-difference quadrature, in the two common reflection axes.
  // In every prefix the true vector integral differs from the endpoint
  // trapezoid by <= L * max(Delta u)^2 * uniform|T''_old-T''_plain| / 12.
  const second=add(curvature,div(angle,sub(one,candidate.derivative[0])));
  const k1=add(C(derivativeDifference),scale(mul(materialCell,C(Math.min(6500,secondDerivativeDifference))),.5));
  const tangentSecond=add(add(k1,scale(curvature,3.9)),scale(angle,5.3));
  const integrationError=div(mul(mul(mul(L,materialCell),materialCell),tangentSecond),C(12));
  const prefix=[[zero,zero]];
  for(let i=1;i<signed.length;i++) {
    const p=signed[i-1],q=signed[i],len=scale(sub(q.u,p.u),.5);
    const [cx,cy]=prefix[i-1];
    prefix.push([add(cx,mul(len,add(p.tx,q.tx))),add(cy,mul(len,add(p.ty,q.ty)))]);
  }
  const [ix,iy]=prefix[prefix.length-1].map(v=>add(v,symmetrise(integrationError)));
  // cot(pi/3)=1/sqrt(3); 3*5773^2 < 10000^2 < 3*5774^2.
  const c0=sub(mul(iy,[.57729,.57741]),ix);
  let nodePosition=0;
  for(const [x,y] of prefix) {
    const ux=add(c0,add(x,symmetrise(integrationError)));
    const uy=add(y,symmetrise(integrationError));
    const xx=mag(ux),yy=mag(uy),sq=add(mul(xx,xx),mul(yy,yy))[1];
    let bound=Math.sqrt(sq);
    while(mul(C(bound),C(bound))[0]<sq)bound=hi(bound);
    nodePosition=Math.max(nodePosition,bound);
  }
  const position=add(C(nodePosition),scale(mul(materialCell,angle),.5));
  return {normal_subintervals:n,common_material_panels:n/2,old_beta:beta,
    uniform_curvature_difference_first_derivative:k1[1],
    uniform_curvature_difference_second_derivative:Math.min(6500,secondDerivativeDifference),
    uniform_tangent_difference_second_derivative:tangentSecond[1],
    signed_position_integral_abs_error:integrationError[1],
    integral_remainder_abs:simpsonRemainder[1],verified_inverse_equation_residual:maxInverseResidual,
    node_normal_angle_difference:nodeAngle,node_curvature_difference:nodeK,
    uniform_material_curvature_difference:curvature[1],uniform_normal_angle_difference:angle[1],
    uniform_global_material_F_difference:position[1],uniform_global_material_Ft_difference:angle[1],
    uniform_global_material_Ftt_difference:second[1]};
}
import fs from "node:fs";
import {createHash} from "node:crypto";
const old=fs.readFileSync(new URL("geometry_f9f458c8_short_endpoint_seed.json",import.meta.url));
const warm=fs.readFileSync(new URL("../notes/2026-11-29-f9f458c8-math-plain-gap-warm.json",import.meta.url));
if(createHash("sha256").update(old).digest("hex")!=="bca71379843ea1bd2a93c6554078b4d962e2b49775ea0d19d2e1010b73cd1bd7")
  throw Error("Changed accepted wide physical input");
const warmBlob=createHash("sha1").update("blob "+warm.length+"\0").update(warm).digest("hex");
if(warmBlob!=="78dd5bcc3f51866f5e3628f92f61f9c267d9a791")throw Error("Changed plain warm source");
const seed=JSON.parse(old),plain=JSON.parse(warm).physical_normal_support_coefficients;
const rows=[8192,32768,65536].map(n=>certifyPlainWarm(seed,plain,n));
console.log(JSON.stringify({source_run_sha256:seed.source_run_sha256,plain_anchor_blob:warmBlob,
  scope:"Uniform same-material two-jet of the two exact cores; native GL and full prefix are separate.",
  rows},null,2));
