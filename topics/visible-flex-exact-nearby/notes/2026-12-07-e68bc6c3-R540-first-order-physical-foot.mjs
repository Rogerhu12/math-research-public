// Outward fixed-point computation for the real R540 foot comparison.
export function narrowModerateLocks() {
  const Q=1n<<160n;
  function fraction(s){const [a,b='']=String(s).split('.');return [BigInt(a+b),10n**BigInt(b.length)];}
  const up=(a,b)=>(a+b-1n)/b;
  const hi=s=>{const [a,b]=fraction(s);return up(a*Q,b);};
  const lo=s=>{const [a,b]=fraction(s);return a*Q/b;};
  const mul=(a,b)=>up(a*b,Q), div=(a,b)=>up(a*Q,b);
  const times=(...terms)=>terms.reduce(mul,Q);
  function isqrt(n){let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}}
  const rootlo=a=>isqrt(a*Q),roothi=a=>isqrt(a*Q)+1n;
  const show=n=>({q160Upper:n.toString(),upper:Number(n)/Number(Q)*(1+Number.EPSILON)});
  const W=lo('.63144'),sw=rootlo(W),z=hi('.663'),zz=hi('.3461'),u=hi('.464'),B=lo('.3879'),w=lo('.9987');
  const c0=div(hi('1.143'),B),c1=div(roothi(hi('4.42428')),w*B/Q);
  const uc=mul(u,c0)+times(hi('.39'),z,c1),zc=mul(z,c0)+mul(zz,c1);
  const e=hi('1.016'),a=hi('.000000000002436718'),ratio=hi('1.000000002');
  const x0=div(hi('.00014134'),lo('10004.86')),slope=div(hi('1021.54'),lo('10004.86'));
  const h=hi('.015625'),l=hi('.21875'),hl=mul(h,l),hl2=mul(hl,hl),hl3=mul(hl,hl2);
  const dShell=roothi(up(4n*hl3,3n));const wShell=lo('1.58162499');
  const rows=[];
  for(const [m,p,v,alpha,beta,g,background] of [[3,'.00000000002047814','.000000000002849424','.00876716','.894578','2.208114','.0000000003023725'],[7,'.00000000001857430','.000000000002650316','.00875515','.894570','2.208064','.0000000002922868']]){
    const grad=hi(p),amp=hi(v)+hi('.00000000008959390');
    const terminal=div(mul(Q+e,a),sw);
    const bulk=div(mul(amp,z),W)+mul(grad,div(uc,sw)+div(mul(hi('1.512'),z),W))
       +mul(a,div(mul(hi('8.153'),u),B*sw/Q)+div(mul(hi('1.512'),zc),W));
    const base=terminal+mul(e,bulk);
    const offset=mul(ratio,base+mul(hi('.00678949'),x0));
    const y=div(mul(ratio,offset),lo('.00074838'));
    const x=x0+mul(slope,y),S=x+y;
    const dC=div(BigInt(3*m)*a+grad,w),dW=2n*(amp+mul(hi('1.512'),grad)+mul(hi('.513'),a));
    if(div(dC,B)+div(dW,W)>hi('.0000000019'))throw Error('terminal comparison');
    const cost=mul(hi(alpha),dShell)+mul(hi('1.000000001'),2n*(mul(hi(beta),hl2)+mul(hi(g),hl3)));
    const weak=hi(background)+mul(cost,S);
    const strong=div(times(hi('1.5928'),hi('1.5928'),hi('.000000002887'))+mul(S,hi(alpha)+mul(hi('1.025513'),hl)+mul(hi(g),hl2)),wShell*wShell/Q);
    rows.push({m,QFoot:show(base),first:show(x),second:show(y),sum:show(S),logRadius:show(mul(S,hl2)),derivative:show(mul(S,hl)),weak:show(weak),onSupportProjectedStrong:show(strong)});
  }
  return rows;
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('first-order-physical-foot.mjs'))console.log(JSON.stringify(narrowModerateLocks(),null,2));