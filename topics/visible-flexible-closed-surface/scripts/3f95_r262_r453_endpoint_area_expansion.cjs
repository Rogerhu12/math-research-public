"use strict";
// Exact rational consequences of the R453 and R456 bounds on their common
// physical family. The scalar itself is the quotient of the actual areas.
const physical = "56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e";
const metric = "03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8";
function gcd(x,y) { while (y) [x,y]=[y,x%y]; return x<0n?-x:x; }
function ratio(n,d=1n) {
  if (d===0n) throw new RangeError("zero rational denominator");
  if (d<0n) { n=-n; d=-d; }
  const g=gcd(n,d); return [n/g,d/g];
}
function decimal(s) {
  const sign=s[0]==="-"?-1n:1n;
  const [integer,fraction=""]=s.replace(/^-/,"").split(".");
  return ratio(sign*BigInt(integer+fraction),10n**BigInt(fraction.length));
}
function add([a,b],[c,d]) { return ratio(a*d+b*c,b*d); }
function sub([a,b],[c,d]) { return ratio(a*d-b*c,b*d); }
function mul([a,b],[c,d]) { return ratio(a*c,b*d); }
function div([a,b],[c,d]) { return ratio(a*d,b*c); }
function compare(a,b) { const n=a[0]*b[1]-b[0]*a[1]; return n<0n?-1:n>0n?1:0; }
function digits(x,places,upward) {
  const power=10n**BigInt(places);
  const n=x[0]*power, d=x[1];
  let z=n/d;
  if (n%d!==0n && ((upward&&n>0n)||(!upward&&n<0n))) z+=upward?1n:-1n;
  const sign=z<0n?"-":"";
  const s=(z<0n?-z:z).toString().padStart(places+1,"0");
  return sign+s.slice(0,-places)+"."+s.slice(-places);
}
function certificate() {
  const one=ratio(1n);
  const D=decimal("3.6685086914405443"), reach=decimal("0.367");
  const oldMaterial=ratio(186793742596199075802507n,10n**24n);
  const chord=decimal("0.00007187");
  const L=decimal("0.0039060547805734"), U=decimal("0.0048320357126238");
  const loArea=add(one,decimal("-0.0000166264208359750"));
  const hiArea=add(one,decimal("-0.0000144890881329538"));
  const klo=div(one,hiArea), khi=div(one,loArea);
  const slo=decimal("1.0000072445"), shi=decimal("1.000008314");
  if (compare(loArea,ratio(0n))<=0 || compare(loArea,hiArea)>0 || compare(hiArea,one)>=0 ||
      compare(mul(slo,slo),klo)>=0 || compare(mul(shi,shi),khi)<=0) {
    throw new Error("endpoint area and scale brackets disagree");
  }
  const growth=sub(shi,one), rmsFactor=decimal("0.578");
  if (compare(mul(ratio(3n),mul(rmsFactor,rmsFactor)),one)<=0) throw new Error("RMS factor");
  const material=sub(oldMaterial,mul(mul(rmsFactor,D),growth));
  const endpointChord=sub(chord,mul(D,growth));
  const lowerGram=sub(one,mul(khi,sub(one,L)));
  const upperGram=sub(mul(khi,add(one,U)),one);
  if (compare(endpointChord,ratio(0n))<=0 || compare(mul(ratio(10n),reach),D)<=0 ||
      compare(mul(ratio(20n),material),D)<=0 || compare(lowerGram,decimal("0.000001"))<=0) {
    throw new Error("global comparison failed");
  }
  return {original_physical:physical,frozen_metric:metric,
    endpoint_squared_scale:[digits(klo,17,false),digits(khi,17,true)],
    endpoint_scale:[digits(slo,12,false),digits(shi,12,true)],
    minimum_all_time_reach:digits(reach,12,false),
    minimum_reach_over_initial_diameter:digits(div(reach,D),12,false),
    minimum_material_displacement:digits(material,12,false),
    minimum_material_ratio:digits(div(material,D),12,false),
    minimum_identified_endpoint_chord_change:digits(endpointChord,12,false),
    same_g_complete_gram:[digits(lowerGram,14,false),digits(upperGram,14,true)],
    terminal_to_initial_area_ratio:"1"};
}
if (typeof module!=="undefined") module.exports={certificate};
if (typeof require!=="undefined" && require.main===module) console.log(JSON.stringify(certificate()));
