// Upper arithmetic for the R540 measure-data propagator. All inputs here
// are decimal majorants or minorants from the cited material certificates.
export function physicalRiemannBound() {
  const S=1n<<160n;
  function dec(s,down=false) { const [a,b='']=String(s).split('.'); const d=10n**BigInt(b.length), n=BigInt(a+b)*S; return (n+(down?0n:d-1n))/d; }
  const up=(a,b)=>(a+b-1n)/b, mul=(a,b)=>up(a*b,S),div=(a,b)=>up(a*S,b);
  function root(a) { const n=a*S; let x=1n<<BigInt(Math.ceil(n.toString(2).length/2)); while(true){ const y=(x+n/x)/2n; if(y>=x)return x*x===n?x:x+1n; x=y; } }
  function exp(a) { const t=up(a,64n); if(t>S/2n)throw Error('range');let term=S,sum=S;for(let k=1;k<=48;k++){term=up(mul(term,t),BigInt(k));sum+=term;}sum+=2n*up(mul(term,t),49n);for(let k=0;k<6;k++)sum=mul(sum,sum);return sum; }
  const item=x=>({q160:String(x),upper:(Number(x)+Math.abs(Number(x))*Number.EPSILON)/Number(S)});
  const b=dec('.387',true),W=dec('.63',true),w=dec('.995',true),p=dec('3.64'),grad=dec('2.106'),M=dec('1.143'),w2=dec('2.969');
  const z=dec('.663'),z2=dec('.3461'),ell=dec('2.74',true),F=mul(dec('.00020518'),dec('.018'))+mul(dec('.000000021'),dec('1.561'));
  const FInv=mul(dec('.00020518'),dec('.396'))+mul(dec('.000000021'),dec('5.141'));
  const g=dec('.464')+div(mul(2n*grad,z2),mul(w,b)-1n)+div(mul(2n*p,F),mul(W,b)-1n);
  const c=div(M,b),sqrtWlower=root(W)-2n;
  const drift=div(mul(mul(2n*grad,root(S+mul(c,c))),z),sqrtWlower);
  const wplus=mul(dec('2.74'),exp(dec('.015657'))),wminus=div(2n*exp(dec('.385036')),mul(ell,b)-1n);
  const source=div(mul(mul(3n*w2,exp(dec('.385036'))),FInv),mul(mul(ell,b)-1n,W)-1n);
  const L=up(g+drift,2n)+mul(wplus>wminus?wplus:wminus,z)+source;
  const badS=dec('2.932'),badN=dec('4.030'),zmax=dec('3.10'),zs=dec('.395');
  const a=mul(zmax,exp(badS)),d=mul(zmax,exp(badN)),both=mul(zs,exp(badS+badN)),max=a>d?a:d;
  const ratio=root(div(mul(dec('1.723'),dec('4.42428')),mul(w,W)-1n));
  const C=up(mul(mul(ratio,exp(L)),max>both?max:both),2n);
  return {state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',objects:['R540 m=3','R540 m=7'],integralAbsG:item(g),integralAngularDrift:item(drift),massSource:item(source),residualLogGain:item(L),weightedVariationFactor:item(both),kernelConstant:item(C)};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('complete-riemann-kernel.mjs'))console.log(JSON.stringify(physicalRiemannBound(),null,2));