import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function summarizeTubes(A,records,data,digest){
 const {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat}=A;
 const sum=(...x)=>x.reduce(add,Z),maxq=xs=>xs.reduce((a,b)=>a[1]>b[1]?a:b),p3=x=>mul(x,sqrt(x)),up=x=>toFloat(x)[1];
 const ids=data.upper.map((r,i)=>i).filter(i=>data.groups[i]<6.23094&&data.groups[i+1]>4.6714),out=[];
 for(const rec of records){
  const E=I(rec.energy),xi=I(rec.xi),j=Array.from({length:6},(_,k)=>scale(maxq(ids.map(i=>I(rec.rows[i][k]))),2));
  const ell=div(I(7),I(2048)),eta=div(E,I(16)),wc=I('1.5816'),iwc2=div(U,sq(wc)),u=I('.391');
  const h0=add(j[0],mul(xi,mul(sq(ell),I('2.32')))),
   hs=add(j[1],div(mul(xi,mul(ell,I('2.32'))),wc)),ha=add(j[2],div(mul(xi,mul(sq(ell),I('.789'))),wc));
  const Hss=add(j[3],mul(mul(xi,iwc2),add(I('2.32'),mul(u,mul(ell,I('2.32')))))),
   Hsa=add(j[4],mul(mul(xi,iwc2),add(mul(ell,I('.789')),mul(u,mul(sq(ell),I('.789')))))),
   Haa=add(j[5],mul(mul(xi,iwc2),add(mul(sq(ell),I('3.132')),mul(u,mul(ell,I('2.32'))))));
  const gamma=add(mul(xi,sq(ell)),mul(I('1.234'),eta)),gprime=add(mul(xi,ell),mul(I('13.261'),eta)),ep=sub(exp(scale(gamma,2)),U),one=add(U,ep);
  const C0=mul(I('3.212'),p3(I('4.43'))),X0=mul(I('2.064'),p3(I('4.43'))),M0=mul(I('.423'),p3(I('4.43'))),p=I('1.514'),a=I('.514'),wmin=I('.998');
  const corrS=div(mul(gprime,add(p,hs)),wmin),corrA=div(mul(gprime,add(a,ha)),wmin);
  const dx=add(mul(ep,add(X0,U)),mul(one,add(Hss,corrS))),
   dc=add(mul(ep,add(C0,U)),mul(one,add(Haa,corrS))),dm=add(mul(ep,M0),mul(one,add(Hsa,corrA)));
  const dw=sum(scale(h0,2),mul(ep,I('2.56')),mul(one,sum(scale(mul(p,hs),2),scale(mul(a,ha),2),sq(hs),sq(ha))));
  const dk=add(mul(ep,I('2.479')),mul(one,add(mul(xi,iwc2),mul(I('2499.092'),eta))));
  const F=sum(I('1.885e-9'),mul(C0,dx),mul(X0,dc),mul(dx,dc),scale(mul(M0,dm),2),sq(dm),mul(I('2.479'),dw),mul(I('4.43'),dk),mul(dk,dw));
  const ratio=div(mul(F,mul(I('1.52'),I('1.724'))),mul(I('.386'),I('.629')));
  const tt=mul(I('1.000001'),scale(maxq(ids.map(i=>add(I(rec.rows[i][5]),mul(mul(I(data.upper[i][9]),I(data.upper[i][8])),I(rec.rows[i][1]))))),2));
  const bounds=[dx,dm,dc,dw,F,ratio,tt],gates=['.0000327','.00000885','.00000161','.0000013','.0014','.020','.00000194'];
  bounds.forEach((v,i)=>{if(v[1]>=I(gates[i])[0])throw Error('phase container '+i);});
  const payload=JSON.stringify({xi:rec.xi,energy:rec.energy,forcing:rec.forcing,rows:rec.rows})+'\n';
  out.push({xi:rec.xi,energy:rec.energy,extraSource:rec.forcing,fullRows:digest(payload),twiceBandJets:j.map(up),
   jetQ160:j.map(v=>v.map(String)),cofactorUpper:[dx,dm,dc].map(up),WUpper:up(dw),FUpper:up(F),ratioUpper:up(ratio),angularSecondUpper:up(tt),
   gateQ160:bounds.map(v=>v.map(String)),gateLimits:gates,northRow:rec.rows[56]});
 }
 return {status:'R588 nonzero-control candidate middle tubes lie in the existing true-foot phase container; nonlinear invariance is separate',state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',m:46,scale:2,rows:out};
}

export function buildTubes(A,middle,original,digest,{includeRows=false}={}){
 const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error('kernel identity');return s.replace(a,b);};
 let kernel=middle.replace(/^import .*;\n/gm,'').replace(/^export /gm,'').split('if(process.argv')[0];
 kernel=once(kernel,"const F=supportsShell?mx(shellFree,q(m===3?'5.59948e-9':'5.52433e-9')):shellFree;","const F=mul(j,q('1.885e-9'));");
 const price=Function(kernel+'\nreturn middleDirectionalRows;')(),data=JSON.parse(JSON.stringify(original));
 data.upper[56]=data.upper[56].map((v,j)=>Math.max(v,[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181][j]));
 const records=[];
 for(const [xi,energy,forcing]of [['3e-7','3.8e-11','1.482e-9'],['4e-7','5.1e-11','1.976e-9'],['6e-7','9e-11','2.964e-9']]){
  const loads={energy,strong:Object.assign(Array(96).fill('0'),{56:forcing})};
  records.push({xi,energy,forcing,rows:price(data,46,loads)});
 }
 const receipt=summarizeTubes(A,records,data,digest);
 return includeRows?{receipt,records}:receipt;
}

const manifest={
  "2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs": "98a32d31ce81a3b13dcc56ca8b4f22cb11bbc71f",
  "2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json": "b26531692607236a487af00c8df8553f5d5b4a28",
  "2026-12-07-e68bc6c3-R580-interior-physical-lock.mjs": "39eb5eb3f1537deea844c64870e8cd1067f69051",
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-07-e68bc6c3-R577-interior-shell-response.md": "846aa81fa150f5892101233da66191b9bc45a226"
};

if(process.argv[1]===fileURLToPath(import.meta.url)){
 const input={};for(const [name,want]of Object.entries(manifest)){
  const s=readFileSync(new URL(name,import.meta.url),'utf8');
  const got=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
  if(got!==want)throw Error('different input: '+name);input[name]=s;
 }
 const digest=s=>({bytes:Buffer.byteLength(s),sha256:createHash('sha256').update(s).digest('hex')});
 const result=buildTubes(A,input['2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs'],JSON.parse(input['2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json']),digest,{includeRows:process.argv.includes('--rows')});
 const out=JSON.stringify(result)+'\n';process.stdout.write(out);process.stderr.write(JSON.stringify(digest(out))+'\n');
}
