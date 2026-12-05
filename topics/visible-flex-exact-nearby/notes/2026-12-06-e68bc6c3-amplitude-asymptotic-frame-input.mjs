/* Certified R443 frame on the fixed R450 rational material time. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const official=readFileSync(new URL('./2026-12-06-e68bc6c3-fourfold-negative-frame-normal.mjs',import.meta.url),'utf8');
const primary=readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.mjs',import.meta.url),'utf8');
const hash=x=>createHash('sha256').update(x).digest('hex');
if(hash(primary)!=='29f7c335ec50a300da286536a0dc2b182ed90e146d117cedc24d90d603018add')throw Error('R436 source');
const {rgen,rutil,rshape2}=new Function(primary.slice(0,primary.indexOf('function need(c,m)'))+';return {rgen,rutil,rshape2}')();
const {loop,frameProof}=new Function('rshape2',official.slice(official.indexOf('const begin='),official.indexOf('const g=new Function(rgen'))+';return {loop,frameProof}')(rshape2);
const fixed=frameProof.replace('const h=mul(rat(11,4000),sub(tc(l),tc(l+1)));',`const h0=mul(rat(11,4000),sub(tc(l),tc(l+1))),start=add(rat(11*j,2000),mul(rat(11,4000),add(one,tc(l+1)))),rem=sub(rat(14901177,500000000),start);
   if(rem[1]<=0n)return;
   const h=I(mx(0n,mn(h0[0],rem[0])),mn(h0[1],rem[1]));`).replace(/return \{angularCells:N,[^\n]*?\};/,'const F=1n<<40n;return data.map(row=>row.map(v=>[Number(fl(v[0]*F,Q)),Number(ce(v[1]*F,Q))]));');
if(!fixed.includes('return data.map'))throw Error('frame output interface');
const g=new Function(rgen+';return {generate,ray};')(),monitor=new Function(rutil+loop+fixed+';return monitor;')();
const data=monitor(g.generate(),g.ray,1024,8),tab=String(data.length)+'\n'+data.map(row=>row.flat().join(' ')).join('\n')+'\n';
writeFileSync(process.argv[2]||'/tmp/e68-r450-frame.dat',tab);console.log(JSON.stringify({cells:data.length,sha256:hash(tab)}));
