function marks73(){
const q=73,mod=x=>((x%q)+q)%q;
const Q=new Set(Array.from({length:q},(_,x)=>x*x%q));
const leg=x=>!mod(x)?0:Q.has(mod(x))?1:-1;
const roots=t=>Array.from({length:q},(_,x)=>x).filter(x=>mod(x*x)===mod(t));
const I=roots(-1)[0],rho=roots(-3)[0];
const det=(v,w)=>mod(v[0]*w[1]-v[1]*w[0]);
const rplus=[1+I,I-rho],rminus=[1+I,I+rho];
const rows=[];
for(let a=-8;a<=8;a++)if((a+40)%4===1)for(let b=-8;b<=8;b+=2)for(let c=-8;c<=8;c+=2)for(let e=-8;e<=8;e+=2)if(a*a+b*b+c*c+e*e===q){
 const col1=[mod(a+b*I),mod(-c+e*I)],col2=[mod(c+e*I),mod(a-b*I)];
 const x=col1.some(Boolean)?col1:col2;const s=leg(det(x,rminus)*det(rplus,x));
 if(s) rows.push({a,b,c,e,s,ds:[(b+c)/2,(c+e)/2,(e+b)/2].map(t=>t%2?-1:1)});
}
return {I,rho,rows};
}
function horizontal157(){
const q=157,p=13, mod=(x,n=q)=>((x%n)+n)%n;
function power(x,n,m=q){let z=1;for(;n;n=Math.floor(n/2),x=mod(x*x,m))if(n%2)z=mod(z*x,m);return z;}
const I=28, rho=Array.from({length:q},(_,a)=>a).find(a=>mod(a*a)===q-3);
const logs=new Map();for(let i=0,z=1;i<q-1;i++,z=mod(z*5))logs.set(z,i%p);
const canon=v=>v[0]?[1,mod(v[1]*power(v[0],q-2))]:[0,1];
const ds=(b,c,e)=>[(b+c)/2,(c+e)/2,(e+b)/2].map(k=>k%2?-1:1);
const matrix=(a,b,c,e)=>[[mod(a+b*I),mod(c+e*I)],[mod(-c+e*I),mod(a-b*I)]];
const col=(M,x)=>[mod(M[0][0]*x[0]+M[0][1]*x[1]),mod(M[1][0]*x[0]+M[1][1]*x[1])];
const rows=[], index=new Map(),byQuat=new Map();
for(let a=-12;a<=12;a++)if(mod(a,4)===1)for(let b=-12;b<=12;b+=2)for(let c=-12;c<=12;c+=2)for(let e=-12;e<=12;e+=2)if(a*a+b*b+c*c+e*e===q){
 const M=matrix(a,b,c,e),v1=[M[0][0],M[1][0]],x=canon(v1.some(Boolean)?v1:[M[0][1],M[1][1]]);
 const f=M[x[0]?0:1];const id=rows.length;index.set(x.join(","),id);byQuat.set([a,b,c,e].join(","),id);
 rows.push({a,b,c,e,f,x,ds:ds(b,c,e)});
}
const logsPair=rows.map(r=>rows.map(t=>{const h=mod(r.f[0]*t.x[0]+r.f[1]*t.x[1]);return h?logs.get(h):-1;}));
for(const r of rows)r.adj=byQuat.get([r.a,-r.b,-r.c,-r.e].join(","));
const vals=[];const q73=marks73().rows;
for(const Rho of [rho,mod(-rho)])for(const l of [7,2]){
 const v=canon([mod(1+I),mod(I-Rho)]),closed=[0,0,0],jets=[0,0,0],checkEigen=[];
 for(let ax=0;ax<3;ax++){
 const v0=rows.map(r=>mod(power(l,p-2,p)*r.ds[ax]-1,p));
 const l1=mod(2*l*logs.get(22),p);
 const b=rows.map((r,j)=>mod(rows.reduce((s,t,i)=>s+(logsPair[i][j]<0?0:2*t.ds[ax]*logsPair[i][j]*v0[i]),0)-l1*v0[j],p));
 const v1=rows.map((r,j)=>mod((l*b[j]-r.ds[ax]*b[r.adj])*power(mod(l*l-1,p),p-2,p),p));
 checkEigen.push(mod(rows.reduce((s,t,i)=>s+t.ds[ax]*v1[i],0),p));
 for(const t of q73){
 const z=col(matrix(t.a,-t.b,-t.c,-t.e),v),u=canon(z),id=index.get(u.join(",")),scale=z[u[0]?0:1];
 closed[ax]+=t.s*t.ds[ax]*v0[id];
 jets[ax]+=t.s*t.ds[ax]*(v1[id]+2*logs.get(scale)*v0[id]);
 }
 }
 vals.push({root:Rho,lambda:l,closed:closed.map(x=>mod(x,p)),jets:jets.map(x=>mod(x,p)),total:mod(jets.reduce((s,t)=>s+t,0),p),checkEigen});
}
return vals;
}
const marks=marks73();if(marks.I!==27||marks.rho!==17||marks.rows.length!==72)throw Error("wrong 73 marks");
const readings=horizontal157();
for(const t of readings){const expected=t.lambda===7?9:2;if(t.closed.some(Number)||t.checkEigen.some(Number)||t.jets.some(a=>a!==expected)||t.total!==(3*expected)%13)throw Error("horizontal coefficient");}
console.log(JSON.stringify({count73:marks.rows.length,readings}));
