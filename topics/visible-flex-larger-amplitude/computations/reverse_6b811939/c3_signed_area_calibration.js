'use strict';
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function collar(s,width){const t=s/width;if(t<=0||t>=1)return [0,0,0];const g=t*(1-t),d=1-2*t;return [64*g**3,192*g*g*d/width,384*(g*d*d-g*g)/width**2];}
function jets(Y,s,w,beta){
 const [v,ws,wss]=collar(s,w),k=1+beta*v,d=beta*ws,dd=beta*wss,[X,U,V,A,B,C]=Y,o=[X[0],X[1],X[2]-2.4],out=Y.map(q=>q.map(x=>k*x));out[0][2]+=(1-k)*2.4;
 for(let j=0;j<3;j++){out[1][j]+=d*o[j];out[3][j]+=2*d*U[j]+dd*o[j];out[4][j]+=d*V[j];}return out;
}
function table(width){return {width,cells:[],difference:0,base:0,area:0};}
function add(row,Y,Y0,s,weight){
 const [X,U,V]=Y,c=cross(U,V),c0=cross(Y0[1],Y0[2]),l=Math.hypot(...c),l0=Math.hypot(...c0),delta=c.map((v,i)=>v-c0[i]);
 row.difference+=weight*dot(delta,c.map((v,i)=>v+c0[i]))/(l+l0);row.base+=weight*l0;row.area+=weight*l;
 const [v,d]=collar(s,row.width);if(!v)return;
 const ov=cross([X[0],X[1],X[2]-2.4],V),k=c.map((u,i)=>v*u+d*ov[i]);
 row.cells.push([weight,v,l,dot(c,k),dot(k,k)]);
}
function response(row,beta){
 let value=row.difference,derivative=0,minDensity=Infinity;for(const [w,v,l,b,d] of row.cells){const z=Math.sqrt(l*l+beta*(2*b+beta*d));
 if(!(z>0&&1+beta*v>0))throw Error('degenerate dilation');
 value+=w*beta*(v*z+(2*b+beta*d)/(z+l));derivative+=w*(v*z+(1+beta*v)*(b+beta*d)/z);minDensity=Math.min(minDensity,(1+beta*v)*z);}
 return {value,derivative,minDensity};
}
function solve(row){const zero=response(row,0),scale=Math.abs(zero.value/zero.derivative),limit=Math.max(1e-7,2*scale+1e-5);if(!(limit<.2))return {found:false,scale};
 let lip=0;for(const [w,v,l,b,d] of row.cells){const K=Math.sqrt(d),lo=l-limit*K;if(!(lo>0))return {found:false,scale,reason:'density envelope'};lip+=w*(2*Math.abs(v)*K+(1+limit*Math.abs(v))*d/lo);}
 const margin=Math.abs(zero.derivative)-limit*lip,a=response(row,-limit),b=response(row,limit);
 if(!(margin>0&&a.value*b.value<=0))return {found:false,margin,scale,limit,bracket:[a.value,b.value]};
 let beta=0;for(let i=0;i<12;i++){const v=response(row,beta);if(Math.abs(v.value)<2e-15*row.base)break;beta-=v.value/v.derivative;if(Math.abs(beta)>limit)throw Error('left area bracket');}
 const f=response(row,beta);return {found:true,beta,derivative:zero.derivative,derivativeLowerForFiniteTable:margin,betaLimit:limit,initialRelative:zero.value/row.base,finalRelative:f.value/row.base,minDensityOnSupport:f.minDensity};}
module.exports={collar,jets,table,add,response,solve};
