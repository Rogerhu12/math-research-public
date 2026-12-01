'use strict';
// Warp every point of the old closed shell in the true moving Frenet frame.
// The velocity, acceleration and all six material jets use derivatives of this
// single position formula. These returning displacements also move the old marks.
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const H=require('./3f95_strong_waist_spatial_equator_return.cjs');
const J=(x,d=0,b=0)=>[x,d,b];
const sum=(a,b)=>a.map((v,j)=>v+b[j]);
const scale=(a,x)=>a.map(v=>v*x);
const mul=(a,b)=>[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]];
const sqr=a=>mul(a,a),rev=a=>[1/a[0],-a[1]/a[0]**2,2*a[1]**2/a[0]**3-a[2]/a[0]**2];
function sin(k,u){const s=Math.sin(k*u),c=Math.cos(k*u);return[s,k*c,-k*k*s];}
function cos(k,u){const s=Math.sin(k*u),c=Math.cos(k*u);return[c,-k*s,-k*k*c];}
function root(a){const r=Math.sqrt(a[0]);return [r,a[1]/(2*r),a[2]/(2*r)-a[1]**2/(4*r**3)];}
const prod=(v,a)=>v.map(z=>mul(z,a)),plus=(v,w)=>v.map((z,i)=>sum(z,w[i])),times=(v,k)=>v.map(z=>scale(z,k));
const cross=(a,b)=>[0,1,2].map(i=>sum(mul(a[(i+1)%3],b[(i+2)%3]),scale(mul(a[(i+2)%3],b[(i+1)%3]),-1)));
function frame(t,u,R){const z=2*t/15,ce=(1-z*z)/(1+z*z),se=2*z/(1+z*z),a=2-3*ce,d=3*se,e=[cos(3,u),sin(3,u),J(0)],g=[scale(e[1],-ce),scale(e[0],ce),J(se)],w=[scale(e[1],se),scale(e[0],-se),J(ce)];
 const s=sin(2,u),c=cos(2,u),q=sum(J(a*a),scale(sqr(s),d*d)),T=plus(prod(e,s),prod(g,c)),U=plus(prod(e,c),times(prod(g,s),-1));
 const N=prod(plus(times(U,a),times(prod(w,s),-d)),rev(root(q))),B=cross(T,N),X=[scale(sum(scale(cos(1,u),(1+ce)/2),scale(cos(5,u),-(1-ce)/10)),R),scale(sum(scale(sin(1,u),(1+ce)/2),scale(sin(5,u),-(1-ce)/10)),R),scale(s,R*se/2)];
 return {N,T,B,X,R,er:[cos(1,u),sin(1,u),J(0)],et:[scale(sin(1,u),-1),cos(1,u),J(0)]};
}
function mapping(old,fr){
 const p=[0,1,3],pu=[2,4,-1],puu=[5,-1,-1],out=[];
 for(let i=0;i<3;i++){
 const v=old[p[i]].map((a,j)=>J(a,pu[i]===-1?0:old[pu[i]][j],puu[i]===-1?0:old[puu[i]][j]));
 const r=sum(mul(v[0],fr.er[0]),mul(v[1],fr.er[1])),t=sum(mul(v[0],fr.et[0]),mul(v[1],fr.et[1]));
 if(!i)r[0]-=fr.R;
 let a=plus(plus(times(prod(fr.N,r),-1),prod(fr.T,t)),prod(fr.B,v[2]));if(!i)a=plus(a,fr.X);out.push(a);}
 return [out[0].map(a=>a[0]),out[1].map(a=>a[0]),out[0].map(a=>a[1]),out[2].map(a=>a[0]),out[1].map(a=>a[1]),out[0].map(a=>a[2])];
}
function radialJet(row,u,fr){return row.map((arr,j)=>{const one=[arr,arr,arr],g=C.six(one,u);
 // Each derivative of a radial coefficient is a separate vector function of u.
 const p=g[0].map((v,k)=>J(v,g[2][k],g[5][k])),r=sum(mul(p[0],fr.er[0]),mul(p[1],fr.er[1])),t=sum(mul(p[0],fr.et[0]),mul(p[1],fr.et[1]));if(!j)r[0]-=fr.R;
 let z=plus(plus(times(prod(fr.N,r),-1),prod(fr.T,t)),prod(fr.B,p[2]));return j?z:plus(fr.X,z);});}
function point(f,inner,v,u,fr,old,delta){if(v>=f.end)return C.six(old,u);const jets=radialJet(old,u,fr);if(v>inner){const b=H.blendRows(delta,(v-inner)/(f.end-inner),f.end-inner);for(let j=0;j<3;j++)for(let ax=0;ax<3;ax++)for(let d=0;d<3;d++)jets[j][ax][d]+=b[j][ax][d];}
 return [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([p,d])=>jets[p].map(a=>a[d]));}
function observe(f,inner,rad,ang){
 const R=C.radial(1,f.model.beta,0,f.model.bar).f,outer=f.rows[f.cells],Y0=[outer.P,outer.bar],base=H.baseRow(f.model,f.end,Y0,f.sgn,f.t,f.degree),newr=C.evaluateRows(f,f.end);
 let rows=[],x=1,Y=[0,f.model.bar];for(let j=0;j<=rad;j++){let v=1+(inner-1)*j/rad;Y=H.advance(f.model,x,Y,v);rows.push({v,g:C.radial(v,f.model.beta,...Y),r:v<f.end?H.baseRow(f.model,v,Y,f.sgn,f.t,5):C.evaluateRows(f,v)});x=v;}
 let peak=0,Kmax=0,Kmin=Infinity,mindet=Infinity,where,kw;const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
 for(let j=0;j<ang;j++){let u=2*Math.PI*(j+.317)/ang,fr=frame(f.t,u,R),bred=radialJet(base,u,fr),delta=newr.map((a,idx)=>{const q=C.six([a,a,a],u);return q[0].map((x,k)=>[q[0][k]-bred[idx][k][0],q[2][k]-bred[idx][k][1],q[5][k]-bred[idx][k][2]]);});
 for(const {v,g,r} of rows){let [,V,U,A,B,Cc]=point(f,inner,v,u,fr,r,delta),E=dot(V,V),F=dot(V,U),G=dot(U,U),det=E*G-F*F,area=Math.sqrt(det),n=[V[1]*U[2]-V[2]*U[1],V[2]*U[0]-V[0]*U[2],V[0]*U[1]-V[1]*U[0]].map(x=>x/area);
 const e=E/g.e**2-1,h=G/g.f**2-1,ff=F/(g.e*g.f),err=(Math.abs(e+h)+Math.hypot(e-h,2*ff))/2;
 const L=dot(A,n),M=dot(B,n),N=dot(Cc,n),tr=(G*L-2*F*M+E*N)/det,kg=(L*N-M*M)/det,disc=Math.sqrt(Math.max(0,tr*tr-4*kg)),K=(Math.abs(tr)+disc)/2;
 if(err>peak){peak=err;where=[v,u];}if(K>Kmax){Kmax=K;kw=[v,u];}if(g.K>.0001)Kmin=Math.min(Kmin,(Math.abs(tr)-disc)/2);mindet=Math.min(mindet,det);
 }}
 return {peak,Kmax,Kmin,mindet,where,kw};
}
module.exports={frame,mapping,radialJet,point,observe};
if(require.main===module){const mod=C.shooting();for(const t of [0,.25,.5,.75,1])for(const side of [-1,1]){const f=C.produce(mod,t,side,{end:.82,cells:36,N:128,M:42,degree:53,sub:8});console.log(JSON.stringify({t,side,...observe(f,.21,99,115)}));}}
