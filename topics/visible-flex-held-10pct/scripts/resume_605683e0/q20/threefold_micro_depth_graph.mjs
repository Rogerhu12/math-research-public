import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
import {stableGraphs} from './new_metric_columns.mjs';

const [restored, destination, cfgFile, oldGraph, rawDepthText, modeText] = process.argv.slice(2);
if (!destination) throw Error('Usage: node reach10_m3_port.mjs RESTORED_SOURCE NEW_OUTPUT_DIRECTORY');
const here = path.dirname(fileURLToPath(import.meta.url));
const physicalConfigSHA='fcee905733016eff919ff6ca42bd3b345aefb2fd547435332ee8ef5b679ddd51';
const sourceTopic = path.resolve(restored, 'bundle/topics/visible-flexible-closed-surface');
const scripts = path.join(sourceTopic, 'scripts');
const dependencies = path.join(sourceTopic, 'repro/source-root/topics/large-amplitude-twist-flex/scripts');
process.env.CLOSING_TAIL_CACHE = dependencies;
const digest = bytes => createHash('sha256').update(bytes).digest('hex');
function checked(file, sha) {
  const data = fs.readFileSync(file);
  assert.equal(digest(data), sha, file);
  return data.toString('utf8');
}
function replaceOnce(text, before, after) {
  assert.equal(text.split(before).length, 2, before);
  return text.replace(before, after);
}
const asModule = source => 'data:text/javascript;base64,' + Buffer.from(source).toString('base64');
const url = file => pathToFileURL(file).href;
const sourceURL = url(path.join(scripts, 'closing_tail_sources.mjs'));
const rawFactory = checked(path.join(scripts, 'closing_recalibrated_tail.mjs'),
  '4a109f26b0e6c9741dfff678c0fe42da4935bfda9c605e55688e97848aef0dd6');
const openedFactory = replaceOnce(rawFactory, 'const cache=new Map();entry.point=x=>{',
  'const cache=new Map();entry.clearCache=()=>cache.clear();entry.point=x=>{');
const factoryURL = asModule(replaceOnce(openedFactory, './closing_tail_sources.mjs', sourceURL));
const rawWeighted = checked(path.join(scripts, 'closing_weighted_tail.mjs'),
  '740e672edee58cff7a15f89d75e181577dd439c1c62777c57d0d0ab1af32141e');
assert.equal(rawWeighted.split('./closing_recalibrated_tail.mjs').length, 3);
const weighted = await import(asModule(rawWeighted.replaceAll('./closing_recalibrated_tail.mjs', factoryURL)));
const {subdividePhysical} = await import(url(path.join(scripts, '950f-tail-subdivision.mjs')));
const fixed=JSON.parse(checked(cfgFile,physicalConfigSHA)),old=JSON.parse(checked(oldGraph,'add009831fb96c3f388a755eaf3c00f60c3330b3dd5cccf5f5d84b3c6e4944f1'));
const rawDepth=Number(rawDepthText),newModes=modeText===undefined?24:Number(modeText);
if(!Number.isInteger(rawDepth)||rawDepth<8||rawDepth>32||![24,32].includes(newModes)||(rawDepth===8&&newModes===24)||fixed.depth!==8||fixed.modes!==24||fixed.shootingParts!==16)throw Error('Invalid refinement depth');
const cfg={...fixed,depth:rawDepth,modes:newModes},factory=weighted.createRecalibrationFactory(fixed),physical=factory.assemble();
const stages = subdividePhysical(physical, cfg.depth, cfg.shootingParts);
assert.equal(stages.cells.length, 144*rawDepth);
const {a, orientation} = physical.parameters;
const rho = 2 ** a;
const modes = Array.from({length: cfg.modes}, (_, j) => cfg.spacing * (j + 1));
const {splitIntegrationInterval, withCuspAwareRK} = await import(url(path.join(dependencies, 'f6tail_cusp_grid.mjs')));
const entries = physical.cells.slice(0, cfg.linearFar).flatMap((_, n) =>
  factory.getEntries(n, cfg.valleyControls[n] ?? 0).entries);
const columns = stableGraphs({physical, stages, config: cfg, idealModeGraph: weighted.idealModeGraph,
  splitIntegrationInterval, release: () => { for (const entry of entries) entry.clearCache(); }});
const graphs = columns.graphs.map(row => Array.from(row));
const gains = columns.gains.map(row => Array.from(row));


fs.mkdirSync(destination,{recursive:true});
const relative=(a,b)=>Math.abs(a-b)/Math.max(1,Math.abs(b));
let sharedG=0,sharedGain=0;
for(let n=0;n<old.graphs.length;n++)for(let j=0;j<fixed.modes;j++){
 sharedG=Math.max(sharedG,relative(graphs[n][j],old.graphs[n][j]));
 if(n<old.gains.length)sharedGain=Math.max(sharedGain,relative(gains[n][j],old.gains[n][j]));
}
const file=path.join(destination,'linear-graph.json'),bytes=JSON.stringify({graphs,gains})+'\n';
fs.writeFileSync(file,bytes);
const summary={physical_config:physicalConfigSHA,source_graph:digest(fs.readFileSync(oldGraph)),fixedModeCount:cfg.modes,rawDepth,actualStages:stages.cells.length,
 trueFar:cfg.linearFar,linearSteps:cfg.linearSteps,oldGraphMaxRelative:sharedG,oldGainsMaxRelative:sharedGain,sha256:digest(bytes)};
fs.writeFileSync(path.join(destination,'refined-graph.json'),JSON.stringify(summary,null,2)+'\n');
console.log(JSON.stringify(summary));
