'use strict';

// Change the actual inner equatorial two-jet of a finite D2 waist.
// All transition widths must be native radial knots. Their sum of amplitudes
// can be one to recover the circular nominal rim in floating point.
const ring=require('./3f95_short_waist_d2_full_complement.cjs').ring;

function circularInnerRim(field,weights) {
 const old=field.charts[0],edge=old.rows[0];
 if(old.j!==3||old.knots[0]!==0)throw Error('expected inner-wall chart');
 for(const [width,weight] of weights)if(!old.knots.includes(width)||width<=0||!Number.isFinite(weight))throw Error('native transition width');
 const rim=ring(-1,1,-1,false);
 const target=[[rim.r,-rim.rv,rim.rw],[rim.r,-rim.rv,rim.rw],[rim.z,-rim.zv,rim.zw]];
 const delta=edge.map((axis,a)=>axis.map((row,d)=>row.map((v,k)=>(k===(a===2?0:1)?target[a][d]:0)-v)));
 const polynomials=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]];
 function value(p,x,d){let z=0;for(let i=p.length-1;i>=d;i--)z=z*x+p[i]*(d===2?i*(i-1):d===1?i:1);return z;}
 const rows=old.rows.map((original,j)=>{
  const t=old.knots[j],factor=Array.from({length:3},()=>[0,0,0]);
  for (const [w,alpha] of weights)if(t<w)for(let d=0;d<3;d++)for(let a=0;a<3;a++){
   factor[d][a]+=alpha*w**(a-d)*value(polynomials[a],t/w,d);
  }
  return original.map((axis,a)=>axis.map((coeff,d)=>coeff.map((v,k)=>
   v+factor[d].reduce((sum,q,l)=>sum+q*delta[a][l][k],0))));
 });
 return {...field,charts:[{...old,rows},...field.charts.slice(1)]};
}
module.exports={circularInnerRim};

if(require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const [input,output,expected]=process.argv.slice(2);
 if(!input||!output||!/^[0-9a-f]{64}$/.test(expected||''))throw Error('usage: node circular_inner_rim.cjs input-dir output-dir exact-parent-sha256');
 const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
 const h=JSON.parse(fs.readFileSync(path.join(input,'identity.json'),'utf8'));
 const raw=fs.readFileSync(path.join(input,'pva.f64le'));
 const knots=h.knots, width=h.width;
 if(h.sha256!==expected||hash(raw)!==expected||width!==41||!Array.isArray(knots)||knots.length!==3||knots.some((v,i)=>v.length<2||v[0]!==0||v.some((t,n)=>!Number.isFinite(t)||(n&&t<=v[n-1]))))throw Error('parent identity or chart partition');
 if(raw.length!==knots.reduce((n,r)=>n+r.length,0)*3*3*width*8)throw Error('not a three-coordinate native waist table');
 let offset=0;
 const charts=knots.map((ts,j)=>({j:3+j,knots:ts,rows:ts.map(()=>[0,1,2].map(()=>[0,1,2].map(()=>Array.from({length:width},()=>{const x=raw.readDoubleLE(offset);offset+=8;return x;}))))}));
 const weights=[[.5,.92],[1,.08]], result=circularInnerRim({charts},weights), out=Buffer.alloc(raw.length);offset=0;
 for(const ch of result.charts)for(const row of ch.rows)for(const axis of row)for(const d of axis)for(const x of d){out.writeDoubleLE(x,offset);offset+=8;}
 const sha=hash(out);
 fs.mkdirSync(output,{recursive:true});
 fs.writeFileSync(path.join(output,'pva.f64le'),out);
 fs.writeFileSync(path.join(output,'identity.json'),JSON.stringify({...h,sha256:sha,circular_inner_rim:{parent:expected,source:hash(fs.readFileSync(__filename)),weights}})+'\n');
 console.log(JSON.stringify({parent:expected,sha256:sha,bytes:out.length,weights}));
}
