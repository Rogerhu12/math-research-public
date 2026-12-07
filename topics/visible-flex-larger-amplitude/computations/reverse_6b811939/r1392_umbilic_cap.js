"use strict";

// k-fold CMC donor. Lengths before the final homothety have mean curvature one.
function shoot(k, P, pR, K, refinement = 320) {
  if (!(Number.isInteger(k) && k >= 4 && k % 2 === 0 && P > 0 &&
        pR > -1 && pR < 1 && K > 0 && P * P * K < 1 - pR * pR && refinement >= 32))
    throw Error("require even k >= 4, P>0, |pR|<1 and 0<KP^2<1-pR^2");
  const Et = P * P * K;
  function trace(mu) {
    function rhs(x, state) {
      const [H, d, s] = state;
      if (x === 0) return [0, -0.5, 1];
      const e = Math.exp(H), J = mu * Math.pow(x, k-2) / (e*e);
      return [d, -d/x - e*e*(1-J*J), e];
    }
    function step(x, state, h) {
      const a = rhs(x, state);
      const at = (v,h) => state.map((y,i) => y+h*v[i]);
      const b = rhs(x+h/2,at(a,h/2));
      const c = rhs(x+h/2,at(b,h/2));
      const d = rhs(x+h,at(c,h));
      return state.map((y,i) => y+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);
    }
    function geom(x, state) {
      const [H,d,s] = state, e = Math.exp(H), y=x*e, J=mu*Math.pow(x,k-2)/(e*e);
      return {x, H, s, y, J, p:1+x*d, E:y*y*(1-J*J)};
    }
    let x=0, state=[0,0,0];
    for(let i=0; i<2000*refinement; i++) {
      const h=(1+x)/refinement, nstate=step(x,state,h), n=geom(x+h,nstate);
      if(n.J>=1 || n.p<=pR) {
        let lo=0,hi=h;
        for(let j=0;j<48;j++) {
          const mid=(lo+hi)/2, v=geom(x+mid,step(x,state,mid));
          if(v.J>=1 || v.p<=pR) hi=mid; else lo=mid;
        }
        const m=(lo+hi)/2, r=geom(x+m,step(x,state,m));
        if(r.J>=1-1e-12) return {...r,E:0,atSlope:false};
        return {...r,atSlope:true};
      }
      x+=h;state=nstate;
    }
    throw Error("missing first event");
  }
  let lo=0,hi=1,w;
  while(trace(hi).E>Et) hi*=2;
  for (let i=0;i<58;i++) {
    const mid=(lo+hi)/2;
    if(trace(mid).E>Et) lo=mid; else hi=mid;
  }
  const mu=(lo+hi)/2;
  w=trace(mu);
  if(!w.atSlope) throw Error("failed positive-rim return");
  const c=w.y/P, A=c*w.J;
  function rim(q) {
    return {n:c+A*Math.cos(k*q),m_out:A*Math.sin(k*q),ell:c-A*Math.cos(k*q)};
  }
  return {k,P,pR,K,refinement,mu,c,A,xR:w.x,properRadius:w.s/c,
          J:w.J,pCalc:w.p,KCalc:c*c*(1-w.J*w.J),Cmax:c+A,
          supportLower:(1-w.y*w.J/(k-1))/c, rim};
}
if(typeof module!=="undefined" && module.exports) {
  module.exports={shoot};
  if(require.main===module) {
    const a=process.argv.slice(2).map(Number);
    const z=shoot(...(a.length?a:[4,1.17846,-.43265,.45422,320]));
    process.stdout.write(JSON.stringify({...z,rimAt0:z.rim(0),rimAtPi8:z.rim(Math.PI/8)})+"\n");
  }
}
