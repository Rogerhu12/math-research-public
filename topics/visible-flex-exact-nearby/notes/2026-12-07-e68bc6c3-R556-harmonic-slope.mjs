import {readFileSync} from 'node:fs';
import {deserialize} from 'node:v8';
import {createHash} from 'node:crypto';
import {I, Z, sub, div, add, abs, mul, toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

export function globalFrozenSlope(harmonic) {
  const {H, time} = harmonic;
  if (time.length !== 848 || H.length !== 848 || H.some(row => row.length !== 25)) throw Error('unexpected harmonic field');
  let upper = 0n;
  for (let i = 1; i < time.length; i++) {
    const dt = sub(I(time[i]), I(time[i - 1]));
    if (dt[0] <= 0n) throw Error('nonpositive clock step');
    let onCell = Z;
    for (let j = 0; j < 25; j++) {
      const m = abs(div(sub(I(H[i][j]), I(H[i - 1][j])), dt));
      onCell = add(onCell, [0n, m]);
    }
    if (onCell[1] > upper) upper = onCell[1];
  }
  const scalarUpper = [upper, upper], zUpper = mul(scalarUpper, I('1.999479957'));
  if (zUpper[1] >= I('2.237')[0]) throw Error('frozen slope exceeds receipt');
  return {scaleBits:160, finiteElementSlopeQ160:String(upper), finiteElementSlope:toFloat(scalarUpper), frozenProfileSlope:toFloat(zUpper)};
}
if (process.argv[1]?.endsWith('R556-harmonic-slope.mjs')) {
  const input = readFileSync(process.argv[2]);
  const raw = createHash('sha256').update(input).digest('hex');
  if (raw !== '089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb') throw Error('wrong public physical state');
  console.log(JSON.stringify(globalFrozenSlope(deserialize(input).harmonic)));
}
