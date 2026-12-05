/* Convert the proved R436 slab, at one fixed rational time, to complete nonuniform angular cell boxes. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const primary=readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.mjs',import.meta.url),'utf8');
if(createHash('sha256').update(primary).digest('hex')!=='29f7c335ec50a300da286536a0dc2b182ed90e146d117cedc24d90d603018add')throw Error('inherited source');
const {rgen,rutil}=new Function(primary.slice(0,primary.indexOf('function need(c,m)'))+';return {rgen,rutil};')();
function rowAtTime(rows){
 const d=5500000000n,n=4000n*14901177n-121n*500000000n,den=d**12n;let ch=[1n,n];
 for(let j=2;j<=12;j++)ch.push(2n*n*ch.at(-1)-d*d*ch.at(-2));
 return rows[0].map((v,i)=>v.map((a,k)=>{let x=a*den;for(let j=1;j<=12;j++)x+=2n*rows[j][i][k]*ch[j]*d**BigInt(12-j);return x/den;}));
}
const runtimeRow=process.env.E68_APPROX_ROW ? JSON.parse(readFileSync(process.env.E68_APPROX_ROW)).map(x=>x.map(BigInt)) : rowAtTime((process.argv.includes('--with-primary')?new Function(primary+';return rows;')():new Function(rgen+';return generate();')())[5]);
const row=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-asymptotic-characteristic-row.json',import.meta.url))).map(x=>x.map(BigInt));
if(row.length!==runtimeRow.length)throw Error('Fourier row dimension');
let difference=0n;for(let i=0;i<row.length;i++)for(let j=0;j<2;j++){const d=row[i][j]-runtimeRow[i][j];difference+=d<0n?-d:d;}
if(difference*1000000000n>(1n<<62n))throw Error('independent generated rational slice exceeds allowed 1e-9 discrepancy');
if(createHash('sha256').update(JSON.stringify(row.map(x=>x.map(String)))).digest('hex')!=='218855c38e03444bcce864afb0e2d0a453f73d05ec39310cc63757fe11d733a6')throw Error('certified rational slice changed');
const count=Number(process.argv[2]||4096),fine=Number(process.argv[3]||65536);
if(fine<8*count||fine&(fine-1)||count&(count-1))throw Error('grid');
const source=String.raw`function grid(row,N,n){
 const rt=roots(N),g=dftgrid(row,rt),gd=dftgrid(row,rt,1),d2=row.reduce((a,[x,y],i)=>a+BigInt((i-144)**2)*(absb(x)+absb(y)),0n);
 const dq=ce(7n*Q,BigInt(N)),dx2=ce(49n*d2,2n*BigInt(N*N)),trueErr=ce(P,99000n)+600n,L=[],H=[];
 for(let i=0;i<N;i++){const e=g[1]+ce(7n*(absb(gd[0][i])+gd[1]),BigInt(N))+dx2+trueErr;L.push(g[0][i]-e);H.push(g[0][i]+e);}
 const cm=[0];for(let i=0;i<N;i++){let j=(N-i)%N;cm.push(cm.at(-1)+Number(P)/Number(g[0][i]+g[0][j]));}
 const nodes=[0];for(let i=1;i<n;i++){let v=cm[N]*i/n,l=nodes.at(-1),h=N;while(l+1<h){let m=(l+h)>>1;if(cm[m]<v)l=m;else h=m;}nodes.push(h);}nodes.push(N);
 let str=''+n+' '+N+'\n';const F=1n<<40n;
 for(let i=0;i<n;i++){let al=99n*P,ah=-al,bl=al,bh=ah;for(let j=nodes[i];j<nodes[i+1];j++){al=mn(al,L[j]);ah=mx(ah,H[j]);let k=(N-1-j)%N;bl=mn(bl,-H[k]);bh=mx(bh,-L[k]);}
 if(nodes[i+1]<=nodes[i]||al<=bl)throw Error('mesh');str+=[nodes[i],nodes[i+1],fl(al*F,P),ce(ah*F,P),fl(bl*F,P),ce(bh*F,P)].join(' ')+'\n';}
 return str;
}`;
const boxes=new Function(rutil+source+';return grid;')()(row,fine,count);writeFileSync(process.argv[4]||'/tmp/e68-asym-input.dat',boxes);
console.log(JSON.stringify({count,fine,runtimeDifferenceUnits:String(difference),rowSha256:createHash('sha256').update(JSON.stringify(row.map(x=>x.map(String)))).digest('hex'),boxSha256:createHash('sha256').update(boxes).digest('hex')}));
