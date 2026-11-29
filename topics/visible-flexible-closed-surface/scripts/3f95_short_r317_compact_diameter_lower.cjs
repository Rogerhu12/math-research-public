#!/usr/bin/env node
'use strict';
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const crypto=require('node:crypto');
const file=path.join(__dirname,'2ecf-adjacent-low-ports-directed-geometry.cjs');
const input=fs.readFileSync(file);
const identity=crypto.createHash('sha256').update(input).digest('hex');
if(identity!=='045e7d5425d926a5ab8db3862def35bcf60fa73020f8a2becb5e3b92912a031e')
  throw Error('Different actual R317 arm, frame or outward arithmetic');
const probe=`
{
  const cur=curve(4096),fl=flat(kappa,.27);
  const first=limbRows(specs[0],768),second=limbRows(specs[1],768);
  const a=pointInFrame(frame2(cur,0,etaMax,fl),first.witness(9,-1));
  const b=pointInFrame(frame2(cur,1,etaMax,fl),second.witness(63,-1));
  const distance=mag(sminus(a,b));
  if(distance[0]<=3.72039957)throw Error('Original complete-arm diameter witness was not obtained');
  ({first:a,second:b,diameter_witness:distance,indices:[[9,-1],[63,-1]],
    normalized_phase:'tight eta=1.15',whole_surface_diameter_lower:3.72039957})
}`;
const result=vm.runInNewContext(input.toString('utf8')+probe,Object.create(null));
console.log(JSON.stringify({source_sha256:identity,...result}));
