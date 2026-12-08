'use strict';
const S=require('./c3_frozen_arc_design'),I=require('./c3_inherit_time'),D=require('./c3_dynamic_shoulder_case'),T=require('./c3_travel_family'),C=require('./c3_selected_case'),W=require('./c3_travel_world_audit');
const dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
function controls(L,K,J,t){const b=S.controls(L,K,J),f=T.travel(L,K,J,t),d=b.d;
 return {d:2*d,n:2*b.n,radial:s=>b.radial(s).map(([i,...v])=>[2*i,...v]),
  angular:p=>[...b.angular(p+t*Math.PI/3),...f.angular(p)],ref:p=>b.angular(p)};
}
function withPrevious(b,t,z){const y=T.shifted(b,t),Q=b.angle.length,model=D.controls(b.L,T.o.k,T.o.j),x=W.coefficients(t,z,T.o.k,T.o.j),angular=b.angle.map(model.angular);
 for(let i=0;i<b.M.rows.length;i++){const row=y.M.rows[i],rr=model.radial(row.s),v=[0,1,2].map(()=>new Float64Array(model.d));
  for(const [k,a,c,d] of rr)for(let j=0;j<model.d;j++){v[0][j]+=a*x[k+j];v[1][j]+=c*x[k+j];v[2][j]+=d*x[k+j];}
  for(let j=0;j<Q;j++){const old=b.M.rows[i].e[j].base,w=row.e[j],curr=w.base.map(p=>p.slice()),pos=[0,0,0],Y=angular[j];for(let k=0;k<model.d;k++)for(let l=0;l<3;l++){
   const A=Y[k][l],B=Y[k][l+3],C=Y[k][l+6],a=v[0][k],d=v[1][k],dd=v[2][k];
   pos[l]+=a*A;curr[0][l]+=d*A;curr[1][l]+=a*B;curr[2][l]+=dd*A;curr[3][l]+=d*B;curr[4][l]+=a*C;}
   const c=Math.cos(b.angle[j]),s=Math.sin(b.angle[j]);row.y[j][0]=row.y[j][0].map((u,k)=>u+[c*pos[0]-s*pos[1],s*pos[0]+c*pos[1],pos[2]][k]);w.base=curr;w.ref=old;
  }
 }return y;
}
function source(read){let src=read('c3_selected_geometry');const rep=(a,b)=>{if(!src.includes(a))throw Error('shared world source mismatch '+a.slice(0,80));src=src.replace(a,b);};
 const x=src.indexOf('const p=phi[j]+integr[j]-integr[0]'),y=src.indexOf('const jets=m.base.map',x);if(x<0||y<=x)throw Error('metric reader');src=src.slice(0,x)+'const p=phi[j],I=m.I,K=m.Kg;'+src.slice(y);
 rep('basis=S.controls(L,o.k,o.j)','basis=adjust(L,o.k,o.j,portion)');
 rep('ang=phi.map(t=>basis.angular(t))','orig=phi.map(basis.ref),ang=phi.map(t=>basis.angular(t))');
 rep('return {p,I,K,jets,bin}','return {p,I,K,jets,ref:m.ref,bin}');
 rep('for(let j=0;j<=Q/2;j++)','for(let j=0;j<Q;j++)');rep('fq=Math.min(par,2*Math.PI/3-par)','fq=par/2');
 rep('cap.push([l*x[0],l*x[1],h+sign*l*x[2]])','cap.push([l*(ca*x[0]+sa*x[1]),l*(-sa*x[0]+ca*x[1]),h+sign*l*x[2]])');
 const b=src.indexOf('const anchor=[];'),e=src.indexOf('function pos(r,j,v)',b);if(b<0||e<=b)throw Error('anchor');
 src=src.slice(0,b)+`const anchor=[];for(let g=0;g<2;g++)for(const j of [0,Q/2])for(const k of [0,2]){const v=zeros(ctrl);for(const [st,b] of basis.radial(chart.mark[0]))for(let m=0;m<nc/2;m++)v[st+g*nc/2+m]=b*orig[j][m][k];anchor.push(v);}
 `+src.slice(e);
 rep('function jets(r,j,V){const a=ang[j],z=r.a[j].jets.map(v=>v.slice());','function jets(r,j,V,ref=false){const a=ref?orig[j]:ang[j],z=(ref?r.a[j].ref:r.a[j].jets).map(v=>v.slice());');
 rep('for(let i=0;i<nc;i++){const y=a[i],f=V[0][i]','for(let i=0;i<a.length;i++){const y=a[i],f=V[0][i]');
 const b2=src.indexOf('function geometry('),e2=src.indexOf('const bins=',b2);
 src=src.slice(0,b2)+`function geometry(r,j,V,ref=false){
 const [u,q,ss,sq,qq]=jets(r,j,V,ref),E=dot(u,u),F=dot(u,q),G=dot(q,q),c=cross(u,q),d=dot(c,c),normal=c.map(v=>v/Math.sqrt(d)),l=dot(normal,ss),m=dot(normal,sq),n=dot(normal,qq),detII=l*n-m*m,cur={u,q,ss,sq,qq,E,F,G,d,normal,l,m,n,detII};
 if(ref)return cur;const a=geometry(r,j,V,true),I=[a.E,a.F,a.G,a.d],e=E-a.E,f=F-a.F,g=G-a.G,lambda=eig(e,f,g,...I).map(v=>v+1),kap=eig(l,m,n,E,F,G);return {...cur,I,base0:a,lambda,kap,ga:(detII-a.detII)/a.d};}
 function refDerivative(k,sgn,u,w,v,b,db,ddb){
  const a=u.base0;if(k===1)return 0;
  if(k===0){const tc=w[0],td=w[1],l=u.lambda[sgn],W=a.u.map((x,j)=>tc*x+td*a.q[j]);return -2*l*W.reduce((s,x,j)=>s+x*(tc*db*v[j]+td*b*v[3+j]),0);}
  const z=a.ss.map((x,j)=>a.n*x-2*a.m*a.sq[j]+a.l*a.qq[j]),f=dot(z,a.u),h=dot(z,a.q),ax=(a.G*f-a.F*h)/a.d,ay=(a.E*h-a.F*f)/a.d;
  let sum=0;for(let j=0;j<3;j++){const a0=v[j],a1=v[3+j],a2=v[6+j];
   sum+=a.normal[j]*((a.n*ddb-ax*db)*a0+(-2*a.m*db-ay*b)*a1+a.l*b*a2);
   sum+=2*u.ga*((a.G*a.u[j]-a.F*a.q[j])*db*a0+(a.E*a.q[j]-a.F*a.u[j])*b*a1);
  }return -sum/a.d;
 }
 `+src.slice(e2);
 rep('g[st+i]=sign*z;', 'if(i<nc/2)z+=refDerivative(kind,k,u,wv,orig[j][i],b,db,ddb);g[st+i]=sign*z;');
 return src;
}
const options={...T.o,k:10,j:4,rb:17,qb:5,curv:2.007,gram:.020,gauss:.8,gw:1.45,gmax:.65,cw:.19,cmax:.16,kw:.00025,kmax:.00015,dw:.18,damp:.003,disp:.065,iters:12};
const grid={...T.grid,Q:64,rad:54,steps:155},train=[0,.125,.25,.375,.5,.625,.75,.875,1];
function build(get,read,g,o,ts){const b=I.compile(read).data(get,read,g,0),z=get('travel').z,src=source(read),chart=get('true-chart');
 const models=ts.map(t=>{const r=withPrevious(b,t,z),m={exports:{}};new Function('module','require','process','adjust','portion','ca','sa',src)(m,require,{argv:[]},controls,t,Math.cos(r.off),Math.sin(r.off));
  return m.exports.prepare(r.M,Array(r.M.model.n).fill(0),chart,{k:16,j:6},null,o);});
 function evaluate(x,linear=false){const a=models.map(m=>m.evaluate(x,linear)),n=ts.indexOf(0);if(n<0)throw Error('initial phase needed');const k=a.reduce((p,v,i)=>v.loss>a[p].loss?i:p,0);
 const r={rows:[],loss:0,max:[0,0,0],C:0,D:a[n].D,CD:0,phase:[]};
 for(let i=0;i<a.length;i++){const v=a[i],w=.7/a.length+.3*(i===k);r.loss+=w*v.loss;for(const y of v.rows)r.rows.push({...y,w:y.w*w});r.max=r.max.map((u,j)=>Math.max(u,v.max[j]));r.C=Math.max(r.C,v.C);r.phase.push([ts[i],v.max[0],v.C,v.D,v.max[2]]);}
 r.CD=r.C*r.D;return r;
 }return {evaluate,anchor:models[0].anchor,n:models[0].n};
}
function solve(get,read){const m=build(get,read,grid,options,train);return C.solve(m,Array(m.n).fill(0),options);}
module.exports={controls,withPrevious,source,options,grid,train,build,solve};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8'),r=solve(get,read);fs.writeFileSync(path.join(dir,'coupled.part'),JSON.stringify(r)+'\n');fs.renameSync(path.join(dir,'coupled.part'),path.join(dir,'coupled.json'));console.log(JSON.stringify({...r,z:undefined}));}
