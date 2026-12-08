'use strict';
// An exact positional angle evaluation. The finite polynomial–Fourier shoulder
// produces every spatial jet; cap interface uses the continuous polar donor.
const P=2*Math.PI/3,rot=(v,t)=>[Math.cos(t)*v[0]-Math.sin(t)*v[1],Math.sin(t)*v[0]+Math.cos(t)*v[1],v[2]];
function clock(g,s){function at(p){const a=g(s,p),y=[6,9,12,17,20,23].map(k=>rot(a.slice(k,k+3),p));return {a:p,as:0,ass:0,ap:1,asp:0,app:0,v:{X:y[0],U:y[1],V:y[2],ss:y[3],sp:y[4],pp:y[5],g:a.slice(0,3)}};}return {at,lift(p,h,hs=0,hss=0){const o=at(p).v,t=at(p+h).v;return {x:t.X,us:t.U.map((a,i)=>a+hs*t.V[i]),vq:t.V,ss:t.ss.map((a,i)=>a+2*hs*t.sp[i]+hs*hs*t.pp[i]+hss*t.V[i]),sp:t.sp.map((a,i)=>a+hs*t.pp[i]),pp:t.pp,target:o.g,p0:p,p:p+h,error:0};}};}
module.exports={clock};
