'use strict';
/* Verify the literal physical height words and the interpolation budget. Read
 * one independently cold-generated near-umbilic or ordinary port JSON per
 * argument. Array entries are interpreted as the exact stored binary64 values.
 * A definitive theorem about an independently defined positive cap still needs
 * the stated closeness of its physical marks to one of these inputs.
 */
function budget(z){
 const d=z.rows?z:z.r;if(!d||!Array.isArray(d.rows))throw Error('port rows');
 const v=d.rows.map(t=>t.X[2]),n=v.length;if(n%16||n<256)throw Error('angular grid');
 // All ordinates here are in [2^-9,2^-7]. An integer unit 2^-61 pays every word.
 function integer(z){if(!(z>=2**-9&&z<2**-7))throw Error('outside binary scale');
   return BigInt(z*2**61);}
 const f=v.map(integer),h=n/16;let w=0n,w0=0n;
 for(let j=0;j<=n/4;j++){let a=f[(j+h)%n]-f[(j+n-h)%n];if(a>w)w=a;if(a<w0)w0=a;}
 const ok=w*10000000n<2n**61n;if(!ok)throw Error('upper boundary test failed');
 // Strict comparisons use pi<22/7 and |Wqq|<=.384. Angles are periodic.
 const interpNumer=384n*44n*44n,interpDenom=1000n*8n*49n*BigInt(n*n);
 if(interpNumer*1000000n>=29n*interpDenom)throw Error('interpolation allowance');
 const boundN=99n*60n*175n*175n*67n,boundD=100n*100n*10000n*10000n*240n;
 if(boundN*20000n<=boundD)throw Error('core lower test');
 return {Q:n,mode:z.mode,signedMin:Number(w0)*2**-61,signedMax:Number(w)*2**-61,
   outerSampleBound:1e-7,interpolationBound:2.9e-5,markAllowance:8e-6,
   outerUpper:4.6e-5,coreLower:5e-5};
}
if(typeof module!=='undefined')module.exports={budget};
if(typeof require!=='undefined'&&require.main===module){
 const fs=require('fs');if(process.argv.length<3)throw Error('pass physical port JSON');
 for(let file of process.argv.slice(2))console.log(JSON.stringify(budget(JSON.parse(fs.readFileSync(file,'utf8')))));
}
