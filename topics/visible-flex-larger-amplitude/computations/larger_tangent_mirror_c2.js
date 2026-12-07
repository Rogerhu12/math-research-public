"use strict";
/*
 * A single C2 polar-to-mirror map built from the frozen coarse ring solution.
 * Node 18+; no input archives. Run with 64 6, 80 9, or 96 12.
 * All sampled Gram and shape-operator entries are computed after the blends.
 * Positive sampled radii are diagnostics. They give no continuum reach bound.
 */
const {macroDisk, diskAngleCfg, coldTangent, bvpSolve, starter, target} = require("./larger_tangent_mirror_candidate.js");
const {mirrorStatic} = require("./larger_planar_mirror_cap.js");
/** Integrate the meridian Darboux frame from its polar initial value. */
function frameStep(F, dat){
  function rate(F, d){
    let [h, l, v]=d, z=Array(12);
    for(let i=0;i<3;i++){
      z[i]=h*F[i+3];
      z[i+3]=h*l*F[9+i];
      z[i+6]=-h*v*F[9+i];
      z[i+9]=h*(-l*F[i+3]+v*F[i+6]);
    }
    return z;
  }
  const add=(r, k, s)=>r.map((v, i)=>v+k*s[i]);
  let A=rate(F, dat[0]), B=rate(add(F, .5, A), dat[1]), C=rate(add(F, .5, B), dat[2]), D=rate(add(F, 1, C), dat[3]||dat[2]);
  return F.map((v, i)=>v+(A[i]+2*B[i]+2*C[i]+D[i])/6);
}
/** Accumulate Euclidean-orbit lower witnesses from labelled reflected rings. */
function orbitPhaseLower(cloud, z0, Q, maxIt=9){
  let champion={
    gap:0, phase:0
  };
  const val=v=>v[0]-2*(Math.max(Math.hypot(v[1]+v[2], 2*v[3]), Math.abs(v[1]-v[2]))+Math.abs(v[4]));
  for(let lag=1;lag<=Q/2;lag++){
    let rows=[], best=-Infinity, base;
    for(let ring of cloud)for(let q=0;q<Q/2;q++){
      let a=ring[q], b=ring[(q+lag)%Q], z=a[2]-z0, k=b[2]-z0,   e=a[0]*a[0]+a[1]*a[1]+b[0]*b[0]+b[1]*b[1]+z*z+k*k,   v=[e, a[0]*b[0], a[1]*b[1], (a[0]*b[1]-a[1]*b[0])/2, z*k];
      rows.push(v);
      let l=val(v);
      if(l>best){
        base=v;
        best=l;
      }
    }
    for(let it=0;it<maxIt;it++){
      let [e, a, d, b, z]=base, x=Math.hypot(a+d, 2*b), y=Math.abs(a-d), ca, cd, s;
      if(x>=y&&x>1e-15){
        ca=cd=(a+d)/x;
        s=4*b/x;
      }else{
        ca=Math.sign(a-d);
        cd=-ca;
        s=0;
      }
      let sg=Math.sign(z), hi=-Infinity, chosen;
      for(let r of rows){
        let score=r[0]-2*(ca*r[1]+cd*r[2]+s*r[3]+sg*r[4]);
        if(score>hi){
          hi=score;
          chosen=r;
        }
      }
      if(hi<best+1e-13)break;
      let der=chosen.map((w, k)=>w-base[k]), evalAt=t=>val(base.map((w, k)=>w+t*der[k])), l=0, h=1;
      for(let k=0;k<18;k++){
        let u=(2*l+h)/3, v=(l+2*h)/3;
        if(evalAt(u)<evalAt(v))l=u;
        else h=v;
      }
      let t=(l+h)/2, n=evalAt(t);
      if(n<best+1e-14)break;
      base=base.map((w, k)=>w+t*der[k]);
      best=n;
    }
    let gap=Math.sqrt(Math.max(0, best));
    if(gap>champion.gap)champion={
      gap, phase:2*Math.PI*lag/Q
    };
  }
  return champion;
}
/** Scan the selected points against the tangent spheres and the local principal radius. */
function tangentPoint(cloud, norms, cen, D, C){
  let pts=[[0, 0, 0, 0, 0, 1, -1, 0], [0, 0, 2*cen, 0, 0, -1, -1, 1]], L=cloud.length, Q=cloud[0].length;
  for(let i=0;i<L;i++)for(let k=0;k<Q;k++){
    let p=cloud[i][k], n=norms[i][k];
    pts.push([...p, ...n, i, k]);
    if(i<L-1)pts.push([p[0], p[1], 2*cen-p[2], n[0], n[1], -n[2], 2*L-i-2, k]);
  }
  let reach=1/C, nonlocal=9*D, at=null, nonAt=null, diam=0;
  for(let i=0;i<pts.length;i++)for(let k=0;k<i;k++){
    let a=pts[i], b=pts[k], x=a[0]-b[0], y=a[1]-b[1], z=a[2]-b[2], dd=x*x+y*y+z*z, N=Math.max(Math.abs(x*a[3]+y*a[4]+z*a[5]), Math.abs(x*b[3]+y*b[4]+z*b[5])), g=dd/(2*N);
    diam=Math.max(diam, dd);
    if(dd>1e-16&&g<reach){
      reach=g;
      at=[a.slice(6), b.slice(6), Math.sqrt(dd)];
    }
    if(dd>.07*D*D&&g<nonlocal){
      nonlocal=g;
      nonAt=[a.slice(6), b.slice(6), Math.sqrt(dd)];
    }
  }
  return {
    reach, overD:reach/D, at, nonlocalOverD:nonlocal/D, nonAt, diameterSample:Math.sqrt(diam), diameterCentered:D, points:pts.length
  };
}
/** Quintic radius interpolation matches r, r' and r'' at every intrinsic knot. */
function smoothDisk(m){
  let M=360, h=m.S/M;
  function values(s){
    let x=Math.max(0, Math.min(M, s/h)), i=Math.min(M-1, Math.floor(x)), t=x-i, t2=t*t, t3=t2*t, t4=t3*t, t5=t4*t, a=m.state(i*h), b=m.state((i+1)*h), u=a[0], v=b[0], p=a[1], q=b[1], l=m.f(a)[1], z=m.f(b)[1], cl=(6*(v-u)-h*(4*p+2*q))/(h*h), cr=(6*(u-v)+h*(2*p+4*q))/(h*h), l0=(l-cl)/2, l1=(z-cr)/2;
    let r=(1+2*t)*(1-t)**2*u+t*(1-t)**2*h*p+t*t*(3-2*t)*v+t*t*(t-1)*h*q+h*h*(l0*(t2-3*t3+3*t4-t5)+l1*(t3-2*t4+t5)), rp=((6*t2-6*t)*(u-v)+h*((1-4*t+3*t2)*p+(3*t2-2*t)*q))/h+h*(l0*(2*t-9*t2+12*t3-5*t4)+l1*(3*t2-8*t3+5*t4)), rpp=((12*t-6)*(u-v)+h*((6*t-4)*p+(6*t-2)*q))/(h*h)+l0*(2-18*t+36*t2-20*t3)+l1*(6*t-24*t2+20*t3);
    return [r, rp, a[2]*(1-t)+b[2]*t, rpp];
  }
  let R=values(m.inner)[0];
  return {
    ...m, R, state:values, data:(s, h)=>{
      let [r, p, a, rpp]=values(s);
      return[h/R, r/R, -p, -rpp/r*R*R, Math.acos(p)];
    }
  };
}
/** The polynomial and trigonometric velocity commands have elementary primitives. */
function metricExact(m, design, N){
  const {
    S, inner, R
  }
  =m, [W, A, B, E, F=0, G=0, H=0, ...higher]=design, first=[], last=[], cut=m.state(S), startK=m.data(S, 1)[3]/(R*R), pd=-cut[0]*startK, p0=cut[1];
  let r=cut[0], startPd=pd;
  for(let i=0;i<=2*N;i++)first.push(m.data(inner+(S-inner)*i/(2*N), (S-inner)/N));
  function command(t){
    let c=Math.cos(Math.PI*t), z=Math.sin(Math.PI*t), U=1-t, amp=A+B*c+F*Math.cos(2*Math.PI*t)+G*Math.cos(3*Math.PI*t)+H*Math.cos(4*Math.PI*t), v=-Math.PI*(B*z+2*F*Math.sin(2*Math.PI*t)+3*G*Math.sin(3*Math.PI*t)+4*H*Math.sin(4*Math.PI*t));
    for(let k=0;k<higher.length;k++){
      let w=(k+5)*Math.PI;
      amp+=higher[k]*Math.cos(w*t);
      v-=higher[k]*w*Math.sin(w*t);
    }
    return [p0*(1+2*t)*U*U+W*pd*t*U*U+W*E*t*t*(t-1)+amp*z*z,   -6*p0*t*U/W+pd*U*(1-3*t)+E*t*(3*t-2)+(v*z*z+2*Math.PI*amp*z*c)/W];
  }
  for(let i=0;i<=2*N;i++){
    let t=i/(2*N), [p, pd]=command(t);
    if(Math.abs(p)>.997)throw Error('radial slope');
    let I=k=>k?Math.sin(k*Math.PI*t)/(k*Math.PI):t, co=[A, B, F, G, H, ...higher];
    r=cut[0]+W*(p0*(t-t**3+t**4/2)+W*startPd*(t*t/2-2*t**3/3+t**4/4)+W*E*(t**4/4-t**3/3)+co.reduce((s, c, k)=>s+c*(I(k)/2-I(k+2)/4-I(Math.abs(k-2))/4), 0));
    if(r<.19)throw Error('null radius');
    last.push([W/(N*R), r/R, -p, -pd/r*R*R, Math.acos(p)]);
  }
  return [first, last];
}
/** Quintic angle jets and the position primitive define the complete meridian-ring family. */
function angleWorld(cfg, sol, m, N, Q, sub=3){
  const ar=cfg.ar, j=ar.j, P=cfg.prep(sol.p), d=metricExact(m, P.design, N*sub).reduce((a, v)=>a.length?[...a.slice(0, -1), ...v]:v, []), cap=P.cap;
  let cen=cap.F.reduce((s, v)=>s+v[2]/Q, 0), prevMean=null;
  let rings=[];
  let total=P.data.length;
  const slopes=P.data.map((cells, i)=>{
    let h=cells[0][0]*m.R, a=cfg.F(cells[0], sol.Y[i], P).out, b=i===total-1?Array(2*j).fill(0):cfg.F(cells[2], sol.Y[i+1], P).out;
    return [0, 1].map(t=>sol.Y[i].map((v, k)=>((12*t-6)*(v-sol.Y[i+1][k])+(6*t-4)*a[k]+(6*t-2)*b[k])/(h*h)));
  });
  const nodes=Array.from({
    length:total+1
  }, (_, i)=>i===0?slopes[0][0]:i===total?slopes.at(-1)[1].map((v, k)=>k>=j?0:v):slopes[i][0].map((v, k)=>(v+slopes[i-1][1][k])/2));
  for(let i=0;i<total;i++){
    let cells=P.data[i], h=cells[0][0]*m.R, a=cfg.F(cells[0], sol.Y[i], P).out, b=i===total-1?Array(2*j).fill(0):cfg.F(cells[2], sol.Y[i+1], P).out, y=sol.Y[i], z=sol.Y[i+1];
    for(let u=0;u<=sub;u++){
      let t=u/sub, t2=t*t, ss=2*(i*sub+u), D=d[ss], r=D[1]*m.R, p=-D[2], ps=-r*D[3]/(m.R*m.R), Y=y.map((v, k)=>(1+2*t)*(1-t)**2*v+t*(1-t)**2*a[k]+t2*(3-2*t)*z[k]+t2*(t-1)*b[k]), ys=y.map((v, k)=>((6*t2-6*t)*(v-z[k])+(1-4*t+3*t2)*a[k]+(3*t2-2*t)*b[k])/h), yss=y.map((v, k)=>((12*t-6)*(v-z[k])+(6*t-4)*a[k]+(6*t-2)*b[k])/(h*h));
      let t3=t2*t, t4=t3*t, t5=t4*t, B=[t2-3*t3+3*t4-t5, t3-2*t4+t5], Bp=[2*t-9*t2+12*t3-5*t4, 3*t2-8*t3+5*t4], Bpp=[2-18*t+36*t2-20*t3, 6*t-24*t2+20*t3];
      for(let k=0;k<2*j;k++){
        let la=(nodes[i][k]-slopes[i][0][k])/2, ra=(nodes[i+1][k]-slopes[i][1][k])/2;
        Y[k]+=h*h*(la*B[0]+ra*B[1]);
        ys[k]+=h*(la*Bp[0]+ra*Bp[1]);
        yss[k]+=la*Bpp[0]+ra*Bpp[1];
      }
      let w=ar.world(Y, ys, p, r, 0);
      if(!w)throw Error('offnode tangent-angle domain');
      if(u&&prevMean!==null)cen+=h*(prevMean+w.mean)/(2*sub);
      prevMean=w.mean;
      let pts=w.pts.map(f=>[f[0], f[1], f[2]+cen]);
      let ep=1e-6, s1=ar.field(Y.map((v, k)=>v+ep*ys[k]), p+ep*ps, r+ep*p), s2=ar.field(Y.map((v, k)=>v-ep*ys[k]), p-ep*ps, r-ep*p);
      if(!s1||!s2)throw Error('second derivative domain');
      let mc=(s1.mean-s2.mean)/(2*ep), accQ=w.rows.map((v, k)=>{
        let ts=0, xs=0, tt=0, xx=0;
        for(let h=1;h<=j;h++){
          let s=ar.si[k][h];
          ts+=ys[h-1]*s;
          xs+=ys[j+h-1]*s;
          tt+=yss[h-1]*s;
          xx+=yss[j+h-1]*s;
        }
        let AT=ps-r*((v.cx*ts)**2+xs*xs), AU=2*p*v.cx*ts+r*(v.cx*tt-2*v.sx*ts*xs), AV=2*p*xs+r*(xx+v.cx*v.sx*ts*ts);
        return v.T.map((y, k)=>AT*y+AU*v.U[k]+AV*v.V[k]);
      }), acc=ar.primitive(accQ);
      if(u||i===0){
        let s=i<N?m.inner+(m.S-m.inner)*(i+t)/N:m.S+P.design[0]*(i-N+t)/N;
        rings.push({
          s, r, p, cent:cen, pts, fs:w.speeds, ass:acc.map(a=>[a[0], a[1], a[2]+mc])
        });
      }
    }
  }
  return {
    rings, cen
  };
}
/** The scalar C2 cutoff and both of its derivatives are applied to position jets. */
function blendValues(s, a, b){
  if(s<=a)return [0, 0, 0];
  if(s>=b)return [1, 0, 0];
  let t=(s-a)/(b-a), h=b-a;
  return [t**3*(10-15*t+6*t*t), 30*t*t*(1-t)**2/h, 60*t*(1-t)*(1-2*t)/(h*h)];
}
function blendRings(c, d, s, span){
  let [v, vp, vpp]=blendValues(s, ...span);
  if(!v)return c;
  if(v===1)return d;
  let out={
    s, r:d.r, pts:[], fs:[], ass:[]
  };
  for(let k=0;k<c.pts.length;k++){
    let delta=d.pts[k].map((x, h)=>x-c.pts[k][h]), dv=d.fs[k].map((x, h)=>x-c.fs[k][h]);
    out.pts.push(c.pts[k].map((x, h)=>x+v*delta[h]));
    out.fs.push(c.fs[k].map((x, h)=>x+v*dv[h]+vp*delta[h]));
    out.ass.push(c.ass[k].map((x, h)=>x+v*(d.ass[k][h]-x)+2*vp*dv[h]+vpp*delta[h]));
  }
  return out;
}
function capsTo(m, cap, Q, stations){
  let A=Array.from({
    length:Q
  }, (_, i)=>i*2*Math.PI/Q), F=A.map(q=>[0, 0, 0, Math.cos(q), Math.sin(q), 0, -Math.sin(q), Math.cos(q), 0, 0, 0, -1]), cut=0, ret=[], [l0]=cap.trace(.00001, 0), [l1]=cap.trace(.00001, Math.PI/2);
  for(let s of stations){
    let steps=Math.max(1, Math.ceil((s-cut)/.0025)), ds=(s-cut)/steps;
    for(let it=0;it<steps;it++){
      let args=[it, it+.5, it+.5, it+1].map(t=>m.state(cut+t*ds)[0]/m.R);
      for(let k=0;k<Q;k++){
        let b=args.map(x=>{
          let [l, v]=cap.trace(x, A[k]);
          return [ds, l/m.R, v/m.R];
        });
        F[k]=frameStep(F[k], b);
      }
    }
    cut=s;
    let r=m.state(s)[0], actual={
      s, r, pts:F.map(z=>z.slice(0, 3)), fs:F.map(z=>z.slice(3, 6)), ass:A.map((q, k)=>{
        let l=cap.trace(r/m.R, q)[0]/m.R;
        return F[k].slice(9, 12).map(x=>x*l);
      })
    };
    if(s<.035){
      let quad={
        s, r, pts:[], fs:[], ass:[]
      };
      for(let k=0;k<Q;k++){
        let q=A[k], x=Math.cos(q), y=Math.sin(q), z=-(l0*x*x+l1*y*y)/m.R;
        quad.pts.push([s*x, s*y, s*s*z/2]);
        quad.fs.push([x, y, s*z]);
        quad.ass.push([0, 0, z]);
      }
      actual=blendRings(quad, actual, s, [.007, .029]);
    }
    ret.push(actual);
  }
  return ret;
}
function auditRings(rows, center, Q, N, sub){
  let d=Array.from({
    length:Q
  }, (_, l)=>l&&2*l!==Q?(l%2?-.5:.5)/Math.tan(Math.PI*l/Q):0), d2=Array.from({
    length:Q
  }, (_, l)=>l?((l%2?.5:-.5)/Math.sin(Math.PI*l/Q)**2):-(Q*Q+2)/12), dot=(a, b)=>a.reduce((s, z, h)=>s+z*b[h], 0), cross=(a, b)=>[a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]], C=0, G=0, area=9, rad=0, picked=[], norms=[], peak=null, met=null;
  for(let i=0;i<rows.length;i++){
    let {
      s, r, pts, fs, ass
    }
    =rows[i], nr=[];
    for(let k=0;k<Q;k++){
      let T=[0, 0, 0], qq=[0, 0, 0], sq=[0, 0, 0];
      for(let l=0;l<Q;l++){
        let g=(k-l+Q)%Q;
        for(let h=0;h<3;h++){
          T[h]+=d[l]*pts[g][h]/r;
          sq[h]+=d[l]*fs[g][h]/r;
          qq[h]+=d2[l]*pts[g][h]/(r*r);
        }
      }
      let E=fs[k], nn=cross(T, E), ar=Math.hypot(...nn), nu=nn.map(x=>x/ar), a=dot(E, E), b=dot(E, T), c=dot(T, T), l=dot(nu, ass[k]), v=dot(nu, sq), n=dot(nu, qq), tr=(c*l-2*b*v+a*n)/(ar*ar), det=(l*n-v*v)/(ar*ar), cv=Math.abs(tr)/2+Math.sqrt(Math.max(0, tr*tr/4-det)), er=Math.abs(a+c-2)/2+Math.hypot((a-c)/2, b);
      if(cv>C){
        C=cv;
        peak={
          s, k, cv
        };
      }
      if(er>G){
        G=er;
        met={
          s, k, er
        };
      }
      area=Math.min(area, ar);
      rad=Math.max(rad, Math.hypot(pts[k][0], pts[k][1], pts[k][2]-center));
      nr.push(nu);
    }
    if(i%sub===0||i===rows.length-1){
      picked.push(pts);
      norms.push(nr);
    }
  }
  let D=2*rad, mark=orbitPhaseLower(rows.map(t=>t.pts), center, Q, 6), reach=tangentPoint(picked, norms, center, D, C), last=rows.at(-1), mirrorC2=Math.max(...last.pts.map((v, k)=>Math.max(Math.abs(v[2]-center), Math.hypot(last.fs[k][0], last.fs[k][1]), Math.abs(last.ass[k][2]))));
  return {
    C, D, CD:C*D, gram:G, ratio:mark.gap/D, area, peak, met, reach, mirrorC2, stations:rows.length, angles:Q
  };
}
function gluedWorld(design, z, Q, sub){
  let {
    D, polar, inner, j, N
  }
  =design, m=macroDisk(...polar, inner, 360), orig=diskAngleCfg(m, D, [], j, N, design.Q, 4, 0, null), evalc=diskAngleCfg(m, D, [], j, N, Q, 4, 0, null);
  evalc.F=orig.F;
  let Z={
    Y:z.Y.map(y=>y.slice()), p:z.p.slice()
  };
  for(let k=j;k<2*j;k++)Z.Y.at(-1)[k]=0;
  let {
    rings, cen
  }
  =angleWorld(evalc, Z, smoothDisk(m), N, Q, sub), b=inner+(m.S-inner)*3/N, over=rings.filter(row=>row.s<=b+1e-10), sp=Array.from({
    length:50
  }, (_, i)=>inner*(i+1)/51).concat(over.map(row=>row.s)), cap=mirrorStatic(j, 4, 1, m, z.p[0], true, ()=>[]).prep([0, ...z.p.slice(1)]).cap, caps=capsTo(m, cap, Q, sp), first=caps.slice(0, 50), blended=over.map((row, i)=>blendRings(caps[50+i], row, row.s, [inner, b])), all=[...first, ...blended, ...rings.slice(over.length)];
  return auditRings(all, cen, Q, N, sub);
}
function fixedState(){
  const first=coldTangent(starter);
  let z=bvpSolve(first.cfg, first.Y, first.p, 2e-10);
  for(let i=1;i<=10;i++){
    const t=i/10,  polar=starter.polar.map((v, k)=>v+t*(target.polar[k]-v));
    const design=starter.D.map((v, k)=>v+t*(target.D[k]-v));
    const m=macroDisk(...polar, target.inner, 360);
    const cfg=diskAngleCfg(m, design, [], target.j, target.N, target.Q, 4, 0, null);
    z=bvpSolve(cfg, z.Y, z.p, 2e-10);
  }
  return z;
}
function run(Q=64, sub=6){
  if(!Number.isInteger(Q)||Q<32||Q%4||!Number.isInteger(sub)||sub<2)throw Error("Expected an angular count divisible by four and at least two radial subcells.");
  const result = gluedWorld(target, fixedState(), Q, sub);
  if (![result.CD, result.gram, result.ratio, result.area, result.reach.overD].every(Number.isFinite)) throw Error("Nonfinite Cartesian audit");
  return result;
}
if(require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||64), Number(process.argv[3]||6)), null, 2));
module.exports = {run, fixedState, capsTo, smoothDisk, angleWorld, frameStep};
