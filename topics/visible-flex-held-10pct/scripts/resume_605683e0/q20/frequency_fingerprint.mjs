import {createHash} from 'node:crypto';
import {endianness} from 'node:os';

// The complete finite residual and lossless block encoding of its nodal Jacobian.
export function fingerprint(ev, states, target, scales, far) {
  const M=target.length, K=2*M, depth=1152;
  if(endianness()!=='LE' || ![24,32,48].includes(M) || states.length!==depth+1 ||
     scales.length!==depth+1 || far.length!==M || ev.residuals.length!==depth || ev.flows.length!==depth)
    throw Error('Different complete frequency-refinement domain');
  const f=createHash('sha256'),j=createHash('sha256'),w=createHash('sha256');
  function add(h, values, n) {
    if(values.length!==n) throw Error('Incomplete original finite block');
    const x=values instanceof Float64Array?values:Float64Array.from(values);
    if(!x.every(Number.isFinite))throw Error('Nonfinite original finite block');
    h.update(Buffer.from(x.buffer,x.byteOffset,x.byteLength));
  }
  f.update(`f64le:cut[${M}],shoot[${depth},${K}],far[${M}]`);
  j.update(`f64le:nodal[1153,${K}];cut=[I,0];shoot(i)=[-I,J_i];far=[-diag(G),I]`);
  add(f,Float64Array.from(target,(v,k)=>states[0][k]-v),M);
  for(let i=0;i<depth;i++){add(f,ev.residuals[i],K);add(j,ev.flows[i].J,K*K);}
  add(f,ev.end,M);add(j,far,M);add(w,scales,depth+1);
  return {rows:(depth+1)*K,flow_jacobian_entries:depth*K*K,
    f_sha256:f.digest('hex'),jacobian_sha256:j.digest('hex'),row_scales_sha256:w.digest('hex')};
}
