// Reuse the checked three-speed curvature enclosure on the R556 amplitude box.
import {readFileSync,writeFileSync,mkdtempSync,symlinkSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join,dirname} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {middleDirectionalRows} from './2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs';
const notes=dirname(fileURLToPath(import.meta.url)),name='2026-12-07-e68bc6c3-R540-three-speed-curvature.mjs';
let tex=readFileSync(join(notes,name),'utf8');
function edit(a,b){if(!tex.includes(a))throw Error('the original coefficient changed: '+a);tex=tex.replace(a,b);}
edit('const gam=fromFloat(.000004061398403453756)','const gam=add(fromFloat(.000004061398403453756),sym(I("2.2461e-10")))');
edit('let ulo=null,cv=null,varSum=Z,radMax=0n;','let ulo=null,cv=null,varSum=Z,radMax=0n,amp=[0n,0n,0n];');
edit('const sv=charge(t,v);','for(let a=0;a<3;a++)amp[a]=max(amp[a],abs(interval(K.eta[a])));const sv=charge(t,v);');
edit('i,l,r,w:ex(w),','i,l,r,w:[ex(w)[0]*(1-3e-10),ex(w)[1]*(1+3e-10)],ampMax:amp.map(x=>toFloat([0n,x])[1]),');
edit('function writeCells(data,times,out){','export function writeCells(data,times,out){');
const tmp=mkdtempSync(join(tmpdir(),'r556-curv-'));
try{
 for(const m of tex.matchAll(/from\s+'\.\/([^']+)'/g))symlinkSync(join(notes,m[1]),join(tmp,m[1]));
 const src=join(tmp,'curvature.mjs');writeFileSync(src,tex);
 const m=await import(pathToFileURL(src)),dt=JSON.parse(readFileSync(join(notes,'2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'))),
     times=JSON.parse(readFileSync(process.argv[2])).times,out=process.argv[3];
 m.writeCells(dt,times,out);
 const original=JSON.parse(readFileSync(join(notes,'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'))),
  six=middleDirectionalRows(original,3).map(a=>a.map(x=>2.2400000001*Number(x)+1e-18));
 const rows=JSON.parse(readFileSync(out));let g=0;
 for(const x of rows){while(original.groups[g+1]<=x.l)g++;if(x.r>original.groups[g+1]){
    // Use the componentwise union at a group face; both strong enclosures hold up to it.
    if(x.r>original.groups[g+2])throw Error('more than two meridional cells');
    x.six=six[g].map((v,j)=>Math.max(v,six[g+1][j]));
  }else x.six=six[g];}
 writeFileSync(out,JSON.stringify(rows));
}finally{rmSync(tmp,{recursive:true,force:true});}
