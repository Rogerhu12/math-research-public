'use strict';
// Full endpoint derivative after eliminating the collocated original interior equations.
function endpointResponse({K,grid,y,co,eq,raw,radius,read,endpoints,ports,bandSolve,hex},maxSupport=16) {
    const nx=grid.length,d=2*K+1;
    const base=read(y,endpoints(co),1,true);
    const interior=base.F.reduce((m,x)=>Math.max(m,Math.abs(x)),0);
    if(interior>2e-10) throw Error('The original interior is not converged.');
    const modes=Array.from({length:Math.min(16,K)},(_,i)=>2*i+2);
    const nc=Math.min(maxSupport/2,K,eq.core_frequencies.length);
    if(!Number.isInteger(nc) || nc<1) throw Error('Invalid maximum support mode.');
    const columns=[...Array.from({length:nc},(_,j)=>['c',2*j+2]),...modes.map(m=>['z',m]),...modes.map(m=>['p',m])];
    const rhs=base.F.map(()=>new Float64Array(columns.length)),direct=[];
    function boundary(component,mode,offset) {
        if(component==='c') {
            const trial=co.slice(); trial[mode/2-1]+=offset;
            return endpoints(trial);
        }
        const curve=JSON.parse(JSON.stringify(raw));
        if(component==='z') {
            const i=curve.even.indexOf(mode);
            curve.z_even_cos_hex[i]=hex(curve.z_even_cos_hex[i])+offset;
        } else {
            for(const [odd,sign] of [[mode-1,-1],[mode+1,1]]) {
                const i=curve.odd.indexOf(odd);
                curve.x_odd_cos_hex[i]=hex(curve.x_odd_cos_hex[i])+offset/2;
                curve.y_odd_sin_hex[i]=hex(curve.y_odd_sin_hex[i])+sign*offset/2;
            }
        }
        const right=ports(eq,curve,K,radius).right(Array(K).fill(0));
        return {B:[...Array(K+1).fill(0),...right.N.slice(1)],H:[...Array(K).fill(0),...right.M,right.N[0]]};
    }
    for(let i=0;i<columns.length;i++) {
        const [type,mode]=columns[i],delta=type==='p'?1e-9:(type==='z'?1e-8/(1+(mode/5)**3):4e-8/(1+(mode/4)**2));
        const plus=boundary(type,mode,delta),minus=boundary(type,mode,-delta);
        const dz=plus.B.map((v,j)=>(v-minus.B[j])/(2*delta));
        direct[i]=plus.H.map((v,j)=>(v-minus.H[j])/(2*delta));
        for(let j=0;j<=K;j++) rhs[j][i]=dz[j];
        for(let j=0;j<K;j++) rhs[rhs.length-K+j][i]=dz[K+1+j];
    }
    const directions=bandSolve(base.cells,K,null,rhs);
    const index=[...Array.from({length:K},(_,i)=>i),...Array.from({length:K},(_,i)=>(nx-1)*d+i),(nx-1)*d+K];
    const jac=index.map((row,i)=>columns.map((_,j)=>directions[row][j]-direct[j][i]));
    return {order:K,nodes:nx,interior,columns:columns.map(c=>c.join('')),base:base.H,J:jac};
}
module.exports={endpointResponse};
