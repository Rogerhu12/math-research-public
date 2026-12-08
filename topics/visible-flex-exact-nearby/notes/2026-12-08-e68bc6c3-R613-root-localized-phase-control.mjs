/* R613. Directed decimal arithmetic on the root-relative control coordinate. */
const Q=10n**56n;
function dec(x){
  const [whole,part='']=String(x).split('.');
  if(part.length>56)throw Error('precision');
  return BigInt(whole)*Q+BigInt(part.padEnd(56,'0'));
}
const down=(a,b)=>a*b/Q, up=(a,b)=>(a*b+Q-1n)/Q;
const invUp=(a,b)=>(a*Q+b-1n)/b;
const check=(x,s)=>{if(!x)throw Error(s)};
function price(){
  const e=Q/(2n**54n),sqe=Q/(2n**27n);
  check(e*(2n**54n)===Q && sqe*(2n**27n)===Q,'exact root-relative width');
  const one=Q,piUpper=dec('3.141593');
  const pow2=x=>up(x,x);
  // Uniform R603 root-clock bounds; no floating subtraction at the root.
  const p1=dec('.94280'),p7=dec('.37463');
  check(up(pow2(p1),dec('1.125'))<one && up(pow2(p7),dec('7.125'))<one,'support radicals');
  const lo=dec('.66110'),hi=dec('.66540');
  check(up(pow2(lo),dec('2.288'))<one && down(down(hi,hi),dec('2.259'))>one,'clock radicals');
  const transport=dec('.000000000001');
  check(up(16000n*e,one)<transport,'exponential majorant');
  const singular=down(down(p1+p7,lo),one-transport)-up(hi,one+transport);
  // Q times regular metric velocity: |gamma'| coefficient <110,
  // |gamma| coefficient <2100.  |psi'|<=1, |psi|<=3.
  const regularCoeff=2n*8n*up(one+transport,110n*one+6300n*e);
  const regular=up(regularCoeff,up(e,sqe)); // factor out sqrt(epsilon)
  const direct=down(singular-regular,(9n*Q*Q)/(6n*piUpper));
  const residual=up(up(dec('4094536292'),dec('600')),up(200n*one,e));
  const gap=down(direct-residual,sqe);
  check(gap>dec('.000000000527'),'positive full pivot');
  const mu=dec('.000000000527'),K=dec('4094536292'),m=dec('600');
  const g=up(200n*e,sqe);
  const zeta=invUp(one+up(m,K),mu);
  const field=up(K,one+up(g,zeta));
  const augmented=zeta+field;
  check(augmented<4680000000000000000000n*Q,'augmented inverse');
  const out=v=>Number(v)/Number(Q);
  return {epsilon:'2^-54',unitLoadUpper:out(g),signedKernelLower:out(singular),
    directPerSqrtWidthLower:out(direct),feedbackPerSqrtWidthUpper:out(residual),
    fullPivotLower:out(gap),parameterInverseUpper:out(zeta),fullInverseUpper:out(augmented)};
}
console.log(JSON.stringify(price()));
