"use strict";
// Rational signed-support comparison for the R414 endpoint frames.
function bound(){
 const n=203n,d=2500n,D=5040n*d**7n;
 function term(k,f){return (D/(f*d**BigInt(k)))*n**BigInt(k);}
 const sinLo=term(1,1n)-term(3,6n)+term(5,120n)-term(7,5040n);
 const cosDefHi=term(2,2n)-term(4,24n)+term(6,720n);
 const lower=704591450000n*sinLo-228056473465n*cosDefHi,den=D*10n**12n;
 const diameterNum=110577112168138856n,diameterDen=10n**17n;
 if(lower*10n**8n<=5639854n*den)throw Error("held displacement");
 if(lower*diameterDen*10n**7n<=510038n*den*diameterNum)throw Error("held ratio");
 if(2219998n*diameterDen*10n**8n<=20076469n*10n**7n*diameterNum)throw Error("held patch ratio");
 return {supportNumerator:String(lower),supportDenominator:String(den),diameterNumerator:String(diameterNum),diameterDenominator:String(diameterDen)};
}
if(require.main===module)console.log(JSON.stringify(bound()));
module.exports={bound};
