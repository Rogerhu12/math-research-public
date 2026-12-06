#!/usr/bin/env node
/* Floating selected six-harmonic lower disk and attached physical matching port. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {physicalPort,continuePort} from './2026-12-06-e68bc6c3-amplitude-seven-harmonic-shoulder-port.mjs';
import {q as snapshotQ,p as snapshotP} from './2026-12-06-e68bc6c3-amplitude-six-harmonic-floating-polar-matching-port.mjs';
const ref=readFileSync(new URL('./2026-12-06-e68bc6c3-r460-selected-twelve-harmonic-floating-trial.mjs',import.meta.url),'utf8');
if(createHash('sha256').update(ref).digest('hex')!=='759dcea50c0fc277ff1923be19cf78d96d53d3e2881e7d90ceca5fe426e19315')throw Error('reference source digest');
const fact=new Function(ref.slice(ref.indexOf('function refCore'),ref.indexOf('const [definition, output'))+';return fact')();
const [portPath,radialPath]=process.argv.slice(2);
const n=25,nr=361,donor={E:3.4,f:.01892,b:.10406,a:1.5669113906699488};
const h=[-0.0029625000000000003,-0.0001906388702997044,0.00002465677150959069,-0.000029008697326297987,0.000023978650860535413,-0.000004123384697808877],radial=fact(n,nr,donor)([0,...h,...Array(n-h.length).fill(0)]);
if(radialPath)writeFileSync(radialPath,JSON.stringify({n,nr,rMin:.016,h,donor,...radial}));
const delta=h.slice(),dr=radial.d.slice();delta[0]+=donor.f-.022;dr[1]+=donor.b-.121;
const portDonor={...donor,f:.022,b:.121,h:delta,dr},cuts=[1,1.1528192141056488,1.305638428211298,1.477560044080153,1.630379258185802,1.744993668765039,1.8405056775810693,1.8697566094376186],rates=[0.2034420142057988,0.10546154282328342,0.10344959163669112,0.13435821338687928,0.14214387407518686,0.10766079526203048,1.0638134121386307];
let port,peak=0;
for(let j=0;j<rates.length;j++){
 port=j?continuePort(port,cuts[j+1],rates[j],512,1024,12):physicalPort(cuts[1],rates[0],portDonor,512,1024,16);
 peak=Math.max(peak,port.info.peak);
}
const scale=1.93/port.w0;port.w0*=scale;
port.f=port.f.map(row=>row.map((v,j)=>j<3?v*scale:v));
for(const k of ['r','gap','lower','upper','rad'])port.info[k]*=scale;
port.info.z=port.info.z.map(v=>v*scale);port.info.peak/=scale;
port.info.ax=port.info.ax.map(row=>row.map((v,j)=>j<2?v*scale:v));
const maxDiff=(a,b)=>Math.max(...a.map((v,i)=>Math.abs(v-b[i])));
if(portPath)writeFileSync(portPath,JSON.stringify(port));
console.log(JSON.stringify({n,nr,iterations:radial.it,lastChange:radial.err,scale,w:port.w0,u:port.u0,peak:peak/scale,terminalGap:port.info.gap,versusRounded:[maxDiff(port.q,snapshotQ),maxDiff(port.p,snapshotP)]}));
