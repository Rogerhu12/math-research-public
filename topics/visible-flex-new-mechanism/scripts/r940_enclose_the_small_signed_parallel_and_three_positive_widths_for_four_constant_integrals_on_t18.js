'use strict';
// All interval endpoints below are rounded out from the published physical windows.
function outwardGeometry(){
  const err=32*Number.EPSILON,down=x=>x-err*(1+Math.abs(x)),up=x=>x+err*(1+Math.abs(x)),out=(l,h)=>[down(l),up(h)],I=(l,h=l)=>[l,h],Q=(a,b)=>out(a/b,a/b),add=(a,b)=>out(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>out(a[0]-b[1],a[1]-b[0]),neg=a=>[-a[1],-a[0]],mul=(a,b)=>{
    const p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];
    return out(Math.min(p,q,r,s),Math.max(p,q,r,s));
  },div=(a,b)=>{
    if(b[0]*b[1]<=0)throw Error('division by zero');
    return mul(a,out(1/b[1],1/b[0]));
  },sq=a=>[a[0]*a[1]<=0?0:down(Math.min(a[0]*a[0],a[1]*a[1])),up(Math.max(a[0]*a[0],a[1]*a[1]))],scale=(a,k)=>k>=0?out(a[0]*k,a[1]*k):out(a[1]*k,a[0]*k),root=a=>{
    if(a[1]<0)throw Error('negative radicand');
    const l=Math.max(0,a[0]),h=Math.max(l,a[1]),v=Math.max(0,down(Math.sqrt(l))),w=up(Math.sqrt(h));
    if(v>0&&v*v*(1+4*Number.EPSILON)>l||w*w*(1-4*Number.EPSILON)<h)throw Error('square root under-expansion');
    return[v,w];
  };
  return{I,Q,one:I(1),zero:I(0),pi:[3.1415926535897927,3.1415926535897936],add,sub,neg,mul,div,sq,scale,root
};
}



function priceFour(g,steps=8,biasZ=.00065) {
 const {I,Q,pi,add,sub,mul,div,sq,root,neg,scale}=g, z=I(0),twoPi=scale(pi,2);
 const n=[I(1),sub(scale(pi,.5),I(2)),sub(scale(pi,.5),I(2)),sub(I(2),pi)];
 const dot=(a,b)=>a.map((q,i)=>mul(q,b[i])).reduce(add,z);
 const initial=[[18.1068482,18.1069518],[9.1675482,9.1676518],[9.1674644,9.1675356],[6.285,6.30001]];
 const ranges=[[-.000148627,.000625894],[-.000902689,.000745246],[-.000821109,.000494184],[-.000704971,.000561035],[-.003901,.003901]];
 const beta=sub(scale(pi,6),I(16)), e=mul(n[3],beta);
 const N0=dot(initial,n), out=Array.from({length:4},()=>[Infinity,-Infinity]);let boxes=0;
 const zbase=I(biasZ);
 function run(t,box){
 if(t<5){const count=t===4?1:steps;const [a,b]=ranges[t];for(let i=0;i<count;i++){const left=add(I(a),mul(sub(I(b),I(a)),Q(i,count))),right=add(I(a),mul(sub(I(b),I(a)),Q(i+1,count)));run(t+1,[...box,[left[0],right[1]]]);}return}
 const [da,dm,dx,dy,dz]=box,delta=[dm,dx,dy,dz],s=div(dm,twoPi),vx=sub(scale(dx,.25),s),vy=sub(scale(dy,.25),s),vz=sub(s,scale(add(dx,dy),.25));
 const v=[z,vx,vy,vz];
 // The three known output rows of Bv are -dm,-dx,-dy.
 const Bv=[neg(dm),neg(dx),neg(dy),scale(add(vx,vy),4)];
 const c=[da,scale(mul(zbase,add(dz,Bv[3])),2),[scale(mul(sub(initial[1],initial[3]),dx),.5),scale(mul(sub(initial[2],initial[3]),dy),.5),mul(div(sub(sub(initial[3],initial[1]),initial[2]),pi),dm)].reduce(add),scale(dot(delta,v),2),dot(v,Bv)].reduce(add);
 const b=scale([N0,dot(delta,n),mul(beta,zbase),mul(beta,vz)].reduce(add),2);
 const disc=sub(sq(b),scale(mul(e,c),4));if(b[0]<=0||disc[0]<=0)throw Error('non-simple root');
 const Z=div(scale(c,-2),add(b,root(disc)));const changes=[Z,add(vx,mul(n[1],Z)),add(vy,mul(n[2],Z)),add(vz,mul(n[3],Z))];
 for(let i=0;i<4;i++){out[i][0]=Math.min(out[i][0],changes[i][0]);out[i][1]=Math.max(out[i][1],changes[i][1]);}boxes++;
 }
 run(0,[]);return {boxes,out};
}

if(require.main===module){
 const g=outwardGeometry();
 const result=priceFour(g);
 const [z,x,y,h]=result.out;
 if(z[0]<=-.000924||z[1]>=.000858||x[0]<=-.000692||y[0]<=-.000663||h[0]<=-.000593) throw Error('insufficient calibration margin');
 console.log(JSON.stringify(result));
}
module.exports={priceFour};
