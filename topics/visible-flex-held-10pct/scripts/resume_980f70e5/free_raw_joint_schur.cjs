'use strict';
// Full endpoint derivative after eliminating the collocated original interior equations.
function endpointResponse({K,grid,y,co,eq,raw,radius,read,endpoints,ports,bandSolve,hex}, selectedModes=null, observe=null, rightDerivative=null) {
    const nx=grid.length,d=2*K+1;
    const base=read(y,endpoints(co),1,true);
    const interior=base.F.reduce((m,x)=>Math.max(m,Math.abs(x)),0);
    if(interior>2e-10) throw Error('The original interior is not converged.');
    const modes=Array.isArray(selectedModes)?selectedModes:[...new Set([...Array.from({length:K},(_,i)=>2*i+2),68,70])];
    if(!modes.length || new Set(modes).size!==modes.length || modes.some(m=>!Number.isInteger(m) || m<2 || m%2 || !raw.even.includes(m) || !raw.odd.includes(m-1) || !raw.odd.includes(m+1))) throw Error('Invalid requested material shape modes.');
    const columns=[...modes.map(m=>['z',m]),...modes.map(m=>['p',m])];
    const rhs=base.F.map(()=>new Float64Array(columns.length)),direct=[], steps=[];
    function boundary(component,mode,offset) {
        const curve=JSON.parse(JSON.stringify(raw));
        if(component==='z') {
            const i=curve.even.indexOf(mode);if(i<0)throw Error('Missing angular mode '+mode);
            curve.z_even_cos_hex[i]=hex(curve.z_even_cos_hex[i])+offset;
        } else {
            for(const [odd,sign] of [[mode-1,-1],[mode+1,1]]) {
                const i=curve.odd.indexOf(odd);if(i<0)throw Error('Missing angular mode '+odd);
                curve.x_odd_cos_hex[i]=hex(curve.x_odd_cos_hex[i])+offset/2;
                curve.y_odd_sin_hex[i]=hex(curve.y_odd_sin_hex[i])+sign*offset/2;
            }
        }
        const right=ports(eq,curve,K,radius).right(Array(K).fill(0));
        return {B:[...Array(K+1).fill(0),...right.N.slice(1)],H:[...Array(K).fill(0),...right.M,right.N[0]]};
    }
    for(let i=0;i<columns.length;i++) {
        if(rightDerivative){
            const v=rightDerivative(raw,K,radius,columns[i]);
            if(!v||v.M.length!==K||v.N.length!==K+1||![...v.M,...v.N].every(Number.isFinite))throw Error('Invalid analytic original-port derivative');
            direct[i]=[...Array(K).fill(0),...v.M,v.N[0]];steps.push(null);
            for(let j=0;j<K;j++)rhs[rhs.length-K+j][i]=v.N[j+1];
            continue;
        }
        const [type,mode]=columns[i];let delta=type==='p'?1e-10/(1+(mode/18)**4):1e-9/(1+(mode/10)**4);
        let plus,minus;
        for(let tries=0;tries<12;tries++){try{plus=boundary(type,mode,delta);minus=boundary(type,mode,-delta);break}catch(e){if(!String(e).includes('positive branch'))throw e;delta/=2}}
        if(!plus||!minus)throw Error('No two-sided regular trial for '+type+mode);
        steps.push(delta);
        const dz=plus.B.map((v,j)=>(v-minus.B[j])/(2*delta));
        direct[i]=plus.H.map((v,j)=>(v-minus.H[j])/(2*delta));
        for(let j=0;j<=K;j++) rhs[j][i]=dz[j];
        for(let j=0;j<K;j++) rhs[rhs.length-K+j][i]=dz[K+1+j];
    }
    const J=[1,...eq.core_frequencies.map((m,i)=>(1-m*m)*hex(eq.core_coefficients_hex[i]))],mean=[1,...Array.from({length:K},(_,i)=>.5*(J[i+1]||0))];
    const directions=bandSolve(base.cells,K,mean,rhs);
    if(observe) observe({K,grid,y,eq,raw,hex,radius},directions,columns);
    const index=[...Array.from({length:K},(_,i)=>i),...Array.from({length:K},(_,i)=>(nx-1)*d+i),(nx-1)*d+K];
    const jac=index.map((row,i)=>columns.map((_,j)=>directions[row][j]-direct[j][i]));
    const n=y[0].slice(K),L=J.length+n.length-1;
    function product(t){const b=Array(L).fill(0);for(let i=0;i<t.length;i++)for(let j=0;j<J.length;j++){const v=t[i]*J[j]/2;b[i+j]+=v;b[Math.abs(i-j)]+=v}return b}
    const b=product(n),panels=256,mult=Array(L).fill(0);let G=0;
    const gx=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],gw=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
    for(let j=0;j<panels;j++)for(let k=0;k<4;k++)for(const sign of [-1,1]){const t=(j+.5+sign*gx[k]/2)*Math.PI/(2*panels),sf=Array.from({length:L},(_,i)=>i?Math.sin(2*i*t)/(2*i):0),phi=t-b.reduce((v,a,i)=>v+a*sf[i],0),weight=J.reduce((v,a,i)=>v+a*Math.cos(2*i*t),0)*gw[k]*Math.PI/(4*panels);G+=weight*(Math.sin(phi)-Math.cos(phi));const q=-weight*(Math.cos(phi)+Math.sin(phi));for(let i=1;i<L;i++)mult[i]+=q*sf[i]}
    const gapJac=columns.map((col,j)=>{let v=n.map((_,i)=>directions[K+i][j]);const db=product(v);return db.reduce((s,c,i)=>s+c*mult[i],0)});
    const result={steps,order:K,nodes:nx,interior,gap:G,gapJac,columns:columns.map(c=>c.join('')),base:base.H,J:jac};
    if(rightDerivative)result.derivative_method='analytic-original-port';
    return result;
}

module.exports={endpointResponse};
