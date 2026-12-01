'use strict';
const E=require('./3f95_strong_waist_paired_wing_endpoint_graph.cjs');
const V=require('./3f95_strong_waist_paired_wing_terminal_volume.cjs');
const I=require('./3f95_strong_waist_paired_wing_volume_intervals.cjs');
const {p,q,a,s,m,k,n,pi}=I;
function timeBasis(level,index){
 const count=2**level,z=s(p(1),q(2*index+1,count)),T=[p(1),z];
 for(let h=2;h<=8;h++)T.push(s(k(2,m(z,T[h-1])),T[h-2]));
 const mid=[],err=[];for(let h=0;h<=8;h++){
  const x=(T[h][0]+T[h][1])/2,round=I.abs(s(T[h],p(x)));
  // On [-1,1], |T'_h| <= h^2 and the z half-width is 1/count.
  mid.push(x);err.push(Math.min(2+round,round+h*h/count+2e-13));
 }
 return {mid,err};
}
function phaseMoments(all,cell){
 const vals=all.map(B=>B.map(b=>V.physical(b,cell).flat()));
 return Array.from({length:9},(_,d)=>Array.from({length:55},(_,j)=>{
  const mid=[],av=[],r=[];for(let h=0;h<=8;h++){const x=vals[h][j][d],v=(x[0]+x[1])/2;mid.push(v);av.push(Math.abs(v));r.push(I.abs(s(x,p(v))));}
  return {mid,av,r:r.reduce((v,w)=>a(v,p(w)),p(0))[1]};}));
}
function fold(mat,ev,keep){
 return mat.map(row=>{
  const cs=[],err=[],ms=[],sl=[],tail=[];
  for(let j=0;j<55;j++){const z=row[j];let v=0,w=z.r,total=0;
   for(let h=0;h<=8;h++){v+=z.mid[h]*ev.mid[h];w+=z.av[h]*ev.err[h];total+=z.av[h];}
   // Covers two dots, nine products and additions, plus the fixed-point
   // conversion of the center and interval radii.
   err.push(I.R(0,w+2e-13*(1+total))[1]);cs.push(v);ms.push(Math.abs(v));
   if(j<keep)sl.push(ms[j]*Math.ceil(j/2));else tail.push(ms[j]);
  }
  const sum=l=>l.reduce((a,b)=>I.a(a,p(b)),p(0));
  return {mid:cs,base:sum(err.concat(tail)),slope:sum(sl),sum:sum(ms)};
 });
}
function whole(field,donors,beta,opt={}){
 if(!(field instanceof Float64Array))field=Float64Array.from(field);
 const N=opt.N||800,first=opt.first??0,last=opt.last??6*N,angular=opt.angular||64,
  levels=opt.levels||[3,4,5],keep=opt.keep||23,asplit=opt.asplit??2;
 const B=Array.from({length:9},(_,h)=>E.bodies(field,donors,0,beta,h));
 const c=V.mesh(N,p(beta)),sectors=E.sectorTables(angular,asplit,keep),times=Array.from({length:levels.at(-1)+1},(_,lev)=>
  Array.from({length:2**lev},(_,i)=>timeBasis(lev,i)));
 const done={},failed=[],minimum=[Infinity,Infinity,Infinity,Infinity];let mass=0,miss=0;
 for(let i=first;i<last;i++){const cell=c[i],mat=phaseMoments(B,cell);
  function temporal(lev,idx,al,j){
   const mm=fold(mat,times[lev][idx],keep);
   function box(l,h){
    const z=E.evaluate(mm,sectors[l][h],cell,keep);
    if(z&&z.every(v=>v>0)){const key=lev+'/'+l;done[key]=(done[key]||0)+1;
     mass+=2**(levels.at(-1)-lev+asplit-l);for(let x=0;x<4;x++)minimum[x]=Math.min(minimum[x],z[x]);return;}
    if(l<asplit){box(l+1,2*h);box(l+1,2*h+1);return;}
    if(lev<levels.at(-1)){temporal(lev+1,2*idx,l,h);temporal(lev+1,2*idx+1,l,h);return;}
    if(failed.length<10)failed.push([i,lev,idx,l,h,z]);miss++;
   }
   if(al===-1)for(let h=0;h<angular;h++)box(0,h);else box(al,j);
  }
  for(let idx=0;idx<2**levels[0];idx++)temporal(levels[0],idx,-1,0);
 }
 const expected=(last-first)*angular*2**(levels.at(-1)+asplit);
 if(mass+miss!==expected)throw Error('incomplete space-time partition count');
 return {N,first,last,angular,levels,keep,asplit,done,minimum,mass,miss,expected,failed};
}
module.exports={whole,phaseMoments,fold,timeBasis};