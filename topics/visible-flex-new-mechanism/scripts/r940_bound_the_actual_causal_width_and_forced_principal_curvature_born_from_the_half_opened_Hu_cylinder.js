// Bounds on the first unchanging near-side characteristic sector.
function huRationals(){
 function gcd(a,b){return b?gcd(b,a%b):a<0n?-a:a;}
 function rat(a,b=1){let x=BigInt(a),y=BigInt(b);if(y<0){x=-x;y=-y;}const d=gcd(x,y);return [x/d,y/d];}
 function add(a,b){return rat(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);}
 function mul(a,b){return rat(a[0]*b[0],a[1]*b[1]);}
 function neg(a){return [-a[0],a[1]];}
 function sq(a){return mul(a,a);}
 function less(a,b){return a[0]*b[1]<b[0]*a[1];}
 function power(a,n){let ans=rat(1);while(n--)ans=mul(ans,a);return ans;}
 function bin(n,k){let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n+1-j)/BigInt(j);return a;}
 function B8(x){let val=rat(0),y=add(rat(1),neg(x));for(let i=8;i<=15;i++)val=add(val,mul(rat(bin(15,i)),mul(power(x,i),power(y,15-i))));return val;}
 return {rat,add,mul,neg,sq,less,B8};
}
function certifyHuNearCharacteristicSector(){
 const {rat,add,mul,neg,sq,less,B8}=huRationals();
 const x=rat(53,100),length=mul(x,mul(rat(3,25),rat(355,113))),k=rat(997,310),R=rat(270259,1000000),rate=x=>mul(rat(25,7),B8(x)),cap=rate(x);
 let theta=rat(0);for(let i=1;i<=8;i++)theta=add(theta,mul(mul(length,rat(1,8)),rate(mul(x,rat(i,8)))));
 const cosLower=add(rat(1),neg(mul(rat(1,2),sq(theta)))),rateLower=mul(mul(mul(rat(2),R),cap),cosLower);
 const waveTop=mul(sq(length),mul(k,cap)),waveBottom=mul(sq(k),add(rat(1,4),neg(sq(theta))));
 if(!less(theta,rat(11618,100000))||!less(rat(11379,10000),rateLower)||
   !less(rat(0),waveBottom)||!less(waveTop,mul(sq(rat(33355,100000)),waveBottom)))throw Error('near-side sector estimate failed');
 return {birthOrder:8,relativeStation:'53/100',thetaUpper:'0.11618',principalRatioLower:'1.1379',characteristicSideUpper:'0.33355',initialHalfWidth:'0.4'};
}
function certifyHuNearCurvatureBand(){
 const {rat,add,mul,neg,sq,less,B8}=huRationals();
 function reciprocal(a){if(a[0]<=0n)throw Error('nonpositive divisor');return rat(a[1],a[0]);}
 function isqrt(x){if(x===0n)return 0n;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){const b=(a+x/a)/2n;if(b>=a)return a;a=b;}}
 const unit=1000000000000n;
 function sqrtUp(x){const floor=isqrt((unit*unit*x[0])/x[1]);return rat(floor+1n,unit);}
 const x=rat(63,100),piUp=rat(355,113),L=mul(rat(3,25),piUp),dv=mul(mul(x,L),rat(1,64));
 const k=rat(997,310),b=rat(7,25),R=rat(270259,1000000);
 const low=mul(k,rat(1,4)),high=mul(k,rat(3,4));
 let angle=rat(0),travel=rat(0),cap=rat(0);
 for(let j=1;j<=64;j++){
  cap=mul(B8(mul(x,rat(j,64))),reciprocal(b));angle=add(angle,mul(dv,cap));
  const denominator=add(sq(low),neg(sq(mul(k,angle))));
  travel=add(travel,mul(dv,sqrtUp(mul(mul(k,cap),reciprocal(denominator)))));
 }
 const cosLo=add(rat(1),neg(mul(rat(1,2),sq(angle))));
 const lower=mul(mul(mul(mul(R,k),cap),cosLo),reciprocal(high));
 let Bprime=rat(8*6435);for(let j=0;j<7;j++)Bprime=mul(Bprime,rat(23,100));
 if(!less(rat(3,2),Bprime)||!less(angle,rat(192424,1000000))||
    !less(travel,rat(392558,1000000))||!less(rat(107527,100000),lower))throw Error('band comparison failed');
 return {kappaRelativeMinimum:'1/4',kappaRelativeMaximum:'3/4',station:'63/100',angleUpper:'0.192424',sideTravelUpper:'0.392558',principalRatioLower:'1.07527'};
}
function certifyHuUniformTiltAtCrossing(){
 const {rat,add,mul,neg,sq,less,B8}=huRationals();
 const x=rat(67,100),dv=mul(mul(rat(355,113),rat(3,25)),mul(x,rat(1,64)));
 const R=rat(270259,1000000),k=rat(997,310),h=mul(k,rat(1,2));
 const inv=a=>{if(a[0]<=0n)throw Error('nonpositive denominator');return rat(a[1],a[0]);};
 const unit=1000000000000n;
 function sqrtUp(a){const z=unit*unit*a[0]/a[1];if(z===0n)return rat(1n,unit);let j=1n<<BigInt(Math.ceil(z.toString(2).length/2));for(;;){const u=(j+z/j)/2n;if(u>=j)return rat(j+1n,unit);j=u;}}
 const M2=mul(h,add(inv(R),neg(h))),M=sqrtUp(M2);
 let theta=rat(0),J=rat(1),loss=rat(0),cap=rat(0);
 for(let i=1;i<=64;i++){
  cap=mul(rat(25,7),B8(mul(x,rat(i,64))));theta=add(theta,mul(dv,cap));
  J=add(J,mul(dv,mul(k,theta)));
  const d=add(sq(h),neg(sq(mul(k,theta))));
  const speed=add(mul(rat(2),sqrtUp(mul(k,cap))),M);
  loss=add(loss,mul(dv,mul(speed,sqrtUp(inv(d)))));
 }
 const cos=add(rat(1),neg(mul(rat(1,2),sq(theta)))),c2=mul(mul(k,cap),mul(cos,inv(J)));
 const numerator=mul(R,add(c2,neg(M2))),denominator=sqrtUp(add(sq(h),mul(M2,add(rat(1),neg(inv(sq(J)))))));
 const rate=mul(numerator,inv(denominator));
 if(!less(loss,rat(719521,1000000))||!less(rat(104063,100000),rate)||!less(theta,rat(241,1000))||!less(J,rat(10384,10000)))throw Error('tilted cylinder comparison failed');
 return {relativeStation:'67/100',totalInwardWidthLossUpper:'0.719521',principalRatioLower:'1.04063',angleUpper:'0.241',Jupper:'1.0384'};
}
if(typeof module!=='undefined'){module.exports=certifyHuNearCharacteristicSector;module.exports.curvatureBand=certifyHuNearCurvatureBand;module.exports.oblique=certifyHuUniformTiltAtCrossing;if(require.main===module)console.log(certifyHuNearCharacteristicSector(),certifyHuNearCurvatureBand(),certifyHuUniformTiltAtCrossing());}
