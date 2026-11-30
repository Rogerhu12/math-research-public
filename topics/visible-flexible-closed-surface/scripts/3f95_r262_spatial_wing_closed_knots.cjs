"use strict";
// Evaluate the original R407 taper at its closed intervals, including exact breakpoints.
// The seven spline coefficients below represent the original binary64 literals.
function makeAmplitude(q){
 const z=q(0),o=q(1),L=q(309,1000),x0=q(111,1000),J=q(2877,12500),div=(a,b)=>a.over(b),same=(a,b)=>a.n===b.n&&a.d===b.d,
 aa=[[z,z,q(1875),q(-31250)],[o],[o,z,q(-1875,2),q(15625,2)],[q(-1)],[q(-1),z,q(1875),q(-31250)]],
 edges=[z,q(1,25),q(23,50),q(27,50),q(24,25),o],inte=p=>[z,...p.map((c,j)=>c.over(q(j+1)))],diff=p=>p.slice(1).map((c,j)=>c.times(q(j+1))),
 evalP=(p,x)=>p.reduceRight((s,c)=>s.times(x).plus(c),z);
 function binary(x){if(!Number.isFinite(x))throw Error("finite material coordinate required");if(!x)return z;
 const b=new DataView(new ArrayBuffer(8));b.setFloat64(0,Math.abs(x));const u=b.getBigUint64(0),e=Number((u>>52n)&2047n),m=(e?(1n<<52n):0n)+(u&((1n<<52n)-1n)),v=x<0?-m:m,p=e?e-1075:-1074;
 return p<0?q(v,1n<<BigInt(-p)):q(v<<BigInt(p),1);}
 const raw=[];let p0=z,v0=z;
 for(let j=0;j<5;j++){const vel=inte(aa[j]);vel[0]=v0;const pos=inte(vel);pos[0]=p0;raw.push([pos,vel,aa[j],diff(aa[j])]);
 const h=edges[j+1].minus(edges[j]);p0=evalP(pos,h);v0=evalP(vel,h);}
 let c=[...Array(4).fill(z),...[.027022,.047825,.118370,.177575,.258455,.157497,.140732].map(binary),...Array(4).fill(z)],
 knots=[...Array(8).fill(z),...Array.from({length:7},(_,j)=>q(j+1,8)),...Array(8).fill(o)],basis=[];
 for(let d=0;d<=3;d++){const deg=7-d;basis.push({c,knots,deg});if(d<3){c=c.slice(1).map((v,i)=>v.minus(c[i]).times(q(deg)).over(knots[i+deg+1].minus(knots[i+1])));knots=knots.slice(1,-1);}}
 function spline(s,j,d){const {c,knots,deg}=basis[d],idx=deg+j,cp=c.slice(idx-deg,idx+1);
 for(let h=1;h<=deg;h++)for(let i=deg;i>=h;i--){const k=idx-deg+i,w=s.minus(knots[k]).over(knots[k+deg+1-h].minus(knots[k]));cp[i]=o.minus(w).times(cp[i-1]).plus(w.times(cp[i]));}
 return cp[deg];}
 const pieces=[...new Map([...edges,...Array.from({length:9},(_,j)=>q(j,8))].map(v=>[v.n+"/"+v.d,v])).values()].sort((a,b)=>a.less(b)?-1:b.less(a)?1:0),
 canonical=new Map(pieces.map(s=>{const x=x0.plus(s.times(L));return [x.number(),x];}));
 function exact(x){const s=x.minus(x0).over(L);if(s.less(z)||o.less(s))throw Error("outside closed physical taper");
 const rawSpans=Array.from({length:5},(_,j)=>j).filter(j=>!s.less(edges[j])&&!edges[j+1].less(s)),
 splineSpans=Array.from({length:8},(_,j)=>j).filter(j=>!s.less(q(j,8))&&!q(j+1,8).less(s));
 let value,checks=0;for(const j of rawSpans)for(const h of splineSpans){const u=s.minus(edges[j]),v=raw[j].map((pol,d)=>{
 let w=(d===0?o:z).minus(evalP(pol,u).over(J)).plus(spline(s,h,d));for(let k=0;k<d;k++)w=w.over(L);return w;});
 if(value&&!v.every((t,k)=>same(t,value[k])))throw Error("different one-sided derivative at exact material coordinate "+x.n+"/"+x.d);
 value=v;checks++;}
 if(!value)throw Error("no polynomial on material point");
 if(same(s,z)||same(s,o)){const a=same(s,z)?o:z;if(!same(value[0],a)||value.slice(1).some(w=>w.n!==0n))throw Error("different flat seam germ");}
 return {value,checks};
 }
 const anchors=pieces.map(s=>{const x=x0.plus(s.times(L)),a=exact(x);return [x.n.toString()+"/"+x.d.toString(),a.checks];});
 // A declared knot uses its source rational. Every other input uses its exact binary64 dyadic.
 const number=x=>exact(canonical.get(x)||binary(x)).value.map(v=>v.number());
 return {exact,number,anchors};}
function build(raw,tab){const s=tab.build(raw),lo=s.indexOf(" const [a,p,pp]=amplitude(x),s=(x-.111)/.309;"),hi=s.indexOf(" const G=Array.from",lo);
 if(lo<0||hi<lo||!s.slice(lo,hi).includes("const ppp=(-raw3/(2877/12500)+cp[deg])/.309**3;"))throw Error("true radial evaluator marker");
 const withFour=s.slice(0,lo)+" const [a,p,pp,ppp]=amplitude(x);\n"+s.slice(hi),
 line=' const M=Function("module","require",core+"\\nreturn x=>ajet(q(BigInt(Math.round(x*1e12)),10n**12n)).map(v=>bigN(v[0]));")({},{});';
 if(withFour.split(line).length!==2)throw Error("original open radial callback");
 return withFour.replace(line," const M=exactRadial;");
}
function modules(){const fs=require("fs"),path=require("path"),crypto=require("crypto"),read=(f,h)=>{const s=fs.readFileSync(path.join(__dirname,f),"utf8");if(crypto.createHash("sha256").update(s).digest("hex")!==h)throw Error("identity "+f);return s;};
 const raw=read("3f95_r262_spatial_wing_analytic_jets.cjs","408f5f2618bf3528e3080db3abaa1009acf7df1233c7804d9fb1375ca00c068d"),
 tableText=read("3f95_r262_spatial_wing_jet_table.cjs","caf2897541a54a0c1a9205687a022113bddc00a4ca49af14222878f8e5cd8edb"),
 rational=read("3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"),
 q=Function("module","require",rational+"\nreturn q;")({},undefined),amp=makeAmplitude(q),tab=Function("module","require",tableText+"\nreturn {build,main};")({},undefined);
 return {amp,q,start:Function("module","require","__dirname","exactRadial",build(raw,tab)+"\nreturn start;")({},require,__dirname,amp.number),tableText};}
function create(request){const {start}=modules();return start(1,request.phases.length,request.ng||5,1e-5,request);}
function main(input,prefix){const {tableText}=modules(),i=tableText.indexOf("function main(input,prefix){"),j=tableText.indexOf("if(typeof module",i);if(i<0||j<i)throw Error("default export CLI");
 return Function("require","create",tableText.slice(i,j)+"\nreturn main;")(require,create)(input,prefix);}
module.exports={create,main,modules,makeAmplitude};
if(require.main===module){if(process.argv[2]==="--fixture"){const m=modules();console.log(JSON.stringify({anchors:m.amp.anchors}));}else console.log(JSON.stringify(main(process.argv[2],process.argv[3])));}
