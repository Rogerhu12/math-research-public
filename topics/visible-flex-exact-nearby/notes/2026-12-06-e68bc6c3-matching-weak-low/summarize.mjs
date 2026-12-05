function lowResult(ls,qs,root,e0,ell,want){const a0=1.14981193481480,a1=1.14981193481483;let e=e0,C=0,F=0,T=0,V=0,I=0,J=0,ang=0,rad=0,model=0,minA=1e4;
 if(ls.length!==qs.length)throw Error('coverage size');for(let i=0;i<ls.length;i++){const l=ls[i],q=qs[i],d=(l.r-l.l)*(1+1e-12)+1e-16;if(!(l.r>l.l&&q.r===l.r&&q.l===l.l&&q.j===l.j&&(!i||ls[i-1].r===l.l)))throw Error('coverage seam');e=(e+d*l.grow)*(1+1e-15)+1e-20;J+=d*l.g*e;T+=d*l.q*e*e;V+=d*l.E*l.eta2*e;I=Math.max(I,l.inv);C+=q.center;F+=q.error;ang+=q.angle;rad+=q.radial;model+=q.model;minA=Math.min(minA,l.minA??100);}
 const sup=v=>v*(1+5e-12)+1e-18,Jn=sup(J)/a0,Qn=2*I/ell*((Math.sqrt(sup(T))+Math.sqrt(sup(T)+4*sup(V)))/2)**2/a0,rootFee=.040008*4/1.14**2*.920e-6/a0,rim=.493207*.10920409e-6/3.14159265/a0+1e-12,lo=(C-F-1e-12+(Number(root.J[0])+Number(root.J0[0]))/1e30-2e-15)/a0,hi=(C+F+1e-12+(Number(root.J[1])+Number(root.J0[1]))/1e30+2e-15)/a1;
 const fee=Jn+Qn+rootFee+rim+2e-12,lower=lo-fee+.04726533032148238,upper=hi+fee+.04726647973123653;return {cells:ls.length,l:ls[0].l,r:ls.at(-1).r,initial:e0,epsEnd:e,root,minA,inv:I,J,T,V,C,F,ang,rad,model,linear:Jn,nonlinear:Qn,rootFee,rim,lo,hi,lower,upper,proof:want===1?lower>0:upper<0};}
import fs from 'node:fs';
import path from 'node:path';
const [kind,parts,outFile]=process.argv.slice(2);
if(!['center','edge'].includes(kind)||!parts)throw Error('summarize.mjs center|edge PARTS [OUTPUT]');
const files=fs.readdirSync(parts).filter(k=>new RegExp('^'+kind+'-[0-9]+[.]json$').test(k));
const groups=files.map(f=>JSON.parse(fs.readFileSync(path.join(parts,f)))).sort((a,b)=>a.ls[0].l-b.ls[0].l);
const ls=groups.flatMap(o=>o.ls),qs=groups.flatMap(o=>o.qs),center=kind==='center',shift=center?0:.0003125,root=center?groups[0].root:JSON.parse(fs.readFileSync(path.join(parts,'edge-root.json')));
if(!groups.length||ls.length<(center?760:2457)||ls[0].l!==.04000773303589903-shift||ls.at(-1).r!==(center?.5:.5596875)||root.cells!==396||root.y1!==.04000773303589903||BigInt(root.W[1])>=10n**30n||BigInt(root.minimumA)<=114n*10n**28n)throw Error('closed coverage or root geometry');
if(center&&groups.some(z=>!(z.initial<1.408597e-6)||JSON.stringify(z.root)!==JSON.stringify(root)))throw Error('R431 angular shift');
const result=lowResult(ls,qs,root,center?1.408597e-6:1.409e-6,center?.42:.515,center?1:-1);
const bytes=JSON.stringify(result,null,2)+'\n';if(outFile)fs.writeFileSync(outFile,bytes);process.stdout.write(bytes);
