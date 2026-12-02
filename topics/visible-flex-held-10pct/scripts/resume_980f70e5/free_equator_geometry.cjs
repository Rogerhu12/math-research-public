'use strict';
function freeGeometry(eq,left,labels,hex,panels=256) {
    const c=eq.core_coefficients_hex.map(hex),J=[1,...c.map((a,i)=>(1-(2*i+2)**2)*a)],K=(left.length-1)/2,n=left.slice(K);
    const Q=1n<<256n;
    function integer(x) {
        if(x===0) return 0n;
        const view=new DataView(new ArrayBuffer(8));view.setFloat64(0,Math.abs(x));
        const bits=view.getBigUint64(0),e=Number(bits>>52n)-1023,shift=256+e-52;
        const mant=(1n<<52n)+(bits&((1n<<52n)-1n));
        if(shift<0) throw Error('Input below fixed-point precision.');
        return (x<0?-1n:1n)*(mant<<BigInt(shift));
    }
    const den=2n*Q*Q;
    const exact=-den-2n*Q*integer(n[0])-n.slice(1).reduce((s,v,j)=>
        s+integer(v)*BigInt(1-(2*j+2)**2)*integer(c[j]||0),0n);
    const shift=Number(exact)/Number(den);
    n[0]+=shift;
    const b=Array(n.length+J.length-1).fill(0);
    for(let i=0;i<n.length;i++)for(let j=0;j<J.length;j++){const w=n[i]*J[j]/2;b[i+j]+=w;b[Math.abs(i-j)]+=w;}
    function data(t) {
        let s=Math.sin(2*t),a=Math.cos(2*t),sin=0,cos=1,phi=t,u=t,jac=1,N=n[0];
        for(let k=1;k<b.length;k++) {
            const next=sin*a+cos*s;cos=cos*a-sin*s;sin=next;
            phi-=b[k]*sin/(2*k);
            if(k<J.length){u+=J[k]*sin/(2*k);jac+=J[k]*cos;}
            if(k<n.length)N+=n[k]*cos;
        }
        return {phi,u,jac,N};
    }
    const gx=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],gw=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
    function integral(l,r) {
        const h=(r-l)/2,mid=(r+l)/2;let x=0,y=0;
        for(let j=0;j<4;j++)for(const sign of [-1,1]){
            const a=data(mid+sign*h*gx[j]);x+=h*gw[j]*a.jac*Math.sin(a.phi);y+=h*gw[j]*a.jac*Math.cos(a.phi);
        }
        return [x,y];
    }
    const width=Math.PI/(2*panels),cum=[[0,0]];
    for(let i=0;i<panels;i++){const v=integral(i*width,(i+1)*width);cum.push(v.map((x,j)=>x+cum[i][j]));}
    const [x0,y0]=cum.at(-1),gamma=[],T=[],normal=[],rho=[],N=[];
    for(const u of labels){
        let xi=u;
        for(let i=0;i<16;i++){let a=data(xi),res=a.u-u;xi-=res/a.jac;if(Math.abs(res)<2e-15)break}
        const z=data(xi),arg=((xi%(2*Math.PI))+2*Math.PI)%(2*Math.PI),q=Math.floor(arg/(Math.PI/2)),t=(q%2? (q+1)*Math.PI/2-arg:arg-q*Math.PI/2);
        const k=Math.max(0,Math.min(panels-1,Math.floor(t/width))),v=integral(k*width,t);
        gamma.push([(Math.cos(xi)<0?-1:1)*(x0-cum[k][0]-v[0]),(Math.sin(xi)<0?-1:1)*(cum[k][1]+v[1]),0]);
        T.push([-Math.sin(z.phi),Math.cos(z.phi),0]);normal.push([Math.cos(z.phi),Math.sin(z.phi),0]);rho.push(-1/z.N);N.push(z.N);
    }
    return {gamma,T,normal,rho,N,x0,y0,G:x0-y0,mean_shift:shift,exact_mean_shift:[exact.toString(),den.toString()]};
}
module.exports={freeGeometry};
