'use strict';
const D=1n<<200n,ceil=(a,b)=>(a+b-1n)/b;
function word(s){const a=/^(-?)0x([0-9a-f]+)(?:\.([0-9a-f]+))?p([+-]?[0-9]+)$/i.exec(s);if(!a)throw Error('invalid original binary64');const h=a[3]||'',v=BigInt('0x'+a[2]+h),k=200+Number(a[4])-4*h.length;if(k<0)throw Error('increase fixed precision');return(a[1]?-v:v)<<BigInt(k);}
function check(raw){const co=raw.words,R=word('0x1.2e147ae147ae1p-2'),abs=a=>a<0n?-a:a,names=['x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex'];if(R*18014398509481984n!==D*5314247560297185n)throw Error('wrong native r');const norms=names.map((key,j)=>[0,1,2].map(p=>Object.entries(co[key]).reduce((z,[k,v])=>z+abs(word(v)-(j<2&&k==='1'?R:0n))*BigInt(k)**BigInt(p),0n)));
const upper=[[101,152,304],[157,237,482],[2474,4981,10116]];for(let j=0;j<3;j++)for(let k=0;k<3;k++)if(norms[j][k]*1000000n>=D*BigInt(upper[j][k]))throw Error('Fourier norm');
function A(z){return BigInt(z);}const K=1000000n;
function less(a,b){if(a>=b)throw Error('strict arithmetic comparison');}
less(A(152)**2n+A(237)**2n,A(285)**2n);less(A(304)**2n+A(482)**2n,A(575)**2n);less(294999n*D,R*K);less(R*K,295001n*D);less(294710n,294999n-285n);
less((295001n+285n)**2n+5000n**2n,295340n**2n);less((295001n+575n)**2n+10200n**2n,295760n**2n);
less(295760n*K*K,3406000n*294710n**2n);less(K**2n+63952n**2n,1002050n**2n);
const den=1002050n*295340n*3406000n;less(den**2n*(K**2n-126000n**2n),K**8n);
less(K*(5000n*295580n+10200n*295290n),52000n*(294999n**2n-295001n*870n-290n*580n));less(126000n+52000n,180000n);less(295001n*2474n,2600n*294710n);
less((K-769549n)*620001n,440000n*(619999n-295001n));less(295001n*K*K,850000n*619999n*560000n);
const U=1000000000000n,up=(a,b)=>ceil(a*U,b),addArc=up(6n*1002050n*605001n,10n*K*K),rho=up(6n*297n,10n*1000n)+addArc,vertical=up(562600n,K)+ceil(addArc*180n,1000n);
less(rho*rho+vertical*vertical,up(835n,1000n)**2n);return{fixedBits:200,fourierNormsOver2pow200:norms.map(r=>r.map(String)),globalJacobianLower:'.560',knownConeCurvatureMultiplierAtAndAboveNative62:'.850',normalHorizontalUpper:'.180',outerNativeRadius:'.90',outerPhysicalRadius:'.54',sphereRadiusUpper:'.835'};}
module.exports={check};if(require.main===module)console.log(JSON.stringify(check(JSON.parse(require('fs').readFileSync(process.argv[2],'utf8')))));
