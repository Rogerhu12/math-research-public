function proveOpenHuScrewFocal(){
  const unit=1n<<64n;
  const fl=(a,b)=>{if(b<0n){a=-a;b=-b;}const q=a/b;return a<0n&&a%b!==0n?q-1n:q;};
  const ce=(a,b)=>-fl(-a,b),rat=(a,b=1)=>[fl(BigInt(a)*unit,BigInt(b)),ce(BigInt(a)*unit,BigInt(b))];
  const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sub=(x,y)=>[x[0]-y[1],x[1]-y[0]];
  const mul=(x,y)=>{const q=[x[0]*y[0],x[1]*y[0],x[0]*y[1],x[1]*y[1]],lo=q.reduce((a,b)=>a<b?a:b),hi=q.reduce((a,b)=>a>b?a:b);return [fl(lo,unit),ce(hi,unit)];};
  const div=(x,y)=>{if(y[0]<=0n&&y[1]>=0n)throw Error('unseparated division');return mul(x,[fl(unit*unit,y[1]),ce(unit*unit,y[0])]);};
  const square=x=>{const a=x[0]*x[0],b=x[1]*x[1];return [x[0]<=0n&&x[1]>=0n?0n:fl(a<b?a:b,unit),ce(a>b?a:b,unit)];};
  function isqrt(q){if(q<0n)throw Error('negative radicand');if(q===0n)return 0n;let x=1n<<BigInt((q.toString(2).length+1)>>1);for(;;){const y=(x+q/x)>>1n;if(y>=x)return x;x=y;}}
  const root=x=>[isqrt(x[0]*unit),isqrt(x[1]*unit)+1n],ab=x=>x[1]>-x[0]?x[1]:-x[0];
  function split(lo,hi,count){return Array.from({length:count},(_,i)=>[lo[0]+fl((hi[1]-lo[0])*BigInt(i),BigInt(count)),lo[0]+ce((hi[1]-lo[0])*BigInt(i+1),BigInt(count))]);}
  const ONE=rat(1),TWO=rat(2),ZERO=rat(0),k=rat(997,310),d=mul(k,rat(28,100)),rad=rat(270259,1000000),Kmax=rat(100,28);
  const Pl=split(rat(0),rat(13,100),22),Cbox=split(rat(1901,1000),rat(1923,1000),5);
  const on=split(rat(-785,1000),rat(18,100),150),off=split(rat(-1),rat(-78,100),22),jj=split(rat(2600,1000),rat(2842,1000),8);
  let best=unit,best2=unit,meridian=unit,count=0,count2=0;
  function signedMeridian(h,c,D){const window=add(h,mul(rad,sub(ONE,div(sub(ONE,square(c)),D))));if(-window[1]<meridian)meridian=-window[1];if(window[1]>=0n)throw Error("offset meridian turn not separated");}
  function test(j,c,K,a,b,mixed){
    const gauss=div(mul(mul(k,K),sub(ZERO,c)),j),trace=add(a,b);
    const first=unit-mul(rad,[0n,ab(a)])[1];
    let det=add(ONE,mul(square(rad),gauss))[0]-mul(rad,[0n,ab(trace)])[1];
    const Ra=mul(rad,a),Rb=mul(rad,b),Rm=mul(square(rad),mixed);
    const Dminus=sub(mul(sub(ONE,Ra),sub(ONE,Rb)),Rm)[0],Dplus=sub(mul(add(ONE,Ra),add(ONE,Rb)),Rm)[0],both=Dminus<Dplus?Dminus:Dplus;
    if(both>det)det=both;
    if(first<best)best=first;if(det<best2)best2=det;
    if(first<=0n||det<=0n)throw Error('signed pencil not established '+[Number(first)/Number(unit),Number(det)/Number(unit)]);
  }
  for(const C of Cbox)for(const z of Pl){
    const j0=sub(C,mul(d,z)),D=add(ONE,sub(div(mul(C,z),d),mul(TWO,square(z)))),om=mul(k,root(D));
    const p2=div(mul(z,mul(j0,square(j0))),mul(d,D));
    const q2=square(d),q1=mul(TWO,sub(mul(z,q2),mul(C,d)));
    const q0=sub(add(add(square(C),mul(sub(D,ONE),q2)),mul(TWO,mul(z,q1))),mul(square(z),q2));
    for(const c of on){
      const j=sub(C,mul(d,c)),h=sub(c,z),Q=add(q0,mul(c,add(q1,mul(q2,c)))),r=root(Q);
      const dr=div(add(q1,mul(TWO,mul(q2,c))),mul(TWO,r)),zbar=div(r,j);
      const a=div(mul(k,mul(sub(ZERO,h),zbar)),j);
      if(c[0]<=rat(-15,100)[1])signedMeridian(div(mul(h,r),mul(k,D)),c,D);
      const b=mul(Kmax,add(zbar,div(mul(h,add(dr,mul(d,zbar))),j)));
      test(j,c,Kmax,a,b,div(mul(p2,square(om)),square(square(j))));count++;
    }
    for(const c of off)for(const j of jj){
      const j2=square(j),zp=sub(ZERO,root(sub(sub(ONE,div(p2,j2)),div(sub(ONE,square(c)),D))));
      signedMeridian(div(mul(j,zp),om),c,D);
      const a=div(mul(sub(ZERO,om),zp),j),q=div(mul(p2,om),mul(j,j2));
      for(const kk of [ZERO,Kmax]){
        const b=div(sub(div(mul(c,kk),root(D)),q),zp);test(j,c,kk,a,b,div(mul(p2,square(om)),square(j2)));count2++;
      }
    }
  }
  return {regularPlateauBoxes:count,otherArcAndFaceEndpointBoxes:count2,oneDiagonalLower:Number(best)/Number(unit),twoDeterminantsLower:Number(best2)/Number(unit),farMeridianSignedMargin:Number(meridian)/Number(unit)};
}
if(typeof module!=='undefined')module.exports=proveOpenHuScrewFocal;
if(typeof module!=='undefined'&&require.main===module)console.log(proveOpenHuScrewFocal());