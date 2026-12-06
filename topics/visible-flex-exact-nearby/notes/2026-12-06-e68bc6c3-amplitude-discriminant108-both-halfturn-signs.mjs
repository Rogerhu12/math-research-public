/** Inhomogeneous half-turn arithmetic at the actual discriminant-108 target. */
const ONE=1n<<160n,FD=(x,y)=>{if(y<0n)return FD(-x,-y);return x<0n&&x%y?x/y-1n:x/y;},CD=(x,y)=>-FD(-x,y);
function isqrt(x){let s=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){const v=(s+x/s)>>1n;if(v>=s)return s;s=v;}}
const y=isqrt(3n*ONE*ONE),A=1693n,hlo=FD(-1114n*ONE+3n*y,A),hhi=CD(-1114n*ONE+3n*(y+1n),A);
export function halfTurnDoubleSign(){
 let nearestPlus=null,nearestMinus=null,tests=0;
 const lo=FD(695n*ONE,1000n),hi=CD(705n*ONE,1000n);
 for(let j=1n;j<200n;j++){
  const g=FD(2n*j*hlo,ONE);for(let a=g-3n;a<=g+4n;a++)if(a%2n){const x=j*(j*hlo-a*(ONE/2n)),X=j*(j*hhi-a*(ONE/2n));
   function distance(l,r){if(l<=0n&&r>=0n)return 0n;return l>0n?l:-r;}
   const dp=distance(x+lo,X+hi),dm=distance(x-hi,X-lo);
   if(!nearestPlus||dp<nearestPlus[0])nearestPlus=[dp,Number(j),Number(a)];if(!nearestMinus||dm<nearestMinus[0])nearestMinus=[dm,Number(j),Number(a)];
   tests++;
  }
 }
 if(nearestPlus[0]*1000n<=93n*ONE||nearestMinus[0]*1000n<=38n*ONE)throw Error('finite half-turn gap');
 const squareRoot=isqrt(108n*ONE*ONE);
 // If |x+b|<.093 then x∈(-.798,-.602); the represented N lies strictly in (25,37).
 if(4n*squareRoot*602n<=25n*ONE*1000n||
   4n*(squareRoot+1n)*798n*1000n*40000n+4n*A*798n**2n*ONE>=37n*ONE*1000n**2n*40000n)throw Error('positive branch normalization');
 // If |x-b|<.038 then x∈(.657,.743), giving -31<N<-27 for j>=200.
 if(4n*(squareRoot+1n)*743n>=31n*ONE*1000n||
   -4n*squareRoot*657n*1000n*40000n+4n*A*743n**2n*ONE>=-27n*ONE*1000n**2n*40000n)throw Error('negative branch normalization');
 for(let t=1;t<36;t+=2)for(let j=0;j<36;j++){
  const n=(1693*t*t+4456*j*t+2932*j*j)%36;if(n%4!==1||![0,1,4,7].includes(n%9))throw Error('local norm class');}
 return{target:'1693x²+2228x+733, larger root',turn:'half integer',bInterval:[.695,.705],bounds:{plus:.093,minus:.038},
  finiteTests:tests,firstPlus:{j:nearestPlus[1],t:nearestPlus[2],q160Lower:String(nearestPlus[0])},firstMinus:{j:nearestMinus[1],t:nearestMinus[2],q160Lower:String(nearestMinus[0])},
  largeIndexNormIntervals:{positive:[25,37],negative:[-31,-27]},infinityBegins:200};
}

/** All four Maslov classes, conditional on a narrower measured first-phase box. */
export function fourQuarterGaps(){
 const lo=FD(69885n*ONE,100000n),hi=CD(70050n*ONE,100000n),root=isqrt(108n*ONE*ONE),
  cuts=[{start:1,end:199,fee:12n},{start:200,end:1023,fee:300n}];
 const bins=[];
 function dist(l,r){return l>0n?l:r<0n?-r:0n;}
 for(const cut of cuts){let nearest=[1n<<300n,0,0,0],tests=0;for(let j=BigInt(cut.start);j<=BigInt(cut.end);j++){
  const center=FD(4n*j*hlo,ONE);for(let t=center-4n;t<=center+5n;t++){
   const x=j*(j*hlo-t*(ONE/4n)),X=j*(j*hhi-t*(ONE/4n));
   for(const f of [1,-1]){const d=f===1?dist(x+lo,X+hi):dist(x-hi,X-lo);if(d<nearest[0])nearest=[d,Number(j),Number(t),f];}tests++;}}
  if(nearest[0]*100000n<=cut.fee*ONE)throw Error('quarter divisor gap failed');
  bins.push({start:cut.start,end:cut.end,tested:tests,threshold:Number(cut.fee)/100000,
   closest:{j:nearest[1],t:nearest[2],sign:nearest[3],q160:nearest[0].toString()}});}
 // j>=1024, |x +- b|<=.003 implies |x| in [.69585,.70350].
 // Only N=116 or -116 can lie within the resulting integer interval.
 const low=69585n,high=70350n,scale=100000n,n2=1024n**2n,d=scale**2n*n2;
 if(16n*root*low*scale*n2<=115n*ONE*d||
   16n*(root+1n)*high*scale*n2+16n*A*high**2n*ONE>=117n*ONE*d||
   -16n*(root+1n)*high*scale*n2<=-117n*ONE*d||
   -16n*root*low*scale*n2+16n*A*high**2n*ONE>=-115n*ONE*d)throw Error('high quarter interval');
 // N=+116 needs t=2 mod4, then N/4=29 contradicts the mod9 square. 
 // N=-116 is 12 mod16, absent since N=13 t² mod16.
 for(let j=0;j<144;j++)for(let t=0;t<144;t++){const n=(1693*t*t+8912*j*t+11728*j*j)%144;
  if(n===116||n===28)throw Error('forbidden quarter norm');}
 return {b:[.69885,.70050],bothSignsAndAllMaslovResidues:true,full:.00012,indexAtLeast200:.003,head:bins};
}

if(typeof process!=='undefined'&&process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href)console.log(JSON.stringify({half:halfTurnDoubleSign(),quarter:fourQuarterGaps()},null,2));
