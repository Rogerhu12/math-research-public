function certifyFourSummands(count=2048) {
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
  let ends=[];
  for(let lev of [2250,2309]){
    const L=ratio(lev,1000);
    let am=Array.from({length:17},()=>[0n,0n]),bm=Array.from({length:17},()=>[0n,0n]),box=0n;
    for(let i=0;i<count;i++){
      const t=[ratio(i,count)[0],ratio(i+1,count)[1]],r=row(t,L);
      const off=times(r.wprime,r.dy);
      for(let j=0;j<=16;j++){
        let dp=times(r.der,plus(one,scale(sub(one,scale(r.a,2,1)),j,32)));
        let dx=plus(times(A0,dp),times(eta,off)),dz=plus(times(B0,dp),off);
        am[j]=plus(am[j],hypot(dx,r.dy));bm[j]=plus(bm[j],hypot(dz,r.dy));
      }
      const al=mono(a=>plus(a,scale(times(a,sub(one,a)),1,2)),unit(r.a));
      const xx=plus(times(al,A0),times(eta,r.w)),zz=plus(times(al,B0),r.w);
      const dd=scale(plus(R,hypot(hypot(xx,zz),plus(r.y,ratio(3,100)))),2,1);
      box=max(box,dd[1])
    }
    am=am.map(v=>scale(v,1,count));bm=bm.map(v=>scale(v,1,count));
    const Aall=[min(...am.map(v=>v[0]))-scale(A0,1,128)[1],max(am[0][1],am[16][1])];
    const Ball=[min(...bm.map(v=>v[0]))-scale(B0,1,128)[1],max(bm[0][1],bm[16][1])];
    const top=times(sub(eta,one),row(one,L).w);
    const total=plus(plus(sub(Aall,Ball),top),[ratio(-175,100000)[0],ratio(175,100000)[1]]);
    ends.push({L:lev/1e3,meridian_difference:total.map(Number).map(t=>t/Number(Q)),diameter:Number(box)/Number(Q)+.000008})
  }
  // Strict derivative of the true two mirror length difference on its full parameter interval.
  const quotient=(a,b)=>{if(b[0]<=0n) throw Error('zero speed in enclosure');
    return times(a,[divfloor(Q*Q,b[1]),divceil(Q*Q,b[0])])};
  const LV=[ratio(2250,1000)[0],ratio(2309,1000)[1]], beta=[0n,Q/2n];
  let derivAll=[0n,0n];
  for(let i=0;i<count;i++){
    const t=[ratio(i,count)[0],ratio(i+1,count)[1]], r=row(t,LV);
    const dyunit=scale(S(scale(sub(one,t),25,1)),50,49);
    const offset=times(r.wprime,r.dy), d=expand(sub(r.y,H));
    const off_der=times(dyunit,plus(r.wprime,times(d,times(B,S(scale(d,25,1))))));
    const ap=times(r.der,plus(one,times(beta,sub(one,scale(r.a,2,1)))));
    const v1=plus(times(A0,ap),times(eta,offset));
    const v2=plus(times(B0,ap),offset);
    const ypart=times(r.dy,dyunit);
    const aa=quotient(plus(ypart,times(v1,times(eta,off_der))),hypot(v1,r.dy));
    const bb=quotient(plus(ypart,times(v2,off_der)),hypot(v2,r.dy));
    derivAll=plus(derivAll,sub(aa,bb));
  }
  const pLast=times(B,scale(I(scale(LV,25,1)),1,25));
  const deriv=plus(scale(derivAll,1,count),times(sub(eta,one),pLast));
  if(deriv[1]>=0n)throw Error('unproved strict uniqueness: '+String(deriv));
  if(ends[0].meridian_difference[0]<=0||ends[1].meridian_difference[1]>=0||ends[1].diameter>=9.3455)throw Error(JSON.stringify(ends));
  return {length_derivative_interval:deriv.map(Number).map(t=>t/Number(Q)),denominator:Number(Q),time_cells:count,parameter_nodes:17,ends,
          full_initial_D_upper:Math.max(9.313473,ends[1].diameter),whole_reach_lower:.93456};
}

console.log(JSON.stringify(certifyFourSummands()));
