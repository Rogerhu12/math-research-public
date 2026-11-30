'use strict';
// Count every angular cell, including any for which interval area tests fail.
function start(K) {
  let count=0, norm=0, mixed=0;
  function upperRoot(x) {
    if(!Number.isFinite(x[1])||x[1]<0)throw Error('Invalid nonnegative squared-size interval');
    const high=K.ball(Math.sqrt(x[1])+1e-6,Math.sqrt(x[1])+1e-6)[1];
    if(K.sq(K.pt(high))[0]<x[1])throw Error('Size square root did not verify');
    return K.pt(high);
  }
  function addCell(j,p,b) {
    if(j!==count)throw Error('Size ledger omitted or repeated an angular cell');
    let n,m;
    if(b&&b[2]>=0&&Number.isFinite(b[4])&&Number.isFinite(b[5])) {
      n=b[4];m=b[5];
    }else{
      // A doubtful normal still has a genuine interval enclosure for the physical position.
      const rho2=K.add(K.sq(p[0]),K.sq(p[1]));
      const rho=upperRoot(rho2),z=K.pt(Math.max(-p[2][0],p[2][1]));
      n=upperRoot(K.add(rho2,K.sq(z)))[1];
      m=upperRoot(K.add(K.sq(K.add(K.dec(2.194),rho)),K.sq(K.add(K.dec(.233),z))))[1];
    }
    if(!(n>=0&&m>=0&&Number.isFinite(n)&&Number.isFinite(m)))throw Error('Nonfinite physical size');
    norm=Math.max(norm,n);mixed=Math.max(mixed,m);count++;
  }
  function finish(expected){
    if(count!==expected||expected<=0)throw Error('Incomplete angular size ledger');
    return [count,norm,mixed];
  }
  return {addCell,finish};
}
module.exports={start};
