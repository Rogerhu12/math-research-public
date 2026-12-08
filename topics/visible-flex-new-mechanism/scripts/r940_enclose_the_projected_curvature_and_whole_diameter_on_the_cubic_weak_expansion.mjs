function certifyRollingCubic(count=2048, angles=256) {
  const Q=1000000000000n;
  const min=(...x)=>x.reduce((a,b)=>a<b?a:b);
  const max=(...x)=>x.reduce((a,b)=>a>b?a:b);
  const divfloor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
  const divceil=(a,b)=>-divfloor(-a,b);
  const ratio=(a,b)=>[divfloor(BigInt(a)*Q,BigInt(b)),divceil(BigInt(a)*Q,BigInt(b))];
  const x=(n)=>ratio(n,1);
  const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]];
  const neg=a=>[-a[1],-a[0]];
  const sub=(a,b)=>plus(a,neg(b));
  const times=(a,b)=>{let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [divfloor(min(...v),Q),divceil(max(...v),Q)]};
  const square=a=>[a[0]<=0n&&a[1]>=0n?0n:divfloor(min(a[0]*a[0],a[1]*a[1]),Q),divceil(max(a[0]*a[0],a[1]*a[1]),Q)];
  const root=n=>{if(n===0n)return 0n;let k=BigInt(Math.floor(Math.sqrt(Number(n))));while(k*k>n)k--;while((k+1n)*(k+1n)<=n)k++;return k};
  const hypot=(a,b)=>{let v=plus(square(a),square(b));return [root(v[0]*Q),root(v[1]*Q)+1n]};
  const scale=(a,n,d)=>[divfloor(a[0]*BigInt(n),BigInt(d)),divceil(a[1]*BigInt(n),BigInt(d))];
  const expand=a=>[max(0n,a[0]),max(0n,a[1])];
  const unit=a=>[min(Q,max(0n,a[0])),min(Q,max(0n,a[1]))];
  const mono=(f,a)=>[f([a[0],a[0]])[0],f([a[1],a[1]])[1]];
  const power=(a,k)=>{let b=x(1);for(let j=0;j<k;j++)b=times(b,a);return b};
  const poly=(a,coeffs)=>coeffs.reduce((b,c)=>plus(times(b,a),x(c)),x(0));
  const S=t=>mono(a=>{let w=unit(a);return times(power(w,3),poly(w,[6,-15,10]))},t);
  const I=t=>mono(a=>{let w=unit(a);return plus(times(power(w,4),plus(times(w,sub(w,x(3))),ratio(5,2))),expand(sub(a,x(1))))},t);
  const H=ratio(1081,1000),R=ratio(94,100),d=ratio(1,25),one=x(1),B=ratio(53,100),eta=ratio(35,100);
  const A0=sub([ratio(413763822,100000000)[0],ratio(413866099,100000000)[1]],R);
  const B0=sub([ratio(102008756,100000000)[0],ratio(102798556,100000000)[1]],R);
  const J25=I(x(25));
  function row(t,L){
    let a=sub(one,scale(I(scale(t,25,1)),2,49)),der=neg(scale(S(scale(t,25,1)),50,49));
    let y=plus(H,times(L,scale(sub(J25,I(scale(sub(one,t),25,1))),2,49)));
    let dy=times(L,scale(S(scale(sub(one,t),25,1)),50,49));
    let dist=expand(sub(y,H)),wprime=times(B,scale(I(scale(dist,25,1)),1,25));
    let v=unit(scale(dist,25,1)),tail=expand(sub(dist,d));
    let w=times(B,plus(times(square(d),times(power(v,5),plus(ratio(1,2),times(v,plus(ratio(-1,2),scale(v,1,7)))))),
                  plus(scale(tail,1,50),scale(square(tail),1,2))));
    return {a,der,y,dy,wprime,w}
  }
  const frac=(a,b)=>{if(b[0]<=0n)throw Error("nonpositive denominator");return times(a,[divfloor(Q*Q,b[1]),divceil(Q*Q,b[0])])};
  const endpoint=t=>[t,t],cube=a=>power(a,3);
  function mod(t,L){const b=row(t,L),o=sub(one,unit(b.a)),q=expand(sub(sub(b.y,H),d));
    const a=sub(one,cube(o)),v=times(scale(square(o),3,1),b.der);
    const w=plus(b.w,scale(power(q,4),1,50)),wp=plus(b.wprime,scale(cube(q),2,25));
    return {b,o,q,a,v,w,wp}}
  let ends=[];
  for(const lev of [2140,2160]){let L=ratio(lev,1000),len=x(0),diam=0n;
    for(let i=0;i<count;i++){let t=[ratio(i,count)[0],ratio(i+1,count)[1]],{b,a,v,w,wp}=mod(t,L);
      const off=times(wp,b.dy);
      const vx=plus(times(v,A0),times(eta,off)),vz=plus(times(v,B0),off);
      len=plus(len,sub(hypot(vx,b.dy),hypot(vz,b.dy)));
      const xx=plus(times(a,A0),times(eta,w)),zz=plus(times(a,B0),w);
      const dst=scale(plus(R,hypot(hypot(xx,zz),plus(b.y,ratio(3,100)))),2,1);
      diam=max(diam,dst[1]);
    }
    let M=plus(plus(scale(len,1,count),times(sub(eta,one),mod(one,L).w)),[ratio(-175,100000)[0],ratio(175,100000)[1]]);
    ends.push({height:lev/1000,difference:M.map(Number).map(v=>v/Number(Q)),diameter_upper:Number(diam)/Number(Q)+.000008})
  }
  const LV=[ratio(2140,1000)[0],ratio(2160,1000)[1]],angular=[];
  for(let j=0;j<angles;j++){
    const h=[ratio(j,angles)[0],ratio(j+1,angles)[1]],c=unit(sub(one,square(h)));
    const z=[root(c[0]*Q),root(c[1]*Q)+1n],le=endpoint(max(times(A0,h)[0],times(B0,z)[0])),
      hi=endpoint(plus(times(A0,h),times(B0,z))[1]),E=hypot(times(eta,h),z);
    const em=endpoint(h[0]<=eta[1]?Q:min(Q,plus(times(eta,h),times(ratio(937,1000),z))[1]));
    angular.push({le,hi,zmin:endpoint(z[0]),E,em})
  }
  // If |a_y| >= 5/2 above t=.95 the negative contraction term alone exceeds every positive term.
  const cap=ratio(5,2),maxq=ratio(212,100),loAll=ratio(79,1000);
  const huge=plus(neg(times(scale(times(ratio(94,100),square(cap)),6,1),loAll)),plus(B,scale(square(maxq),6,25)));
  if(huge[1]>=0n)throw Error('unbounded endpoint');
  let maximum=0n,where=[],skipped=0;
  for(let i=0;i<count;i++){
    const t=[ratio(i,count)[0],ratio(i+1,count)[1]],{b,o,q}=mod(t,LV);
    const den=times(LV,S(scale(sub(one,t),25,1))),num=S(scale(t,25,1));
    const vlo=divfloor(num[0]*Q,den[1]),vhi=den[0]>0n?divceil(num[1]*Q,den[0]):cap[1]+1n;
    if(vhi>cap[1]&&(o[0]<ratio(94,100)[0]||t[0]<ratio(95,100)[0]))throw Error('endpoint cap beyond its domain');
    if(vlo>=cap[1]){skipped++;continue}
    const v=[vlo,min(cap[1],vhi)],dv=times(scale(square(o),3,1),v),negsec=times(scale(o,6,1),square(v));
    const base=times(B,S(scale(expand(sub(b.y,H)),25,1))),ep=scale(cube(q),2,25),ep2=scale(square(q),6,25);
    for(let j=0;j<angles;j++){
      const {le,hi,zmin,E,em}=angular[j];
      const low=plus(plus(neg(times(dv,hi)),times(b.wprime,zmin)),times(ep,E))[0];
      const high=plus(plus(neg(times(dv,le)),times(b.wprime,em)),times(ep,E))[1];
      const gap=max(0n,low,-high);
      const sec=plus(plus(neg(times(negsec,le)),times(base,em)),times(ep2,E))[1];
      if(sec<=0n)continue;
      const w=plus(one,square(endpoint(gap))),down=divfloor(w[0]*root(w[0]*Q),Q);
      const upper=divceil(sec*Q,down);
      if(upper>maximum){maximum=upper;where=[i,j]}
    }
  }
  const result={scale:Number(Q),height_cells:count,angle_cells:angles,ends,maximum_meridional_projected_curvature:Number(maximum)/Number(Q),attaining_box:where,skipped_end_cells:skipped};
  if(ends[0].difference[0]<=0||ends[1].difference[1]>=0||Math.max(...ends.map(e=>e.diameter_upper))>9.34||
     maximum*188n>=Q*100n)throw Error(JSON.stringify(result));
  return result
}
console.log(JSON.stringify(certifyRollingCubic()));
