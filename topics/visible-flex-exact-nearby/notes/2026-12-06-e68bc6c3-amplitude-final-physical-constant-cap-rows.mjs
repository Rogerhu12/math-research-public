/** Exact rational prices for the genuine scalar constant applied to both
 * polar Dirichlet graphs at R494. All starting chart data are directed
 * bounds from R484 and the final cap-energy certificate.
 */
const R=(n,d=1n)=>[BigInt(n),BigInt(d)],add=(a,b)=>R(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),
 sub=(a,b)=>R(a[0]*b[1]-a[1]*b[0],a[1]*b[1]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),
 lt=(a,b)=>a[0]*b[1]<a[1]*b[0],sq=a=>mul(a,a),ceil=(a,b)=>(a+b-1n)/b;
function dec(x){const [a,b='']=x.split('.');return R(BigInt((a||'0')+b),10n**BigInt(b.length));}
function fmt(a,up=true,n=18){
 const T=10n**BigInt(n),v=up?ceil(a[0]*T,a[1]):a[0]*T/a[1],s=v.toString().padStart(n+1,'0');
 return s.slice(0,-n)+'.'+s.slice(-n);
}
export function realConstantCapTraces(){
 const one=R(1),maxC=dec('.00000001'),dc=div(maxC,mul(dec('.99919'),dec('2.09'))),margin=dec('.00000000480');
 if(!lt(dc,margin))throw Error('cap mean movement');
 // Exact truncated exponential, including the whole positive remainder.
 let e=one,term=one;for(let j=1;j<=30;j++){term=mul(term,R(4,j));e=add(e,term);}
 const up=add(e,div(mul(term,R(4,31)),sub(one,R(4,32))));
 if(!lt(dec('.01831563'),div(one,up))||!lt(div(one,e),dec('.01831565')))throw Error('southern radius');
 const cap=(name,d0lo,d0hi,xlo,xhi,zlo,zhi,T0,tLo,tHi,shapeFee)=>{
   const dlo=sub(dec(d0lo),margin),dhi=add(dec(d0hi),margin),Rlo=div(mul(sq(dec(xlo)),dec(zlo)),dhi),
    Rhi=div(mul(sq(dec(xhi)),dec(zhi)),dlo),meanLo=mul(dec('.999'),Rlo),
    meanHi=div(mul(dec('1.001'),Rhi),dec('.9997')),angHi=mul(dec('.00027'),Rhi),
    tmax=mul(dec(T0),div(dec(d0lo),dlo));
   if(!lt(dec(tLo),meanLo)||!lt(meanHi,dec(tHi))||!lt(angHi,dec(shapeFee))||
       !lt(tmax,dec('.00296745'))||!lt(div(dec(xhi),dlo),dec('.02')))throw Error('cap graph budget '+name);
   return {meanDerivativeMagnitude:[fmt(meanLo,false),fmt(meanHi)],weightedDNonconstantUpper:fmt(angHi),
     weightedNonconstantUpper:fmt(div(angHi,R(3))),shiftedTraceTUpper:fmt(tmax),
     uniformMeanCapValueCauchyChange:fmt(mul(maxC,meanHi)),uniformNonconstantCauchyChange:fmt(div(mul(maxC,angHi),R(3)))};
 };
 const energyLo=mul(dec('.1434297179'),sq(dec('2.10326932'))),
  energyHi=mul(dec('.1434301499'),sq(dec('2.10326933')));
 if(!lt(sq(dec('.6343')),mul(dec('.99995'),sq(energyLo)))||!lt(energyHi,dec('.634689')))throw Error('northern cut curvature ratio');
 return {state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',maxAbsoluteScalarConstant:'0.00000001',
    centerMagnitudeChange:fmt(dc),south:cap('south','2.10317548','2.10317550','.01831563','.01831565','.998','.998','.001181174','.00015902','.00015940','.00000004298'),
    north:cap('north','2.10326932','2.10326933','.0097332741','.0097333034','.6343','.634689','.000139510','.00002854','.00002863','.000000007719')};
}
