import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import vm from 'node:vm';

const input = readFileSync(new URL('./r940_certify_the_complete_semiconcave_graph_of_the_strong_Enneper_polar_cap.mjs', import.meta.url), 'utf8');
const originalBlob = createHash('sha1').update('blob ' + Buffer.byteLength(input) + '\0' + input).digest('hex');
if (originalBlob !== '78dbbc5fcb5b4ad98080ccc0bc0d4db19e901bf1') {
  throw new Error('The registered polar source changed');
}
const first = input.indexOf('function pass(r,z){');
const last = input.indexOf('let leaves=', first);
const end = input.indexOf('console.log(JSON.stringify({leaves', last);
if (first < 0 || last < 0 || end < 0) throw new Error('Registered test boundaries missing');

const hidden = "\nfunction pass(r,z){\n let [X,b]=fields(r,z);\n if(b[0][0]>=.00060000000001)return true;\n let x=X[0],y=X[1],det=sub(mul(x[1],y[2]),mul(x[2],y[1]));\n if(det[0]<=0)return false;\n let fx=div(sub(mul(b[1],y[2]),mul(b[2],y[1])),det),fy=div(sub(mul(x[1],b[2]),mul(x[2],b[1])),det);\n if(b[0][1]>=-.00060000000001&&add(sq(fx),sq(fy))[1]>=.0099999999999)return false;\n const e=(i,j,k)=>add(c(add(mul(x[i],x[j]),mul(y[i],y[j])),2),sub(b[k],add(mul(fx,x[k]),mul(fy,y[k]))));\n let a=e(1,1,3),c1=e(2,2,5),d=e(1,2,4);\n return a[0]>0&&c1[0]>0&&sub(mul(a,c1),sq(d))[0]>0\n}\n";
const direct = "\nconst outerK=KKKK;\nfunction slopeClip(x) {let t=box(Math.max(0,Math.min(1,x)));return mul(mul(sq(t),t),add(box(10),mul(t,sub(c(t,6),box(15)))));}\nfunction slopePeak(x) {let t=box(Math.max(0,Math.min(1,x)));return c(mul(sq(t),sq(sub(one,t))),30);}\nfunction pass(r,z){\n const [X,b]=fields(r,z);if(b[0][0]>.00060000000001)return true;\n let x=X[0],y=X[1],det=sub(mul(x[1],y[2]),mul(x[2],y[1]));if(det[0]<=0)return false;\n let fx=div(sub(mul(b[1],y[2]),mul(b[2],y[1])),det),fy=div(sub(mul(x[1],b[2]),mul(x[2],b[1])),det);\n const arg=div(add(b[0],box(.0006)),box(.0012)),tl=sat(arg[0]),tu=sat(arg[1]);\n const p=sub(one,[slopeClip(tl)[0],slopeClip(tu)[1]]);\n const p2=sq(p),al=div([Math.min(slopePeak(tl)[0],slopePeak(tu)[0]),tl<=.5&&tu>=.5?up(1.875):Math.max(slopePeak(tl)[1],slopePeak(tu)[1])],box(.0012));\n const target=box(outerK),upper=div(target,add(one,mul(box(.94),target))),lower=neg(div(target,sub(one,mul(box(.94),target))));\n function both(i,j,k){\n  let db=mul(b[i],b[j]),D=sub(b[k],add(mul(fx,x[k]),mul(fy,y[k])));\n  let G=add(add(mul(x[i],x[j]),mul(y[i],y[j])),mul(p2,db)),H=sub(mul(p,D),mul(al,db));\n  return [sub(mul(upper,G),H),sub(H,mul(lower,G))]\n }\n let q=both(1,1,3),w=both(2,2,5),e=both(1,2,4);\n return q.every((a,k)=>a[0]>0&&w[k][0]>0&&sub(mul(a,w[k]),sq(e[k]))[0]>0);\n}\n";
const mode = process.argv[2] || 'direct';
if (!['hidden', 'direct'].includes(mode)) throw new Error('Expected hidden or direct');
const k = Number(process.argv[3] || '0.90');
if (!(k > 0 && 0.94 * k < 1)) throw new Error('Parallel curvature must lie in (0,1/.94)');
const test = mode === 'hidden' ? hidden : direct.replace('KKKK', String(k));
const report = '\nconsole.log(JSON.stringify({leaves,nodes,depth,quadrants:4,width:0.0006,mode:' +
  JSON.stringify(mode) + (mode === 'hidden' ? ',hidden_hessian_lower:-2,active_gradient_norm_upper:.1'
    : ',raw_parallel_absolute_curvature_upper:' + String(k)) + '}));\n';
vm.runInNewContext(input.slice(0, first) + test + input.slice(last, end) + report, { console });
