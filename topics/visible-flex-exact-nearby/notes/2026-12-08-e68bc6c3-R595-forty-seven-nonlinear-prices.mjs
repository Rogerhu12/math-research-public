import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function actualP46NonlinearPrices(A){

const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=A;
const pow=(a,n,d=1)=>exp(scale(log(a),n,d)),sum=(...a)=>a.reduce(add,Z);
const jet0=["3.672288e-10","1.171271e-6","9.838563e-7","2.356962e-5","2.216930e-5","2.062575e-5"].map(I);
const pulse0=["5.981957e-12","1.107690e-9","1.287583e-12","2.053933e-7","2.387500e-10","2.836627e-10"].map(I);
const g=["4.292012e-12","4.968777e-10","9.187825e-8"].map(I),eb=exp(I(".69")),ep=exp(I(".045"));
const jet=jet0.map((x,i)=>add(mul(x,eb),mul(pulse0[i],ep)));
const base={A:I("8.152"),M:I("1.141"),C:I("7.525"),W:I("7.002"),Wmin:I(".56890"),Cmin:I(".24325"),p:I("1.511"),a:I(".512"),K:I("9.582"),w:I("1.722"),u:I("1.001"),F:I("2.20e-7"),vmin:I(".5829")};
const e2=exp(scale(g[0],2)),e2m=sub(e2,U),p1=add(base.p,jet[1]),a1=add(base.a,jet[2]);
const dA=add(mul(e2m,add(base.A,U)),mul(e2,add(jet[3],mul(g[1],p1))));
const dM=add(mul(e2m,base.M),mul(e2,add(jet[4],mul(g[1],a1))));
const dC=add(mul(e2m,add(base.C,U)),mul(e2,add(jet[5],mul(g[1],p1))));
const dW=sum(scale(jet[0],2),mul(e2m,add(sq(base.p),sq(base.a))),mul(e2,sum(scale(mul(base.p,jet[1]),2),sq(jet[1]),scale(mul(base.a,jet[2]),2),sq(jet[2]))));
const dK=add(mul(e2m,base.K),mul(e2,g[2]));
const dF=sum(mul(base.C,dA),mul(base.A,dC),scale(mul(base.M,dM),2),mul(dA,dC),sq(dM),mul(base.K,dW),mul(base.W,dK),mul(dK,dW));
const anchorExact={A:add(base.A,dA),M:add(base.M,dM),C:add(base.C,dC),W:add(base.W,dW),Wmin:sub(base.Wmin,dW),Cmin:sub(base.Cmin,dC),p:mul(exp(g[0]),p1),a:mul(exp(g[0]),a1),K:add(base.K,dK),w:mul(base.w,exp(g[0])),u:add(base.u,mul(g[1],base.w)),F:add(base.F,dF),vmin:sub(base.vmin,jet[0])};
const c={A:I("8.153"),M:I("1.142"),C:I("7.526"),W:I("7.003"),Wmin:I(".5688"),Cmin:I(".2431"),p:I("1.512"),a:I(".513"),K:I("9.583"),w:I("1.723"),u:I("1.002"),F:I(".001"),vmin:I(".5828")};
for(const [k,v] of Object.entries(c)){if(k.endsWith("min")?anchorExact[k][0]<=v[1]:anchorExact[k][1]>=v[0])throw Error("containing anchor gate "+k+" "+toFloat(anchorExact[k]));}
const r=I("1e-5"),d=I(".00025"),gap=I(".002"),L0=div(U,mul(c.Cmin,pow(c.Wmin,3,2)));
const W1=add(I(2),scale(add(c.p,c.a),2)),W2=I(2),bC=div(r,c.Cmin),b1=div(mul(W1,r),c.Wmin),b2=div(mul(W2,sq(r)),c.Wmin);
const P=div(U,mul(sub(U,bC),pow(sub(U,add(b1,b2)),3,2))),lin=add(div(U,c.Cmin),div(scale(W1,3,2),c.Wmin));
const pOne=div(sub(P,U),r),pTwo=div(sub(sub(P,U),mul(lin,r)),sq(r));
const LF=sum(c.C,c.A,scale(c.M,2),mul(c.K,W1)),RF=add(I(2),scale(c.K,2));
const E0=mul(L0,c.F),E1=mul(L0,add(LF,mul(c.F,lin))),E2=mul(L0,sum(mul(RF,P),mul(LF,pOne),mul(c.F,pTwo)));
const X=div(U,c.Cmin),Y=add(div(c.u,c.Cmin),div(U,scale(mul(c.Cmin,gap),4))),xc=div(X,d),yc=Y;
const scalar=mul(exp(mul(Y,r)),sum(E2,mul(add(xc,yc),E1),mul(sum(scale(sq(xc),3,2),mul(xc,yc),scale(sq(yc),1,2)),E0)));
const R=I("6e-5"),er=exp(scale(R,2)),em=sub(er,U);
const da=add(mul(em,add(c.A,U)),mul(er,add(R,mul(R,add(c.p,R)))));
const dm=add(mul(em,c.M),mul(er,add(R,mul(R,add(c.a,R)))));
const dc=add(mul(em,add(c.C,U)),mul(er,add(R,mul(R,add(c.p,R)))));
const dw=sum(scale(R,2),mul(em,add(sq(c.p),sq(c.a))),mul(er,add(scale(mul(add(c.p,c.a),R),2),scale(sq(R),2))));
const dk=add(mul(em,c.K),mul(er,R));
const df=sum(mul(c.C,da),mul(c.A,dc),scale(mul(c.M,dm),2),mul(da,dc),sq(dm),mul(c.K,dw),mul(c.W,dk),mul(dk,dw));
const Cmin=sub(c.Cmin,dc),Wmin=sub(c.Wmin,dw),Fmax=add(c.F,df),flow=mul(X,R);
if(flow[1]>=d[0]||Cmin[0]<=0n||Wmin[0]<=0n)throw Error("joint holomorphic flow/denominator gate");
const maxBulk=mul(mul(er,exp(mul(Y,R))),div(Fmax,mul(Cmin,pow(Wmin,3,2))));
const joint=div(scale(maxBulk,2),sq(R));
const materialFactor=mul(sq(c.w),sqrt(I("11.971"))),materialFixed=mul(materialFactor,mul(c.C,scalar)),materialJoint=mul(materialFactor,mul(c.C,joint));
const bounds={fixedMetric:"16500000",fixedNormalized:"123800000",joint:"196000000",jointNormalized:"1474000000",materialFixed:"1271000000",materialJoint:"15140000000"};
for(const [x,s] of [[scalar,bounds.fixedMetric],[mul(c.C,scalar),bounds.fixedNormalized],[joint,bounds.joint],[mul(c.C,joint),bounds.jointNormalized],[materialFixed,bounds.materialFixed],[materialJoint,bounds.materialJoint]])
 if(x[1]>=I(s)[0])throw Error("strict published quadratic bound");
const enc=x=>({Q160:x.map(String),range:toFloat(x)});
return {status:'R595 actual R590 P46 complete annular nonlinear output flow, fixed anchor and frozen auxiliary',bounds,materialWeak:{clockUpper:'11.971',factor:enc(materialFactor),fixedMetric:enc(materialFixed),joint:enc(materialJoint)},input:{jets:jet0.map(enc),pulse:pulse0.map(enc),metric:g.map(enc),physicalStrip:".005",newDegree:138,pulseDegree:9},
 complexIncrement:jet.map(enc),anchorExact:Object.fromEntries(Object.entries(anchorExact).map(([k,v])=>[k,enc(v)])),
 containingAnchor:Object.fromEntries(Object.entries(c).map(([k,v])=>[k,enc(v)])),
 fixedMetric:{radius:"1e-5",workingStrip:".003",gap:".002",flowBudget:".00025",outputStrip:".00225",L0:enc(L0),W1:enc(W1),LF:enc(LF),RF:enc(RF),majorantP:enc(P),linearMajorant:enc(lin),pOne:enc(pOne),pTwo:enc(pTwo),E0:enc(E0),E1Coefficient:enc(E1),E2Coefficient:enc(E2),XCoefficient:enc(X),YCoefficient:enc(Y),quadratic:enc(scalar),weakNormalizedQuadratic:enc(mul(c.C,scalar))},
 joint:{complexRadius:"6e-5",realRadius:"3e-5",Cmin:enc(Cmin),Wmin:enc(Wmin),Fmax:enc(Fmax),flowDisplacement:enc(flow),bulkSup:enc(maxBulk),quadratic:enc(joint),weakNormalizedQuadratic:enc(mul(c.C,joint))}
};

}
const manifest={
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-08-e68bc6c3-R590-complete-material-jet-prices.mjs": "7a16470d85bb137e14171ed80f5360e13de11f39",
  "2026-12-07-e68bc6c3-R590-remaining-material-equations.md": "d48e9fb42ab6df1de021e25f7ba324cdec96e5d2",
  "2026-12-07-e68bc6c3-R590-complete-exterior-profile.md": "47450839a9097279020071df89c6eb43fa4053ef",
  "../results/R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md": "4f1ddd0c44f8b6ade376c1f7c7e1329c2c12c89d",
  "../results/R499-a-nonlinear-normalization-with-the-exact-type-fixed-principal-symbol.md": "4a044a619689c2b89a5cbe7ef2b2dd56f287b97f",
  "../results/R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md": "6bd0a30dccb7ac564fb4422f78063521f4ebbf26"
};
if(process.argv[1]===fileURLToPath(import.meta.url)){
 for(const [name,want] of Object.entries(manifest)){
  const s=readFileSync(new URL(name,import.meta.url),'utf8'),got=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
  if(got!==want)throw Error('changed published input '+name+' '+got);
 }
 const out=JSON.stringify(actualP46NonlinearPrices(A))+'\n';process.stdout.write(out);process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(out),sha256:createHash('sha256').update(out).digest('hex')})+'\n');
}
