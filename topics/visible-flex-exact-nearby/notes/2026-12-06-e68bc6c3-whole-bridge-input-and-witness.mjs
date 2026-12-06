/*
 * Floating whole-port comparison. The two calls retain the physical frame on every
 * sampled parallel, including the starting parallel of both negative pieces.
 * Run in Node 18+ from any directory. No interval enclosure is claimed here.
 */
import {readFileSync, writeFileSync} from 'node:fs';

const prefix = '2026-12-06-e68bc6c3-';
const donorReceipt = JSON.parse(readFileSync(new URL(prefix+'strong-seven-harmonic-positive-rim-receipt.json', import.meta.url),'utf8'));
const donor = {
  a: 1.573517928122735,
  h: [-86230918345, 0, 1955863717, -9100418932, -3683991708, -805238726, -52984050].map(x => x/1e15),
  dr: donorReceipt.rim.dr
};
const portSource = readFileSync(new URL(prefix+'amplitude-seven-harmonic-shoulder-port.mjs',import.meta.url),'utf8');
const begin = portSource.indexOf('function port454(D');
const end = portSource.indexOf('export function');
const marker = 'let res={r:k[0],gap:';
if (begin<0 || end<begin || !portSource.includes(marker)) throw Error('physical-port source changed');
const retained = portSource.slice(begin,end).replace(marker,
  'mesh.push({radius:k[0],points:V.fs.map(x=>x.slice(0,3))});'+marker);
const factory = new Function('mesh', retained+';return {port454,port454cut};');

function moments(v, sine) {
  return Array.from({length:9},(_,j) => (j ? 2 : 1)*v.reduce((s,x,i) =>
    s+x*(sine ? Math.sin(2*Math.PI*i*j/v.length) : Math.cos(2*Math.PI*i*j/v.length)),0)/v.length);
}
function compare(r1, r2, kappa, cells=512) {
  const mesh=[];
  const {port454,port454cut}=factory(mesh);
  const input=port454(donor,4096);
  const one=port454cut(input,.18,cells,r1,64,cells).newPort;
  const two=port454cut({...one,ax:one.info.ax},kappa,cells,r2,64,cells).newPort;
  const last=mesh.at(-1).points;
  const norm=(p,q)=>Math.hypot(...p.map((x,i)=>x-q[i]));
  const initialZ=.0222; // A safe upper datum for the ungripped convex unit positive disk.
  const axes=[];
  for (const axis of [0,256]) {
    let best={distance:-1};
    for (const {radius,points} of mesh) {
      const [x,y,z]=points[axis];
      const p=[(x+y)/Math.SQRT2,(x-y)/Math.SQRT2,z];
      let dsq=Math.max(0,z-initialZ)**2;
      for (const row of mesh) for (const [a,b,c] of row.points)
        dsq=Math.min(dsq,(a-p[0])**2+(b-p[1])**2+(c-p[2])**2);
      const distance=Math.sqrt(dsq);
      if (distance>best.distance) best={radius,point:p,distance,distLast:Math.min(...last.map(q=>norm(q,p)))};
    }
    axes.push(best);
  }
  return {r1,r2,kappa,angles:cells,parallels:mesh.length,ptsPerSector:last.length,
    u:two.u0,w:two.w0,k:two.k0,gapPrinted:two.info.gap,qMin:two.info.qmin,
    kPeak:Math.max(one.info.peak,two.info.peak),lastZMin:Math.min(...last.map(p=>p[2])),
    lastZMax:Math.max(...last.map(p=>p[2])),axes,qCos:moments(two.q,false),pSin:moments(two.p,true),
    input:{q:two.q,p:two.p,u:two.u0,w:two.w0}
  };
}
const [a,b,c,output] = process.argv.slice(2);
const results=compare(Number(a??1.58),Number(b??1.76491),Number(c??.55));
const {input,...info}=results;
if (output) writeFileSync(output,JSON.stringify(input));
console.log(JSON.stringify(info,null,2));
