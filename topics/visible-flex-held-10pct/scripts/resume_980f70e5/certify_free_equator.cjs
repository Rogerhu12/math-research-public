'use strict';
// Fixed-point integer arithmetic. Q is a common exact denominator for every input word.
const Q=1n<<160n;
function word(s) {
    const m=s.match(/^(-?)0x([0-9a-f]+)(?:\.([0-9a-f]+))?p([+-]?\d+)$/i);
    if(!m) throw Error('Invalid binary64 Fourier word '+s);
    const frac=m[3]||'', value=BigInt('0x'+m[2]+frac);
    const shift=160+Number(m[4])-4*frac.length;
    if(shift<0 && (value% (1n<<BigInt(-shift)))!==0n) throw Error('The exact denominator is too small.');
    return (m[1]? -1n:1n)*(shift>=0?value<<BigInt(shift):value>>BigInt(-shift));
}
function certify(eq,trace) {
    const abs=v=>v<0n?-v:v, total=a=>a.reduce((s,v)=>s+v,0n), ceil=(x,y)=>(x+y-1n)/y;
    const J=[Q,...eq.core_frequencies.map((m,i)=>{
        if(m!==2*i+2) throw Error('Nonconsecutive reference frequencies.');
        return BigInt(1-m*m)*word(eq.core_coefficients_hex[i]);
    })];
    if(trace.M_even.some(s=>word(s)!==0n)) throw Error('Nonzero left M coefficient.');
    const inN=trace.N_even.map(word);
    // Store N over 2Q^2. Its constant is reconstructed from the complete physical mean.
    const denN=2n*Q*Q;
    const n=[-denN-total(inN.map((v,i)=>v*(J[i+1]||0n))),...inN.map(v=>2n*Q*v)];
    const correction=n[0]-word(trace.Nmean_stored)*2n*Q;
    const lowN=-n[0]-total(n.slice(1).map(abs)),lowJ=Q-total(J.slice(1).map(abs));
    if(lowN<=0n || lowJ<=0n) throw Error('Fourier enclosure does not separate the signs.');
    // cos(a)cos(b)=[cos(a+b)+cos(a-b)]/2. All coefficients of N J are now over 4Q^3.
    const denB=2n*Q*denN, b=Array(n.length+J.length-1).fill(0n);
    for(let i=0;i<n.length;i++)for(let j=0;j<J.length;j++){
        const v=n[i]*J[j]; b[i+j]+=v; b[Math.abs(i-j)]+=v;
    }
    if(b[0]!==-denB) throw Error('Failure of exact physical mean.');
    const phase=total(b.slice(1).map((v,j)=>ceil(abs(v)*Q,denB*BigInt(2*j+2))));
    const Gref=2n*total(eq.core_coefficients_hex.filter((v,i)=>i%2===0).map(word));
    // |G-Gref| <= pi/sqrt(2) sup|phi-xi| < 9/4 sup|phi-xi|.
    const allowance=ceil(9n*phase,4n);
    const frac=(x,d)=>[x.toString(),d.toString()];
    return {min_J:frac(lowJ,Q),min_minus_N:frac(lowN,denN),mean_correction:frac(correction,denN),
            max_normal_angle_difference:frac(phase,Q),G: [frac(Gref-allowance,Q),frac(Gref+allowance,Q)],
            above_2994:(Gref-allowance)*10000n>2994n*Q};
}
if(require.main===module) {
    const fs=require('node:fs'),crypto=require('node:crypto');
    const [support,words]=process.argv.slice(2),data=fs.readFileSync(support),trace=JSON.parse(fs.readFileSync(words));
    if(crypto.createHash('sha256').update(data).digest('hex')!==trace.support_sha256) throw Error('Reference chart SHA mismatch.');
    const result=certify(JSON.parse(data),trace);
    console.log(JSON.stringify(result,null,2));
    if(!result.above_2994) process.exitCode=1;
}
module.exports={certify};
