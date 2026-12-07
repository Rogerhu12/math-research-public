import {readFileSync} from 'node:fs';
import {amplitudeCells} from './2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
const f=amplitudeCells(JSON.parse(readFileSync(new URL('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url))),4);
function calc(s,lo,hi){const abs=a=>Math.max(-a[0],a[1]),rn=6.230920331077978;let acc=[0,0,0],mom=[0,0,0,0],tv=0,minQ=1,mx=0,leaves=0,p=0;function visit(l,r,n){let a,q;try{a=f(l,r);q=-a.k[1]-1.336e-10*abs(a.eta[1])-3.251e-6-1e-10;if(!(q>0))throw Error('q');}catch(err){if(n>=34)throw Error(String([l,r,n,err]));let m=(l+r)/2;visit(l,m,n+1);visit(m,r,n+1);return;}const v=[(rn-r)*2048-1e-8,(rn-l)*2048+1e-8],edge=[2,9,23,30].some(i=>v[0]<i+1&&v[1]>i),q3=(abs(a.kppp)+1.336e-10*abs(a.eta[4])+(edge?2*3.251e-6*2048**3*40*5.91:0))*(1+1e-10)+1e-10;const dm=r-l;
 const qs=Math.min(22,(abs(a.kp)+1.336e-10*abs(a.eta[2])+(edge?2*3.251e-6*2048*5.91:0))*1.000001+1e-8);
 const qss=Math.min(36000,(abs(a.kpp)+1.336e-10*abs(a.eta[3])+(edge?2*3.251e-6*2048**2*5*5.91:0))*1.000001+1e-8),b=2.04e8,bp=1.13e14,h=24,hp=4.1e6;
 const p=b/q+(qss+h*qs)/(4*q*q)+5*qs**2/(16*q**3),dp=bp/q+(hp*qs+h*qss)/(4*q*q)+b*qs/(q*q)+(9*qs*qss/8+h*qs**2/2)/(q**3)+15*qs**3/(16*q**4);
 acc[0]+=dm*p;acc[1]+=dm*dp;acc[2]+=dm*(q3/(4*q*q));for(let i=0;i<4;i++)mom[i]+=dm/q**(i+1);
 mx=Math.max(mx,q3);minQ=Math.min(minQ,q);tv+=(r-l)*q3/q**2;leaves++;}for(let j=0;j<4096;j++){let l=lo+(hi-lo)*j/4096,r=lo+(hi-lo)*(j+1)/4096;visit(l,r,0)}return{s,mom:mom.map(z=>z*1.0000001+1e-8),acc:acc.map(z=>z*1.0000001+1e-8),minQ,maxQ3:mx,weightedThird:tv*(1+1e-9)+1e-9,leaves}}
const answers=[calc(0,4.671418214845624+.000798,5.45117),calc(1,5.45117,6.230920331077978-.000798)];
const collar=[0,0];for(let a=0;a<2;a++){const rt=[4.671418214845624,6.230920331077978][a];for(let i=0;i<80;i++){const l=i*.00081/80-1e-9,r=(i+1)*.00081/80+1e-9,c=f(a?rt-r:rt+l,a?rt-l:rt+r),norm=z=>Math.max(-z[0],z[1]);collar[a]=Math.max(collar[a],(norm(c.kppp)+1.336e-10*norm(c.eta[4]))*1.0000001+1e-8)}}
console.log(JSON.stringify({answers,collar}));
