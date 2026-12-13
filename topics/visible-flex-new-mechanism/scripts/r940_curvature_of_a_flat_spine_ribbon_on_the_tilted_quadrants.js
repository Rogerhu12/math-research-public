"use strict";
function sin(x){
 let t=x,u=x;
 for(let i=1;i<=10;i++){t*= -x*x/(2*i*(2*i+1));u+=t}
 return u
}
function cos(x){return 1-2*sin(x/2)**2}
function norm(x,y){let a=x*x+y*y,z=Math.sqrt(a);if(!(z>0.1&&z<5&&Math.abs(z*z-a)<1e-13))throw Error();return z}
function verify(){
 const A=.95,R=.267,D=.012,c0=.0159,t=.91,flow=1.6;
 let o={kg:0,ch:0,cur:0,S:1,J:0,win:0,base:0,X:0}
 for(let i=0;i<2000;i++){
  let p=c0+(t-c0)*(i/2000)**2,q=c0+(t-c0)*((i+1)/2000)**2
  function K(z){return (1-A*cos(z))/sin(z)}
  function C(z){return (A-cos(z))/sin(z)}
  let ko=K(p),ke=K(q),km=p<.31756043&&q>.31756042?.31224:Math.min(ko,ke),k=Math.max(ko,ke)
  let cc=Math.max(Math.abs(C(p)),Math.abs(C(q)));
  for(let j=0;j<110;j++){
  let l=.966*j/110,h=.966*(j+1)/110;if(l*l>6*(q-c0))continue
  let v=norm(1+R*km,R*l),V=norm(1+R*k,R*h),a=h/km,b=l/k,
    L=norm(1,b),M=norm(1,a),
    x=Math.max(k+h*h/k,km+h*h/km),y=km+l*l/k,
    g=R*R*h*h*cc/sin(p)/(v*v),kg=q<.25? Math.max(A,Math.abs(g+3*R/v-A))/v : (A+g+3*R/v)/v;
  let F=cc*h/sin(p),J=Math.max(A*(1+a*a)+((q<.49&&l>.70?0:3)+(q<.3175?0:a*F))/km,(3+a*F)/km-A*(1+b*b));
  let S=(1+R*y)/(V*M),ct=a/(v*M),sh=Math.min(1,(1+R*x)/(v*L));
  let W=D/(L*(S-.025)),den=1+R*x-W*J, chi=x/den;
  let kgfoot=flow;
  if(q<.19){
   let H=q+.029*ct*(h+.09*ct);
   kgfoot=A/(1+R*K(H));
  }
  let kn=chi*Math.min(1,sh+.046*ct*ct)**2;
  let cur=norm(kgfoot/(1-D*kgfoot),kn);
  for(let [key,z] of Object.entries({kg,ch:chi,cur,J,win:W*J,base:x/(1-W*J),X:x})){
    if(z>o[key]){o[key]=z;}
  }
  o.S=Math.min(o.S,S)
 }}
 return o
}
console.log(verify())