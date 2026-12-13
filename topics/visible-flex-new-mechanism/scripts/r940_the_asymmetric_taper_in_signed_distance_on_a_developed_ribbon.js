"use strict";
function sin(x){
 let t=x,u=x;
 for(let i=1;i<=10;i++){t*= -x*x/(2*i*(2*i+1));u+=t}
 return u
}
function cos(x){return 1-2*sin(x/2)**2}
function norm(x,y){let a=x*x+y*y,z=Math.sqrt(a);if(!(z>0.1&&z<5&&Math.abs(z*z-a)<1e-13))throw Error();return z}
function verify(){
 const A=.95,R=.267,D=.034,c0=.0159,t=.91,flow=1.6;
 let o={cur2:0,om:0,kg:0,ch:0,cur:0,S:1,J:0,win:0,base:0,X:0}
 for(let i=0;i<1000;i++){
  let p=c0+(t-c0)*(i/1000)**2,q=c0+(t-c0)*((i+1)/1000)**2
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
  let F=cc*h/sin(p),J;
  let S=(1+R*y)/(V*M),ct=a/(v*M),sh=Math.min(1,(1+R*x)/(v*L));
  let h3=l*.925,al=.05+l/3,ar=.27+l/3;
  if(h3>.01){
    let fl=1-(q-.0159)/h3,fr=.66+(p>.3176?(.3176-p)/.884:(.3176-p)/h3)
    function inv(u){return u<=0?0:u<.175675?Math.sqrt(u*.3848):u<.824325?.13+.74*u:u<1?1-Math.sqrt((1-u)*.3848):1}
    al=Math.max(al,.05+1.25*inv(fl)-.0001);ar=Math.max(ar,.27+1.25*(1-inv(fr))-.0001)
  }
  let b0=l===0?0:1.083*Math.min(al,ar),d0=D,len=.09,xfoot=.107*ct;
  for(let it=0;it<6;it++){
    let f=Math.max(0,b0-xfoot),z=f<=.03?0:f<.56?(f-.03)**2/(.53*.80):f<.83?1-(.83-f)**2/(.27*.80):1;
    d0=Math.min(d0,D-(D-.003)*.94*z+.00001);
    len=Math.min(len,d0/(S-.98*len));
    xfoot=Math.min(xfoot,len*ct*1.17)
  }
  J=A*(1+a*a)+((q<.25||q<.49&&l>.70?0:3)+(q<.3175?0:a*F))/km;
  let W=len/L,den=1+R*x-W*J,chi=x/den;
  let H=q+xfoot*(h+3*xfoot),gp1=1.56;
  if(H<.24999)gp1=A/(1+R*K(H));
  let beta=.087;
  
  let kn=chi*Math.min(1,sh+1.6*xfoot*ct+ct*beta)**2,
  kn0=chi*Math.min(1,sh+1.6*xfoot*ct)**2;
  let gt=H<.035?gp1+(q<.0165?0:.21):Math.min(gp1,1.01)+.31;
  let d2=Math.min(d0,.016), W2=Math.min(W,d2/(L*(S-.04))),ch2=x/(1+R*x-W2*J),kn2=kn*ch2/chi;
  let cur1=norm(gt/(1-d2*gt),kn2);
  let cur0=norm(gp1/(1-d0*gp1),kn0);
  let k2=Math.min(gp1,1.01),cur2=norm(k2/(1-d0*k2),kn);
  let cur=Math.max(cur0,cur1,cur2);
  for(let [key,z] of Object.entries({kg,om:g+3*R/v,ch:chi,cur2,cur,J,win:W*J,base:x/(1-W*J),X:x})){
    if(z>o[key]){o[key]=z;}
  }
  o.S=Math.min(o.S,S)
 }}
 return o
}
console.log(verify())