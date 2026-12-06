import{readFileSync}from'node:fs';
import{metricPortBounds,physicalTraceBudget}from'./2026-12-06-e68bc6c3-R487-low-port-audit.mjs';
const pre='2026-12-06-e68bc6c3-',get=n=>JSON.parse(readFileSync(new URL('./'+pre+n,import.meta.url)));
const ends=[[],[]];for(const n of ['000','032','064']){const b=get('R487-direct-scalar-first-state-'+n+'.json'),cols=b.lastColumnExclusive-b.firstColumn,buf=Buffer.from(b.payload,'base64');for(let k=0;k<cols;k++)for(const [j,r]of [0,847].entries())ends[j][b.firstColumn+k]=buf.readDoubleLE(8*(r*cols+k));}
console.log(JSON.stringify({metric:metricPortBounds(get('amplitude-frozen-conformal-metric-data.json')),traces:ends.map(physicalTraceBudget)},null,2));
