// A separate interpolation on each curvature birth ramp fixes the angular plateau exactly.
function balancedHuSections(base){
  const {val,add,sub,mul,div,scale}=base.jet,one=val(1);
  const a=.28,l=.30*base.bend;
  const choose=(n,k)=>{let c=1;for(let i=1;i<=k;i++)c*=((n-i+1)/i);return Math.round(c);};
  const pow=(q,k)=>{let z=one;for(let j=0;j<k;j++)z=mul(z,q);return z;};
  const tail=(q,k)=>{let y=val(0);for(let i=0;i<k;i++)y=add(y,scale(mul(pow(q,i),pow(sub(one,q),k-1-i)),choose(2*k-1,k+i)));return y;};
  const scalar=(p,k)=>{let u=0;for(let i=k;i<2*k;i++)u+=choose(2*k-1,i)*p**i*(1-p)**(2*k-1-i);return u;};
  function local(v){
    if(v>=l&&v<=base.bend-l)return null;
    const fromLeft=v<l,root=fromLeft?v:base.bend-v;
    const q=Math.min(1,Math.max(0,root/l)),low=q<=.5;
    return {p:low?q:1-q,d:(fromLeft?1:-1)*(low?1:-1)/l,low};
  }
  function rate(v,t){
    const loc=local(v);if(!loc)return 1/a;
    const p=loc.p,b=scalar(p,8),c=scalar(p,4),j=scalar(2*p,8);
    const h=p===0?0:(t===1?c:b/((1-t)+t*b/c));
    const f=(1-j)*h+j*((1-t)*b+t*c);
    return (loc.low?f:1-f)/a;
  }
  function values(v,t){
    const loc=local(v);if(!loc)return [val(1/a),one];
    const p=[loc.p,loc.d,0],p4=pow(p,4),b8=tail(p,8),b4=tail(p,4);
    const x=mul(mul(p4,p4),b8),y=mul(p4,b4),xy=mul(p4,div(b8,b4));
    const doubled=scale(p,2),t8=tail(doubled,8),j=mul(pow(doubled,8),t8);
    const jo=scale(mul(p4,mul(t8,div(b4,b8))),256);
    const den=add(val(1-t),scale(xy,t)),mix=add(scale(x,1-t),scale(y,t));
    const harmonic=t===1?y:div(x,den);
    const k=add(mul(sub(one,j),harmonic),mul(j,mix));
    if(!loc.low)return [scale(sub(one,k),1/a),div(sub(one,x),sub(one,k))];
    const ratio=div(den,add(sub(one,j),mul(den,add(scale(j,1-t),scale(jo,t)))));
    return [scale(k,1/a),ratio];
  }
  const profile={cuts:[l*.5,base.bend-l*.5],rate,values};
  const make=(t,n)=>base.makeArc(t,n,profile);
  function scan(times,widths,nv){
    const old=make(0,18),v=Array.from({length:nv},(_,i)=>base.period*(i+.28517)/nv);
    const p=v.map(z=>old.ring(z)),out=widths.map(s=>({s,exactSectorGram:0,wholeGram:0,exactSectorFocal:0,wholeFocal:0}));
    let ringClosure=0,turnError=0;
    for(const t of times){
      const moving=make(t,18);ringClosure=Math.max(ringClosure,moving.error);turnError=Math.max(turnError,moving.angleError);
      for(const [i,tau] of v.entries()){
        const u=tau%(base.bend+base.straight),rel=u-base.straight;
        const exact=u<=base.straight||(rel>l&&rel<base.bend-l);
        const jet=base.geometry(p[i],moving.ring(tau));
        for(const row of out){
          const cost=base.price(jet,row.s);
          row.wholeGram=Math.max(row.wholeGram,cost[0]);row.wholeFocal=Math.max(row.wholeFocal,cost[1]);
          if(exact){row.exactSectorGram=Math.max(row.exactSectorGram,cost[0]);row.exactSectorFocal=Math.max(row.exactSectorFocal,cost[1]);}
        }
      }
    }
    return {out,ringClosure,turnError,exactFraction:(.4*base.bend+base.straight)/(base.bend+base.straight)};
  }
  return {make,profile,scan};
}
function verifyTheMinimumHuTransitionWidth(){
  function gcd(a,b){while(b!==0n){const r=a%b;a=b;b=r;}return a<0n?-a:a;}
  function rat(x,y=1n){x=BigInt(x);y=BigInt(y);if(y<0n){x=-x;y=-y;}const d=gcd(x,y);return [x/d,y/d];}
  const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]), div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]);
  const sub=(a,b)=>add(a,rat(-b[0],b[1])),le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
  const power=(a,n)=>rat(a[0]**BigInt(n),a[1]**BigInt(n)),factorial=n=>{let r=1n;for(let j=2;j<=n;j++)r*=BigInt(j);return r;};
  const length=rat(13482,100000),radius=rat(28,100),k=rat(997,310),s=rat(2,5);
  const rampLower=mul(rat(12,100),rat(314159,100000)),q=div(length,rampLower);
  let area=rat(0);
  for(let j=0;j<=7;j++){
    const c=factorial(7)/(factorial(j)*factorial(7-j));
    const coeff=rat(51480n*c*(j%2===0?1n:-1n),BigInt((8+j)*(9+j)*(10+j)));
    area=add(area,mul(coeff,power(q,8+j)));
  }
  const J=add(rat(1),mul(div(k,radius),mul(power(length,2),area)));
  if(!le(J,rat(1000528,1000000)))throw Error("upper J failed");
  const angle=mul(k,s);
  function partial(start,n){
    let sum=rat(0);
    for(let j=0;j<=n;j++)sum=add(sum,mul(rat(j%2===0?1n:-1n,factorial(start+2*j)),power(angle,start+2*j)));
    return sum;
  }
  const minSag=div(sub(rat(1),partial(0,8)),k), sinUpper=partial(1,8);
  const endGap=sub(s,mul(J,div(sinUpper,k)));
  const radiusLower=div(add(power(minSag,2),power(endGap,2)),mul(rat(2),minSag));
  if(!le(rat(134830,1000000),radiusLower)||!le(endGap,minSag))throw Error("three-station width lower bound failed");
  const lambda=rat(1000001,999999);
  if(!le(mul(lambda,power(length,2)),power(radiusLower,2)))throw Error("the two one-ppm windows reached the rigid section");
  return {materialWidth:.13482,necessaryChordRadiusAbove:.134830};
}
if(typeof module!=="undefined")module.exports=balancedHuSections;
if(typeof module!=="undefined"&&require.main===module){
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 console.log(verifyTheMinimumHuTransitionWidth());
 const b=balancedHuSections(base);console.log(JSON.stringify(b.scan(Array.from({length:21},(_,i)=>i/20),[0,.001,.004,.025,.05,.1,.2,.4],480),null,2));
}