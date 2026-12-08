'use strict';
const {make}=require('./coherent_d2_strip'),{audit}=require('./weld_last_positive');
function geometry(d,pole,g){const n=d.Q/4,t=g.pole,cols=Array.from({length:n+1},(_,i)=>{const q=Math.PI*i/(2*n);return{base:[[0,0,pole.height],[-1,0,0],[],[0,0,pole.acc0+pole.acc2*Math.cos(2*q)]]};}),str=make({...d,gs:[...d.gs,{s:t,pts:cols}]}),times=d.gs.map(v=>v.s);
 const prepare=t=>{const o=str.prepare(t),r=g.at(t).r;return q=>[0,1,0,2,1,0].map((a,j)=>{const b=[0,0,1,0,1,2][j],p=o(q,a,b),c=Math.cos(q),s=Math.sin(q);return [(c*p[0]+s*p[1])*r**-b,(-s*p[0]+c*p[1])*r**-b,p[2]*r**-b];});};return{times,prepare,Q:d.Q,cut:g.cut,finish:d.blendFinish??g.cut+.52,tip:g.pole,receipt:{pole,cap:{poleC:Math.abs(pole.acc0)+Math.abs(pole.acc2)}}};}
function evaluate(d,pole,g,opts={}){return audit(d,g,geometry(d,pole,g),opts);}
module.exports={geometry,evaluate};
