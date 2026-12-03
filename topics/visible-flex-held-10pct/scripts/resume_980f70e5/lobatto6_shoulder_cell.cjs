'use strict';
// Four-node original collocation cell, with endpoint Schur Jacobian and C1 dense field.
const q5=Math.sqrt(5);
const c=[0,(5-q5)/10,(5+q5)/10,1];
const A=[
    [0,0,0,0],
    [(11+q5)/120,(25-q5)/120,(25-13*q5)/120,(-1+q5)/120],
    [(11-q5)/120,(25+13*q5)/120,(25+q5)/120,(-1-q5)/120],
    [1/12,5/12,5/12,1/12]
];
function luFactor(input,n) {
    const lu=Float64Array.from(input),piv=new Int32Array(n);
    for(let k=0;k<n;k++){
        let p=k;
        for(let i=k+1;i<n;i++)if(Math.abs(lu[i*n+k])>Math.abs(lu[p*n+k]))p=i;
        const v=lu[p*n+k];
        if(!Number.isFinite(v)||v===0)throw Error('Singular original stage matrix.');
        piv[k]=p;
        if(p!==k)for(let j=0;j<n;j++){const t=lu[k*n+j];lu[k*n+j]=lu[p*n+j];lu[p*n+j]=t;}
        for(let i=k+1;i<n;i++){
            const m=lu[i*n+k]/lu[k*n+k];lu[i*n+k]=m;
            for(let j=k+1;j<n;j++)lu[i*n+j]-=m*lu[k*n+j];
        }
    }
    return {lu,piv,n};
}
function luSolve(factor,input,columns) {
    const {lu,piv,n}=factor,b=Float64Array.from(input);
    for(let k=0;k<n;k++)if(piv[k]!==k)for(let j=0;j<columns;j++){
        const t=b[k*columns+j];b[k*columns+j]=b[piv[k]*columns+j];b[piv[k]*columns+j]=t;
    }
    for(let i=0;i<n;i++)for(let k=0;k<i;k++){
        const v=lu[i*n+k];
        for(let j=0;j<columns;j++)b[i*columns+j]-=v*b[k*columns+j];
    }
    for(let i=n-1;i>=0;i--){
        for(let k=i+1;k<n;k++){
            const v=lu[i*n+k];
            for(let j=0;j<columns;j++)b[i*columns+j]-=v*b[k*columns+j];
        }
        for(let j=0;j<columns;j++)b[i*columns+j]/=lu[i*n+i];
    }
    return b;
}
function lobatto6Cell({y0,y1,t0,t1,evaluate,left,right,jacobian=true,guess=null}) {
    const d=y0.length,n=2*d,h=t1-t0;
    if(!(h>0)||y1.length!==d)throw Error('Invalid original radial cell.');
    left=left||evaluate(y0,t0,jacobian);
    right=right||evaluate(y1,t1,jacobian);
    if(jacobian&&!left.A)left=evaluate(y0,t0,true);
    if(jacobian&&!right.A)right=evaluate(y1,t1,true);
    function hermite(s) {
        return Float64Array.from(y0,(v,k)=>(1-s)**2*(1+2*s)*v+s*(1-s)**2*h*left.f[k]+s*s*(3-2*s)*y1[k]+s*s*(s-1)*h*right.f[k]);
    }
    let y=guess?guess.map(a=>Float64Array.from(a)):[hermite(c[1]),hermite(c[2])];
    function read(z,matrix) {
        const f=[left,evaluate(z[0],t0+c[1]*h,matrix),evaluate(z[1],t0+c[2]*h,matrix),right];
        const G=new Float64Array(n),S=matrix?new Float64Array(n*n):null;
        let peak=0,squared=0;
        for(let a=0;a<2;a++)for(let i=0;i<d;i++){
            const row=a*d+i;
            let v=z[a][i]-y0[i];for(let j=0;j<4;j++)v-=h*A[a+1][j]*f[j].f[i];
            G[row]=v;peak=Math.max(peak,Math.abs(v));squared+=v*v;
            if(matrix)for(let b=0;b<2;b++)for(let k=0;k<d;k++)
                S[row*n+b*d+k]=+(a===b&&i===k)-h*A[a+1][b+1]*f[b+1].A[i*d+k];
        }
        return {f,G,S,peak,squared};
    }
    let final=null,iterations=0;
    const scale=Math.max(1,...y0.map(Math.abs),...y1.map(Math.abs)),tolerance=4e-15*scale;
    for(let it=0;it<10;it++){
        const r=read(y,true);iterations=it+1;
        if(r.peak<=tolerance){final=r;break;}
        const delta=luSolve(luFactor(r.S,n),r.G.map(v=>-v),1);
        let accepted=false,lastError=null;
        for(let fraction=1;fraction>=1/4096;fraction/=2){
            const z=y.map((a,j)=>Float64Array.from(a,(v,k)=>v+fraction*delta[j*d+k]));
            try{
                const test=read(z,false);
                if(test.squared<r.squared){y=z;accepted=true;break;}
            }catch(e){lastError=e;}
        }
        if(!accepted)throw Error('The original local stages rejected the step: '+(lastError||r.peak));
    }
    if(!final)throw Error('The original local stages did not converge.');
    const F=new Float64Array(d);
    for(let i=0;i<d;i++){
        F[i]=y1[i]-y0[i];for(let j=0;j<4;j++)F[i]-=h*A[3][j]*final.f[j].f[i];
    }
    let lo=null,hi=null;
    if(jacobian){
        const columns=2*d,B=new Float64Array(n*columns);
        for(let a=0;a<2;a++)for(let i=0;i<d;i++)for(let k=0;k<d;k++){
            const row=a*d+i;
            B[row*columns+k]=+(i===k)+h*A[a+1][0]*left.A[i*d+k];
            B[row*columns+d+k]=h*A[a+1][3]*right.A[i*d+k];
        }
        const U=luSolve(luFactor(final.S,n),B,columns);
        lo=new Float64Array(d*d);hi=lo.slice();
        for(let i=0;i<d;i++)for(let k=0;k<d;k++){
            let x=-(i===k)-h*A[3][0]*left.A[i*d+k],z=+(i===k)-h*A[3][3]*right.A[i*d+k];
            for(let a=0;a<2;a++)for(let j=0;j<d;j++){
                const v=h*A[3][a+1]*final.f[a+1].A[i*d+j];
                x-=v*U[(a*d+j)*columns+k];z-=v*U[(a*d+j)*columns+d+k];
            }
            lo[i*d+k]=x;hi[i*d+k]=z;
        }
    }
    const H1=hermite(c[1]),H2=hermite(c[2]),bubble=[new Float64Array(d),new Float64Array(d)];
    for(let k=0;k<d;k++){
        const a=(y[0][k]-H1[k])/(c[1]*c[1]*(1-c[1])**2),b=(y[1][k]-H2[k])/(c[2]*c[2]*(1-c[2])**2);
        bubble[1][k]=(b-a)/(c[2]-c[1]);bubble[0][k]=a-c[1]*bubble[1][k];
    }
    return {F,lo,hi,bubble,stage_y:y,stage_residual:final.peak,iterations,negative_margin:Math.min(...final.f.map(v=>v.neg===undefined?Infinity:v.neg))};
}
function denseBubble(bubble,t,h,derivative=0) {
    const p=t*t*(1-t)**2,dp=2*t*(1-t)*(1-2*t);
    return Float64Array.from(bubble[0],(a,k)=>derivative===0?p*(a+t*bubble[1][k]):(dp*(a+t*bubble[1][k])+p*bubble[1][k])/h);
}
module.exports={lobatto6Cell,denseBubble,c,A,luFactor,luSolve};
