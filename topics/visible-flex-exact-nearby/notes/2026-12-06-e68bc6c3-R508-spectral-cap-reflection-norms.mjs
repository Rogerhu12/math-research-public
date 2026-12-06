const U=10n**18n;
const ceil=(p,q)=>(p+q-1n)/q;
function price(n,a,b,e){
 const d_n=b-a,mid2=a+b;
 if(d_n*U>=2n*mid2*e)throw Error('target reflection estimate exceeds its permitted bound');
 // 1.415 > sqrt(2); integer dimensions of a and b cancel in this line.
 const uniform=ceil(2n*e*1000n*U,1000n*U-1415n*e);
 return {side:n,scaledTargetE:ceil(d_n*U,2n*mid2).toString(),scaledInputTolerance:e.toString(),scaledWholeReflectionUpper:uniform.toString()};
}
export function spectralCapReflections(){
 const rows=[price('south',4465221n,4473178n,446000000000000n),price('north',3007311n,3011931n,384000000000000n)];
 if(BigInt(rows[0].scaledWholeReflectionUpper)>=893000000000000n||BigInt(rows[1].scaledWholeReflectionUpper)>=769000000000000n)throw Error('stated all-angle prices do not follow');
 return {status:'Exact rational verification of both all-angle cap reflection errors in the R508 spectral impedances',physicalState:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',angularOrder:1120,scale:U.toString(),rows};
}
