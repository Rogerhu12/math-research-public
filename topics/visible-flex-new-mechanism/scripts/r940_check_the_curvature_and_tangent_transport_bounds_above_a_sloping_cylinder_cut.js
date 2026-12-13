'use strict';
// Uniform interval averages for the sloping terminal labels. No surface mesh is used.
const A=.02,B=.75,C=.02,D=.64,wa=.04,wb=.14,wc=.08,wd=.16;
const r=.9989,k=1/r,b=1.002,J=.012,s=.0087,delta=.0003;
const gap=(1.0000012*k)**2-1/b**2;
function trig(x,m) {
  if(!(x>=0&&x<=.65))throw Error('angle');
  let z=m?x:1,w=z;
  for(let i=2+m;i<=18+m;i+=2){z*=-x*x/(i*(i-1));w+=z;}
  return w;
}
const sn=y=>b*trig(y/b,1),rho=y=>trig(y/b,0);
// A spherical rectangle of width w from v=y to y+h.
function sphere(w,y,h){
 const per=(rho(y)+rho(y+h))*w+2*h;
 return 1.000004*r/2*(gap*w*(sn(y+h)-sn(y))+.00087*(per+.125));
}
// Variable lower edge v=-J-x and fixed upper edge v=C.
function start(x,w){
 const h=J+x+w/2,per=2*(h+C)+w*(rho(C)+1.414214);
 return 1.000004*r/(2*rho(C))*((k*k*1.0000025*h+gap*sn(C))*w+.00405*(per+.05));
}
const height=D-C-(wc+wd)/2,width=B-A-(wa+wb)/2;
const up=(rho(D-wd)-rho(D))/wd,low=(rho(C)-rho(C+wc))/wc;
function vertical(x,w){
 const f=start(x,w)/w,g=sphere(w,C,D-C)/(w*rho(D));
 const time=J+x+w/2+(C+wc/2+D-wd/2)/2+.003;
 return (k*1.000003*(f+g+s*time+delta)+s)*height+delta;
}
function horizontal(y,h){return sphere(B-A,y,h)/h+s*width+delta;}
function loss(){
 let v=sphere(B-A,C,D-C)/rho(D);
 for(let i=0;i<7;i++){
   const x=A+i*.105,w=i===6?.1:.105,z=J+x+w;
   const f=s*(z+D)+delta+.009;
   v+=(1.000002*k*(z+C)/2+f)*start(x,w)+w*f*f/2;
 }
 return v*up;
}
const price=width*(up-low);
const costs=[vertical(A,wa),vertical(B-wb,wb),horizontal(C,wc),horizontal(D-wd,wd),loss()];
const residual=price-costs.reduce((a,b)=>a+b,0);
if(!(residual>.0045))throw Error('insufficient separation');
console.log(JSON.stringify({price:Math.floor(1e8*price),costs:costs.map(t=>Math.ceil(1e8*t)),residual:Math.floor(1e8*residual)}));
