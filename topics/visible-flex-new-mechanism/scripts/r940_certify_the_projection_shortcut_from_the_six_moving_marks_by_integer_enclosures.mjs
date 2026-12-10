// Integer-enclosure certificate for a projection shortcut between two panel tips.
// All scalar bounds use millionths. Every integer below is smaller than 2^53.
// Run with node. No data or network dependencies.
function certificate() {
  const U=1000000,N=256;
  function check(x){if(!x)throw Error("integer certificate")}
  function down(n,d) {
    check(Number.isSafeInteger(n)&&Number.isSafeInteger(d)&&d>0);
    let q=Math.floor(n/d);
    while(q*d>n)q--;
    while((q+1)*d<=n)q++;
    return q;
  }
  const up=(n,d)=>-down(-n,d);
  function length(x,y,ceil) {
    const n=x*x+y*y;
    check(Number.isSafeInteger(n));
    let k=Math.floor(Math.sqrt(n));
    while(k*k>n)k--;
    while((k+1)*(k+1)<=n)k++;
    return k+Number(ceil&&k*k<n);
  }
  const a=[U,992000,970000,935000,870000,800000,666600,400000,0],
        z=[0,220000,480000,694000,920000,1044000,1234000,1304000,1304000];
  const top=1511000,bot=1509000,Z=3615000,cl=76000,ch=85000,pl=996000,ph=998000;
  let maxD=0,maxLine=0,maxPrefix=0,minHeight=10*U;
  for(let lo=921000;lo<1011000;lo+=1000) {
    const hi=lo+1000;
    // A/r and 2Z/r in normalized coordinates
    const Al=down(bot*U,hi),Ah=up(top*U,lo),W=down(2*Z*U,hi)+2*cl;
    let sum=0;
    for(let i=0;i<8;i++) {
      const dz=z[i+1]-(i?z[i]:-ch);
      const full=length(up((a[i]-a[i+1])*top,U),up(dz*hi,U),true);
      let part=0;
      for(let j=0;j<N;j++) {
        const interp=(l,h,n)=>l*N+(h-l)*n;
        const al=down(interp(a[i],a[i+1],j+1),N),ah=up(interp(a[i],a[i+1],j),N);
        const zl=down(interp(i?z[i]:-ch,z[i+1],j),N),zh=up(interp(i?z[i]:-cl,z[i+1],j+1),N);
        const dxl=down((U-ah)*Al,U),dxh=up((U-al)*Ah,U);
        const outside=length(Math.max(Math.abs(pl-dxh),Math.abs(ph-dxl)),Math.max(Math.abs(zl),Math.abs(zh)),true)-U;
        const inside1=length(dxh+ph,zh+2*ch,true)-U;
        const inside2=9*U-length(down((U+al)*Al,U)-ph,W+zl,false);
        const D=Math.max(0,outside,Math.min(inside1,inside2));
        check(D<U);
        maxD=Math.max(maxD,D);
        // Projected length per cell in millionths times N.
        part+=up(full*U,U-D);
        if(i>=6) {
          const delta=cl+zl-D;
          minHeight=Math.min(minHeight,Z+down(delta*(delta<0?hi:lo),U));
        }
      }
      sum+=up(part,N);
      if(i===5)maxPrefix=Math.max(maxPrefix,sum);
    }
    maxLine=Math.max(maxLine,2*sum);
  }
  return {maxD,maxLine,maxPrefix,minHeight};
}
const record=certificate();
if(record.maxD>=600000||record.maxLine>=7690000||record.maxPrefix>=2296000||record.minHeight<=4467000)throw Error("projection bounds");
console.log(record);
