// R169. Recompute the complete two-channel projector on q=157, m=13.
const q=157,m=13,d=219;
const mod=(x,n=q)=>(x%n+n)%n;
const assert=(ok,msg)=>{if(!ok)throw Error(msg);};
function pow(a,n){let v=1;a=mod(a);for(;n;n=Math.floor(n/2),a=mod(a*a)) if(n%2)v=mod(v*a);return v;}
const inv=a=>{assert(mod(a)!==0,'nonzero denominator');return pow(a,q-2);};
const leg=a=>{const x=pow(a,(q-1)/2);return x===q-1?-1:x;};
const el=Array.from({length:q},(_,i)=>i),I=el.find(x=>mod(x*x+1)===0),rho=el.find(x=>mod(x*x+3)===0);
const gen=el.find(x=>x>1&&new Set(el.slice(1).map((_,i)=>pow(x,i))).size===q-1);
const log=new Map(el.slice(1).map((_,i)=>[pow(gen,i),i%m]));
const J=x=>{const e=log.get(mod(x));assert(e!==undefined,'log on the unit group');return e;};
const E=(a,b=0)=>[mod(a),mod(b)],add=(x,y)=>E(x[0]+y[0],x[1]+y[1]),neg=x=>E(-x[0],-x[1]);
const sub=(x,y)=>add(x,neg(y)),conj=x=>E(x[0],-x[1]),mul=(x,y)=>E(x[0]*y[0]-d*x[1]*y[1],x[0]*y[1]+x[1]*y[0]);
const N=x=>mod(x[0]*x[0]+d*x[1]*x[1]),div=(x,y)=>mul(x,mul(conj(y),E(inv(N(y)))));
const det=(z,w)=>sub(mul(z[0],w[1]),mul(z[1],w[0]));
const mv=(M,z)=>[0,1].map(i=>add(mul(M[i][0],z[0]),mul(M[i][1],z[1])));
const adj=M=>[[M[1][1],neg(M[0][1])],[neg(M[1][0]),M[0][0]]];
const zero=M=>Array.from({length:M},()=>0);
const counts=Array.from({length:q},()=>zero(m)),closed=zero(q),open=zero(q);
for(let w=0;w<q;w++)for(let v=0;v<q;v++) {
  const k=N(E(w,v));if(!k)continue;
  if(v===0) {closed[k]++;continue;}
  // e_ns/v_r in the rational r-eigenbasis.
  const angle=mod(-v*v*inv(3*k)); counts[k][J(angle)]++;open[k]++;
}
const c0=zero(m),c2=zero(m);
for(let x=0;x<q;x++) {
  const y=mod(1-x);if(!y)continue;
  const n=mod(-J(-3*d)-J(y),m);c0[n]-=leg(x);c2[n]+=leg(x)*leg(y);
}
for(let k=1;k<q;k++) {
  const sign=leg(k);assert(closed[k]===1+sign,'two exact closed-orbit coefficients');
  assert(open[k]+closed[k]===q+1,'full unit orbit');
  const difference=counts[k].map((v,n)=>v-c0[n]-sign*c2[n]);
  assert(difference.every(x=>x===difference[0]),'all nontrivial characters by cyclic coefficient comparison');
  assert(open[k]===q-sign,'open augmentation');
}
// Original Hamilton matrices and the actual h frame.
const W=(M,z)=>det(z,mv(M,z)),root=E(0,1),t=div(root,E(rho));
const r=[[E(I),E(-1-I)],[E(1-I),E(-I)]],u=[[E(I),E(1)],[E(-1),E(-I)]];
const h=u.map((row,i)=>row.map((v,j)=>add(i===j?add(E(1),t):E(0),mul(E(-6),v))));
const dh=det([h[0][0],h[1][0]],[h[0][1],h[1][1]]);
assert(N(dh)===mod(21024),'global determinant norm');
const trueC=zero(m);
for(let l=0;l<=q;l++) {
  const z=l===q?[E(1),E(0)]:[E(l),E(1)];
  const hz=mv(h,z),hmz=mv(adj(h),z).map(x=>div(x,dh));
  const nor=v=>div(det(v,v.map(conj)),root);
  assert(N(nor(hz))!==0&&N(nor(hmz))!==0,'disjoint rational Baer lines');
  const eMinus=mod(-J(N(dh))+2*J(nor(hz)[0]),m);
  const ePlus=mod(J(N(dh))+2*J(nor(hmz)[0]),m);
  const expected=mod(J(-inv(438))+2*J(W(u,z)[0]),m);
  assert(eMinus===expected&&ePlus===expected,'both transported gauges');
  const wr=W(r,z)[0]; if(!wr)continue;
  trueC[mod(2*J(wr)-ePlus,m)]++;
}
const mean1=mod(trueC.reduce((v,x,j)=>v+x*j,0),m);
assert(mean1===mod(-4*J(2),m),'spherical-sum derivative');
const sums=zero(m);
for(const x of el){const y=mod(1-x);if(!y)continue;const n=mod(-J(-inv(438))+J(-3*inv(2))-J(y),m);sums[n]+=leg(x)*(leg(y)-1);}
const err=trueC.map((c,j)=>c-sums[j]);assert(err.every(x=>x===err[0]),'spherical Jacobi difference');
const [a,b,c,e]=[410,-256,48,-30];
const normF=[(a*a-3*b*b-73*(c*c-3*e*e))/16,(2*a*b-146*c*e)/16];
const normF0=[(a*a+3*b*b+73*(c*c+3*e*e))/16,(2*a*c+6*b*e)/16];
assert(String(normF)==='25,20'&&String(normF0)==='45625,5340','fixed two-field norms');
assert(normF[0]**2+3*normF[1]**2===1825&&leg(1825)===-1,'other compact-torus coset');
console.log(JSON.stringify({q,m,rho,I,orbitSizes:[closed[1],closed[gen],open[1],open[gen]],transportScalar:mod(-inv(438)),sphericalSum:trueC,firstCoefficient:mean1,normF,normF0}));
