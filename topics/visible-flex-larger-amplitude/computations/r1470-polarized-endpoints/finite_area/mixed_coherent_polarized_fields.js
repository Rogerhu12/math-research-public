'use strict';
const O=require('../mixed_regular_mode_interval');
const base=[.13172721778968,2/3,1/3,4/5,4/5,5/6,6/5,2],H=.63,R=.47;
function make(degree=82,points=256){const a=base.slice(),cells=[];const zr=O.run(13172721778968,13172721778968,1e14,39,c=>{const s=Number(1n<<c.shift);cells.push({l:c.i/c.D,h:c.j/c.D,coef:c.coef.map(v=>(Number(v[0])/s+Number(v[1])/s)/2)});}),waist=(zr.h[0]+zr.h[1])/2,sc=-R*R/(6*waist),cs=new Array(degree+1).fill(0);
 function hAt(x){const y=1-x;let l=0,b=cells.length;while(b-l>1){const j=(b+l)>>1;if(cells[j].l<=y)l=j;else b=j;}const c=cells[l],t=(y-c.l)/(4*(c.h-c.l));let z=0;for(let j=c.coef.length-1;j>=0;j--)z=z*t+c.coef[j];return z;}
 for(let j=0;j<points;j++){const th=Math.PI*(j+.5)/points,x=Math.abs(Math.cos(th)),v=sc*hAt(x)/(1+x)**2;for(let k=0;k<=degree;k+=2)cs[k]+=(k?2:1)*v*Math.cos(k*th)/points;}
 function cheb(x){let p=[1,0,0,0],b=[x,1,0,0],v=[cs[0],0,0,0];for(let i=2;i<=degree;i++){const c=b.map((u,k)=>2*(x*u+(k?k*b[k-1]:0))-p[k]);if(i%2===0)for(let j=0;j<4;j++)v[j]+=cs[i]*c[j];p=b;b=c;}return v;}
 const d1=a=>a.slice(1).map((x,i)=>(a.length-1)*(x-a[i])),c0=[1,...a.map(v=>1+v)],c1=d1(c0),c2=d1(c1),c3=d1(c2);
 function bern(p,y){let v=p.slice();for(let l=v.length-1;l>0;l--)for(let i=0;i<l;i++)v[i]+=y*(v[i+1]-v[i]);return v[0];}
 const add=(a,b)=>a.map((x,i)=>x+b[i]),mul=(a,b)=>[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]],scale=(a,t)=>a.map(x=>x*t);
 function at(t){const x=Math.tanh(t),cc=1-x*x,c=Math.sqrt(cc),y=x*x,u=bern(c0,y),d=bern(c1,y),e=bern(c2,y),f=bern(c3,y),ux=2*x*d,uxx=2*d+4*y*e,uxxx=12*x*e+8*x*y*f,b=cheb(x),X=[x,1,0],C=[cc,-2*x,-2],U=[u,ux,uxx],D=[ux,uxx,uxxx],S=b.slice(0,3),Sd=b.slice(1),u1=add(mul(C,D),scale(mul(X,U),-1)),b1=add(mul(C,Sd),scale(mul(X,S),-3)),z0=scale(add(mul(U,b1),scale(mul(u1,S),3)),R/(2*H)),Z=mul(C,z0),r=R*c*u,rx=R*u1[0]/c,rxx=R*(cc*cc*uxx-2*x*cc*ux-u)/(c**3),B=c*cc*b[0],Bx=c*b1[0],Bxx=c*b1[1]-x*b1[0]/c;
 return{r,rx,rxx,z:H*x,B,Bx,Bxx,Z:Z[0],Zx:Z[1],Zxx:Z[2]};}return{a,H,k:2,at,degree,points,coefficientTail:Math.max(...cs.slice(-9).map(Math.abs))};}
module.exports={make};