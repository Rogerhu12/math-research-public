// Floating design diagnostic for the four faces. All signs it prints are sampled.
import fs from "node:fs";
import crypto from "node:crypto";
const read = (name) => fs.readFileSync(new URL(name, import.meta.url), "utf8");
const source = read("2026-12-05-a95a6ced-root-moment/gauss-design.mjs");
const hash = crypto.createHash("sha1").update("blob "+Buffer.byteLength(source)+"\0").update(source).digest("hex");
if(hash!=="2829d234d917ff2b5672e91f4e971c52e1000554") throw Error("Changed Gauss solver");
const highCap = Function("sampleR395Metric", source.slice(source.indexOf("function highCap"), source.indexOf("const o=JSON.parse"))+"; return highCap;")(sampleR395Metric);
const data=JSON.parse(read("2026-12-05-a95a6ced-exact-384-mixed-cap-input.json")).mixedNumerators.map(x=>Number(x)*2**-52);
let par;
function smoothStep(t) {
  if (t <= 0) return 0;
  if (t >= 1) return 1;
  return t ** 3 * (10 + t * (-15 + 6 * t));
}

// Use the un-mollified quintic from R395 for the floating diagnostic.
// R395's rigorous source uses the smooth width-1e-12 convolution.
function profileCurvature(y, amplitude) {
  const om=par.om,nu=par.nu??om,k=par.k,c=par.c,ed=.05;
  function pos(x){if(x>=ed)return x;if(x<=-ed)return 0;const t=(x+ed)/(2*ed);return 2*ed*t**4*(t*t-3*t+2.5);}
  function pulse(z){return pos(Math.sin(Math.max(-Math.PI/2, Math.min(1.5*Math.PI,z))));}
  const a=om*y, initial=a<Math.PI/2? Math.sin(a):pulse(a);
  return .025*smoothStep((y-.005)/.395)+k/om*initial+amplitude*pulse(nu*(y-c));
}

function rk4(state, step, derivative) {
  const shifted = (weight, slopes) =>
    state.map((value, i) => value + weight * slopes[i]);
  const a = derivative(state);
  const b = derivative(shifted(step / 2, a));
  const c = derivative(shifted(step / 2, b));
  const d = derivative(shifted(step, c));
  return state.map((value, i) =>
    value + step * (a[i] + 2 * b[i] + 2 * c[i] + d[i]) / 6);
}

function sampleR395Metric(rootRadius, rootSlope, cellCount, opticalLength) {
  const tailStart=Math.max(par.c+(Math.PI+.1)/(par.nu??par.om),(Math.PI+.1)/par.om)+.02;
  function tailEnergy(amplitude) {
    let state = [rootRadius, rootSlope, 0];
    const subdivisions = 900;
    function derivative([a, v, y]) {
      return [v, -profileCurvature(y, amplitude) * a, 1];
    }
    for (let i = 0; i < subdivisions; i++) {
      state = rk4(state, tailStart / subdivisions, derivative);
    }
    return state[1] ** 2 + .025 * state[0] ** 2;
  }
  let low=.2;
  let high=7;
  if (!(tailEnergy(low) < 1 && tailEnergy(high) > 1)) {
    throw Error("R395 regular-pole amplitude did not bracket.");
  }
  for (let i = 0; i < 35; i++) {
    const middle = (low + high) / 2;
    if (tailEnergy(middle) < 1) low = middle;
    else high = middle;
  }
  const amplitude = (low + high) / 2;
  let state = [rootRadius, rootSlope, 0];
  const step = opticalLength / cellCount;
  const samples = [];
  function opticalDerivative([a, v, y]) {
    return [a * v, -profileCurvature(y, amplitude) * a * a, a];
  }
  for (let i = 0; i <= cellCount; i++) {
    const [a, v, y] = state;
    const k = profileCurvature(y, amplitude);
    const d0 = y >= tailStart ? Math.sqrt(.025) : Math.sqrt(1 - v * v) / a;
    samples.push({a, v, y, d0, d: k / (d0 * d0)});
    state = rk4(state, step, opticalDerivative);
  }
  return {amplitude,samples};
}


const edgeSteps=Number(process.argv[2]??8), modes=Number(process.argv[3]??80);
const cells=Number(process.argv[4]??220), iterations=Number(process.argv[5]??23);
if(!Number.isInteger(edgeSteps)||edgeSteps<1||modes<3||cells<10) throw Error("Invalid design mesh");
for(let i=0;i<=edgeSteps;i++) for(let j=0;j<=edgeSteps;j++){
  if(i!==0 && i!==edgeSteps && j!==0 && j!==edgeSteps) continue;
  const t=i/edgeSteps,s=2*j/edgeSteps-1;
  par={c:.0196+.0377*t+.005*s,om:5.3+.8*t,k:2};
  const field=highCap(data,modes,cells,iterations,0,5,.65,.035,0);
  const row=field.V;
  console.log(JSON.stringify({t,s,omega:par.om,delay:par.c,amp:field.amp,
    d1:row[1]/2+.047265905,d2:row[2]/2-.00308051,d3:row[3]/2+.0013790,
    iterationChange:field.err.at(-1)[0]}));
}
