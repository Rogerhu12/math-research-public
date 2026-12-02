/** Enclose the original normalized keep Fourier multiplier from the R224 signed preimage identity. */
import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';

const hash = data => createHash('sha256').update(data).digest('hex');
const [changedPath, directionPath, resultPath] = process.argv.slice(2);
if (!resultPath) throw Error('Supply raw-100.json, direction.json and an output path');
const changed = readFileSync(changedPath), direction = readFileSync(directionPath);
if (hash(changed) !== '9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7' ||
    hash(direction) !== 'c253093e5fdf818bc956dca948bdec6c0463ed6098b90b3d57f9121017109322') throw Error('physical inputs');
const certify = (raw, direction) => {
    // Scale every real input by 2^300 before forming the original rounding cells.
    const scale = 1n << 300n;
    const floor = (n,d) => n/d - (n < 0n && n%d !== 0n ? 1n : 0n);
    const ceil = (n,d) => -floor(-n,d);
    const abs = n => n < 0n ? -n : n;
    const max = (a,b) => a > b ? a : b;
    const multiplyUp = (a,b) => ceil(a*b,scale);
    const view = new DataView(new ArrayBuffer(8));
    const bits = x => { view.setFloat64(0,x); return view.getBigUint64(0); };
    const fromBits = v => { view.setBigUint64(0,v); return view.getFloat64(0); };
    function scaledFloat(x) {
        if (x === 0) return 0n;
        if (!Number.isFinite(x)) throw Error('nonfinite word');
        const b=bits(x);
        const biased=Number((b >> 52n) & 2047n);
        const mantissa=(b & ((1n << 52n)-1n)) + (1n << 52n);
        const shift=biased-1023-52+300;
        if (biased===0 || shift<0) throw Error('increase fixed-point precision');
        return (b >> 63n ? -1n : 1n) * (mantissa << BigInt(shift));
    }
    function hex(s) {
        const m=s.match(/^(-?)0x([\da-f])\.([\da-f]+)p([+-]?\d+)$/i);
        if (!m || m[3].length>13) throw Error('binary64 hexadecimal word');
        const sign=m[1] ? -1 : 1;
        return sign*(parseInt(m[2],16)+parseInt(m[3],16)/16**m[3].length)*2**Number(m[4]);
    }
    const changedWords=[...raw.x_odd_cos_hex,...raw.y_odd_sin_hex,raw.z_mean_hex,...raw.z_even_cos_hex].map(hex);
    const changes=direction.delta_X_hex.map(hex);
    if (changedWords.length!==265 || changes.length!==265 || raw.direction_fraction!=='1' ||
        raw.R_hex!=='0x1.2e147ae147ae1p-2' ||
        raw.starting_raw_curve!=='ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3' ||
        !raw.odd.every((k,j)=>k===2*j+1) || !raw.even.every((k,j)=>k===2*j+2)) {
        throw Error('physical coefficient layout');
    }
    const originalMid=[], originalRadius=[];
    let singletons=0;
    for (let j=0; j<changedWords.length; j++) {
        const y=changedWords[j], delta=scaledFloat(changes[j]), near=y-changes[j];
        if (!Number.isFinite(y) || y===0 || near===0) throw Error('unexpected zero or nonfinite word');
        const b=bits(y), q=scaledFloat(y), step=y<0 ? -1n : 1n;
        const before=scaledFloat(fromBits(b-step)), after=scaledFloat(fromBits(b+step));
        if ((q+before)%2n || (q+after)%2n) throw Error('rounding midpoint precision');
        const lo=(before+q)/2n-delta, hi=(after+q)/2n-delta;
        const bnear=bits(near), s=near<0 ? -1n : 1n;
        const down=scaledFloat(fromBits(bnear-s)), up=scaledFloat(fromBits(bnear+s));
        let center=scaledFloat(near);
        if (center<lo || center>hi) {
            const candidates=[down,up].filter(v=>lo<=v && v<=hi);
            if (!candidates.length) throw Error('no original binary64 preimage');
            center=candidates[0];
        }
        const singleton=center===scaledFloat(near) && down<lo && up>hi;
        if (singleton) singletons++;
        originalMid.push(center);
        originalRadius.push(singleton ? 0n : max(abs(lo-center),abs(hi-center)));
    }
    function convolution(a,b) {
        const out=Array(a.length+b.length-1).fill(0n);
        for (let i=0; i<a.length; i++) {
            if (!a[i]) continue;
            for (let j=0; j<b.length; j++) if (b[j]) out[i+j]+=a[i]*b[j];
        }
        return out;
    }
    // (1-s/1024)^(-1024) is an upper bound for exp(s).
    function weights(numerator,denominator,degree) {
        let step=ceil(1024n*denominator*scale,1024n*denominator-numerator);
        for (let j=0; j<10; j++) step=multiplyUp(step,step);
        const w=[scale];
        for (let k=0; k<degree; k++) w.push(multiplyUp(w[k],step));
        return w;
    }
    const w=weights(3n,40n,1056);
    const R=scaledFloat(hex(raw.R_hex)), den=4n*R*R;
    const speedSquared=Array(705).fill(0n);
    let inputSpeedError=0n;
    for (let field=0; field<3; field++) {
        const v=Array(353).fill(0n);
        let norm=0n, error=0n;
        for (let j=0; j<88; j++) {
            const k=field===2 ? 2*(j+1) : 2*j+1;
            const index=field===2 ? 177+j : 88*field+j;
            v[176+k]=BigInt(k)*originalMid[index];
            v[176-k]=(field===1 ? 1n : -1n)*v[176+k];
            norm+=multiplyUp(BigInt(k)*abs(originalMid[index]),w[k]);
            error+=multiplyUp(BigInt(k)*originalRadius[index],w[k]);
        }
        inputSpeedError+=multiplyUp(2n*norm+error,error);
        const sq=convolution(v,v), sign=field===1 ? 1n : -1n;
        for (let j=0; j<sq.length; j++) speedSquared[j]+=sign*sq[j];
    }
    speedSquared[352]-=den;
    const p=speedSquared.filter((v,j)=>{
        if (j%2 && v!==0n) throw Error('odd speed mode');
        return j%2===0;
    });
    const pError=ceil(inputSpeedError*scale*scale,R*R);
    let u=pError;
    for (let j=0; j<p.length; j++) u+=ceil(abs(p[j])*w[2*Math.abs(j-176)],den);
    if (100000n*u>=4n*scale) throw Error('binomial series domain');
    const square=convolution(p,p), cube=convolution(p,square), M=528;
    const cubicDen=16n*den**3n;
    const plusMean=cubicDen+8n*den**2n*p[176]-2n*den*square[352]+cube[M];
    const polynomial=[];
    for (let k=0; k<=M; k++) {
        const minus=(k===0 ? cubicDen : 0n)-8n*den**2n*(p[176+k]??0n)
                   +6n*den*(square[352+k]??0n)-5n*cube[M+k];
        polynomial.push(plusMean*minus);
    }
    const denominator=cubicDen**2n;
    const gap=scale-u, u2=multiplyUp(u,u), u4=multiplyUp(u2,u2);
    const singleError=ceil(u4*scale,gap)+ceil(pError*scale**2n,gap**2n);
    const algebraError=2n*ceil(singleError*scale,gap);
    let omitted=0n, quantized=0n;
    for (let k=0; k<=M; k++) {
        omitted+=ceil((k===0 ? 1n : 2n)*abs(polynomial[k])*w[2*k],denominator);
    }
    const wordDen=1n << 180n, words=[];
    for (let k=0; k<=M; k++) {
        const v=polynomial[k], word=floor(2n*v*wordDen+denominator,2n*denominator);
        const weight=(k===0 ? 1n : 2n)*w[2*k];
        words.push(word);
        omitted-=ceil(abs(v)*weight,denominator);
        quantized+=ceil(abs(v*wordDen-word*denominator)*weight,denominator*wordDen);
        if (10n**19n*(omitted+quantized+algebraError)<scale) break;
    }
    const total=omitted+quantized+algebraError;
    if (10n**19n*total>=scale) throw Error('insufficient signed modes');
    const scaledDecimal=n=>ceil(n*10n**30n,scale).toString();
    const byStrip={};
    for (let j=1; j<=30; j++) {
        const ww=weights(BigInt(j),400n,2*(words.length-1));
        let off=total;
        for (let k=0; k<words.length; k++) {
            const coefficient=words[k]-(k===0 ? wordDen : 0n);
            off+=ceil((k===0 ? 1n : 2n)*abs(coefficient)*ww[2*k],wordDen);
        }
        byStrip[j+'/400']=scaledDecimal(off);
    }
    return {base:raw.starting_raw_curve,direction_sha256:raw.direction_sha256,
        recovery_unique:singletons,uncertain:265-singletons,cap_source_bits:300,strip:'3/40',
        input_p_norm_upper_e30:scaledDecimal(u),p_rounding_upper_e30:scaledDecimal(pError),
        full_algebra_upper_e30:scaledDecimal(algebraError),omitted_upper_e30:scaledDecimal(omitted),
        rounded_upper_e30:scaledDecimal(quantized),full_multiplier_error_upper_e30:scaledDecimal(total),
        original_multiplier_minus_one_by_strip_e30:byStrip,largest_raw_frequency:2*(words.length-1),
        signed_nonnegative_numerators:words.map(String),coefficient_denominator:wordDen.toString()};
};
const data = certify(JSON.parse(changed), JSON.parse(direction));
const result = {source:hash(readFileSync(fileURLToPath(import.meta.url))), changed_raw:hash(changed), R224_changed_ruling:'e2e5546d0aab5e0034fa08d9d5081bc9eb4f13a8dd7ab2248b5f9c368d419f13', ...data};
writeFileSync(resultPath,JSON.stringify(result,null,2)+'\n');
