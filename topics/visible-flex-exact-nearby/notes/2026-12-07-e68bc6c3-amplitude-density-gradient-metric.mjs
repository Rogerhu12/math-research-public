import {readFileSync} from 'node:fs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
import {profileIntegrationPrimitives} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-coordinate-intervals.mjs';
const {box,minus,times,widen}=profileIntegrationPrimitives(),state=JSON.parse(readFileSync(process.argv[2])),
 data=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url))),
 metric=supportMetricLadder(data),clock=state.times,shift=box(4.631767316312726),out=[];
for(let i=0;i+1<clock.length;i++){
 const l=clock[i],r=clock[i+1];if(r<4.67141821484562||l>6.23092033107799)continue;
 const q=minus([l,r],shift),w=times(metric(...q),[.9999799,1.0000201]),u=widen(metric.u(...q),.00008);
 out.push({i,l,r,w,u});
}
console.log(JSON.stringify(out));
