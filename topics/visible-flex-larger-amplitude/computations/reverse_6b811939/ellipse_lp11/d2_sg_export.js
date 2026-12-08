'use strict';
const fs=require('fs'),D=require('./ellipse_closed_xyz'),S=require('./d2_sg_lightcone'),J=require('./d2_sg_closed');
const cfg=JSON.parse(process.argv[2]),opt=J.makeProvider(cfg,S.ellipseControls());
const p=D.plan(opt),out=process.argv[3]; const block=new Float64Array(p.N*(p.Q+1)*6*3);
let k=0;for(const row of p.rows)for(const cell of row)for(const jet of cell)for(const v of jet)block[k++]=v;
fs.writeFileSync(out+'.dat',Buffer.from(block.buffer));fs.writeFileSync(out+'.json',JSON.stringify({s:p.s,dirs:p.dirs,Q:p.Q,n:p.n,ang:p.ang,metric:p.s.map(t=>opt.exactMetric(t))}));
