import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {selectPhysicalDirections} from './2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs';
const [file,hash,dir]=process.argv.slice(2);
const packet=readVerifiedPhysicalCache(file,hash);
selectPhysicalDirections(packet,dir);
const R=packet.makeRuntime(),metric=R.K.mesh(R.state.gamma,R.state.cfg).metric;
const {grid}=JSON.parse(readFileSync(join(dir,'directional-head.json')));
const data=new Float64Array(2*grid.length);
for(let i=0;i<grid.length;i++){const g=metric.at(grid[i]);data[2*i]=g.w;data[2*i+1]=g.u;}
writeFileSync(join(dir,'geometry.bin'),Buffer.from(data.buffer));
