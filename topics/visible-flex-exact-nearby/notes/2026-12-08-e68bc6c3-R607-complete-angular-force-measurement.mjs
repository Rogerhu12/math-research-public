import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync,unlinkSync,existsSync} from 'node:fs';
import {join} from 'node:path';
const file=new URL('./2026-12-08-e68bc6c3-R607-shared-angular-force-windows.mjs',import.meta.url),raw=readFileSync(file);
if(createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex')!=='d218f0b0f548075a98752454281ea81fb7389c65')throw Error('different two-window source');
let s=raw.toString();
function change(a,b){if(s.split(a).length!==2)throw Error('wrong fixed source slice '+a);s=s.replace(a,b);}
const [cache,coarse,refined,output,part,prior]=process.argv.slice(2);
if(!Number.isSafeInteger(+part)||+part<0||+part>15||!prior)throw Error('require original shard 0..15 and saved pilot path');
let saved=[];
if([0,2].includes(+part))for(const stage of ['parent','refined']){
 const p=join(prior,'shared-'+part+'-'+stage+'.json');if(!existsSync(p))throw Error(p);
 saved.push(...JSON.parse(readFileSync(p)));
}
if(saved.length!==({0:3,2:18}[part]||0))throw Error('retained pilot row count');
writeFileSync(join(output,'pilot-'+part+'.json'),JSON.stringify(saved));
change("if(![0,2].includes(Number(part))||extent!=='pilot')","if(!Number.isSafeInteger(+part)||+part<0||+part>15||!extent)");
change('const rows=[];\\n`','const kept='+JSON.stringify(saved.map(a=>[a.id,a.l,a.r]))+';for(const [i,l,r] of kept){if(prior[i][0]!==l||prior[i][1]!==r)throw Error("different certified pilot leaf");wanted.delete(key(l,r));} const rows=[];\\n`');
change('.filter(([,i])=>prior[i][0]<scope[1]&&scope[0]<prior[i][1])','');
change("const scope=+part===0?[3.67144,3.73733]:[7.23763,7.42932],expected=finalRows.filter(x=>x[0]<scope[1]&&scope[0]<x[1]).length;","const expected=finalRows.length;");
change("const got=['parent','refined'].flatMap(stage=>JSON.parse(readFileSync(join(output,'shared-'+part+'-'+stage+'.json'))));","const got=JSON.parse(readFileSync(join(output,'pilot-'+part+'.json'))).concat(['parent','refined'].flatMap(stage=>JSON.parse(readFileSync(join(output,'shared-'+part+'-'+stage+'.json')))));");
// Retain each true local denominator separately. The zero-time finite center is
// real and its Fourier remainder is bounded termwise on the specified y strip.
change('function finiteTimeModel(F,W,wi){',`function centerLower(a,rate){
 const row=a.rows[0],base=lo(Number(row[a.m])*q136);
 let tail=0;for(let j=0;j<row.length;j++)if(j!==a.m&&row[j])tail=pos(tail,times(up(Number(row[j]<0n?-row[j]:row[j])*q136),rate.yy[Math.abs(j-a.m)]));
 return lo(base-tail);
}
function finiteTimeModel(F,W,wi){`);
change("const denomReal=lo(.567-we),denI=lo(1/1.726**2-ii);",
`const zr=grid.rates[0],wr=modeNorm(W,zr),ir=modeNorm(wi,zr),fr=modeNorm(F,zr);
 const wz=centerLower(W,zr),iz=centerLower(wi,zr);
 const denomReal=Math.max(lo(.567-we),lo(wz-binSum(wr.slice(1))-we)),denI=Math.max(lo(1/1.726**2-ii),lo(iz-binSum(ir.slice(1))-ii));`);
change("fhi=pos(1.885e-9,fe)","fhi=Math.min(pos(1.885e-9,fe),pos(binSum(fr),fe))");
change("const w0=lo(.37684-times(we,r.yy[W.degree]));","const w0=Math.max(centerLower(W,r),lo(.37684-times(we,r.yy[W.degree])));");
change("d=ratioPower(ci,denI,1)","d=ratioPower(ci,Math.max(iz,denI),1)");
change('if(!(mx>=0&&Number.isFinite(mx)))throw Error(\'no finite contour for projected alias\');',"const hasContour=mx!=null&&Number.isFinite(mx);");
change('const refined=pos(rat(pos(ac.real,root(common(select2))),den),pos(tail,norm(perOrder.map(x=>pos(x,times(1e-20,mx))))));',
 "const refined=hasContour?pos(rat(pos(ac.real,root(common(select2))),den),pos(tail,norm(perOrder.map(x=>pos(x,times(1e-20,mx)))))):1e99;");
change("if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href) main().catch(e=>{console.error(e);process.exitCode=1;});","export {main};");
const tmp=new URL('.r607-all-angular-'+process.pid+'.mjs',import.meta.url);
writeFileSync(tmp,s);
try{const driver=await import(tmp.href);await driver.main();}finally{unlinkSync(tmp);}
