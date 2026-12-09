// Full doubled grids, the original norm-q colour, and both residual constants.
function verify(q, I, a, b, expectedY, expectedC) {
  const mod = x => (x % q + q) % q;
  const pow = (x, n) => {
    let y = 1;
    for (x = mod(x), n = modExp(n); n; n = Math.floor(n / 2), x = mod(x*x)) {
      if (n % 2) y = mod(y*x);
    }
    return y;
  };
  const modExp = n => (n % (q-1) + q-1) % (q-1);
  const inv = x => { if (!mod(x)) throw Error('zero denominator'); return pow(x,-1); };
  const d = mod(219), D2 = mod(d*d);
  const point = (x,y) => [mod(x),mod(y)];
  const on = T => !T || mod(T[1]*T[1]) === mod(T[0]*mod(T[0]*T[0]-D2));
  function add(P,Q) {
    if (!P || !Q) return P || Q;
    if (P[0]===Q[0] && !mod(P[1]+Q[1])) return null;
    const m=P[0]===Q[0] ? mod(mod(3*P[0]*P[0]-D2)*inv(2*P[1])) :
                             mod((Q[1]-P[1])*inv(Q[0]-P[0]));
    const x=mod(m*m-P[0]-Q[0]);
    const R=[x,mod(m*(P[0]-x)-P[1])];
    if (!on(R)) throw Error('bad point');
    return R;
  }
  const Q=point(507,10296), D=point(144,I*1980);
  const Bmark=T=>mod(mod(T[0]*inv(d))**2);
  const Bs=Bmark(add(Q,D)), Bsp=Bmark(add(Q,point(D[0],-D[1])));
  const N=q+1+2*a;
  const kLines=new Set();
  const bound=Math.floor(Math.sqrt(q));
  for(let A=-bound;A<=bound;A++) if((A%4+4)%4===1) {
    for(let m=-bound;m<=bound;m++) if(!(m%4)) {
      for(let n=-bound;n<=bound;n++) if(!(n%4)) {
        const v=Math.sqrt(q-A*A-m*m-n*n);
        if(!Number.isInteger(v)||v%4!==2) continue;
        for(const e of [v,-v]) {
          const r=mod(A+m*I),s=mod(n-e*I),t=mod(-n-e*I),w=mod(A-m*I);
          const L=r?mod(-s*inv(r)):s?'infty':t?mod(-w*inv(t)):'infty';
          if(kLines.has(L))throw Error('repeated kernel');
          kLines.add(L);
        }
      }
    }
  }
  const grids=[new Map(),new Map()];
  for(let U=0;U<q;U++){
    const rad=mod(U*mod(U*U-1)); if(!rad)continue;
    const eps=pow(rad,(q-1)/2)===1?0:1;
    const Z=mod(mod(mod(U*U+1)**2)*inv(4*rad));
    const B=mod(Z*Z), selected=kLines.has(mod(I*U));
    if(!B){if(!selected || eps)throw Error('short mark');continue;}
    if(grids[eps].has(B)) {
      if(grids[eps].get(B).selected!==selected)throw Error('colour descends');
      grids[eps].get(B).lifts++;
    } else grids[eps].set(B,{Z,selected,lifts:1});
  }
  function factor(Z){
    const w=mod(-Z*inv(Z-1));
    const v=mod(25+187*w), u=mod(97+187*w);
    return mod(mod(mod(49-121*w)*inv(25-169*w))*
               mod(mod(v*v-104**2*w)*inv(u*u-40**2*w)));
  }
  let all=1, sig=1, old=mod(-35*inv(97));
  const values=[];
  for(let eps=0;eps<=1;eps++){
    let x=1,y=1;
    for(const [B,rec] of grids[eps]){
      if(rec.lifts!==8||grids[1-eps].has(B))throw Error('orbit size');
      const J=mod(factor(rec.Z)*factor(mod(-rec.Z)));
      const f=mod((B-Bs)*inv(B-Bsp));
      all=mod(all*J); if(rec.selected)old=mod(old*J);
      sig=mod(mod(sig*pow(J,rec.selected?N:-N))*pow(f,eps?-b:b));
      x=mod(x*(Bs-B)); y=mod(y*(Bsp-B));
    }
    values.push([x,y]);
  }
  const [rp,rm]=values.map(([x,y])=>mod(x*inv(y)));
  const Y=pow(rm,4), Bq=pow(old,96);
  if(Y!==expectedY||Y!==pow(rp,-4))throw Error('Miller two grids');
  if(pow(expectedC,N)!==pow(Y,2*b))throw Error('original Miller orientation');
  if(mod(all*mod(mod(-35*inv(97))*mod(31501*inv(97**2))))!==q-1)throw Error('old six marks');
  if(pow(mod(Bq*pow(expectedC,-12)),N)!==
      pow(mod(pow(mod(3395*inv(31501)),N)*sig),48))throw Error('complete discrepancy');
  return {q, I, roots:grids.map(g=>g.size), Pminus:values[1], Y, Bstar:old};
}
for(const tuple of [[157,28,11,-6,130,71],[2293,600,23,42,556,2138],
                    [2437,398,-49,-6,602,274],[3037,281,11,54,2708,3011]]) {
  console.log(JSON.stringify(verify(...tuple)));
}
