// Bounds on the first unchanging near-side characteristic sector.
function certifyHuNearCharacteristicSector(){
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
 const x=rat(53,100),length=mul(x,mul(rat(3,25),rat(355,113))),k=rat(997,310),R=rat(270259,1000000),rate=x=>mul(rat(25,7),B8(x)),cap=rate(x);
 let theta=rat(0);for(let i=1;i<=8;i++)theta=add(theta,mul(mul(length,rat(1,8)),rate(mul(x,rat(i,8)))));
 const cosLower=add(rat(1),neg(mul(rat(1,2),sq(theta)))),rateLower=mul(mul(mul(rat(2),R),cap),cosLower);
 const waveTop=mul(sq(length),mul(k,cap)),waveBottom=mul(sq(k),add(rat(1,4),neg(sq(theta))));
 if(!less(theta,rat(11618,100000))||!less(rat(11379,10000),rateLower)||
   !less(rat(0),waveBottom)||!less(waveTop,mul(sq(rat(33355,100000)),waveBottom)))throw Error('near-side sector estimate failed');
 return {birthOrder:8,relativeStation:'53/100',thetaUpper:'0.11618',principalRatioLower:'1.1379',characteristicSideUpper:'0.33355',initialHalfWidth:'0.4'};
}
if(typeof module!=='undefined'){module.exports=certifyHuNearCharacteristicSector;if(require.main===module)console.log(certifyHuNearCharacteristicSector());}
