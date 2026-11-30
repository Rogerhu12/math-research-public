import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
import {stableGraphs} from '../q20/new_metric_columns.mjs';

const [restored, destination] = process.argv.slice(2);
if (!destination) throw Error('Usage: node reach10_m3_port.mjs RESTORED_SOURCE NEW_OUTPUT_DIRECTORY');
const here = path.dirname(fileURLToPath(import.meta.url));
const topic = path.resolve(here, '../../..');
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
const old = JSON.parse(checked(path.join(topic, 'notes/2026-11-20-m3-m24-warm050-execution.json'),
  'd6ce012d91eeccea9347259ef701a5d3c27f852a47ba91a9851abaf3400831e2'));
const cfg = old.config;
for (const key of ['initialCheckpoint', 'traceFile', 'chordMaxCorrections']) delete cfg[key];
Object.assign(cfg, {curvatureBound: 3.2, wCut: .04, pulseCaps: [[.2, .02]]});
const factory = weighted.createRecalibrationFactory(cfg);
const physical = factory.assemble();
const stages = subdividePhysical(physical, cfg.depth, cfg.shootingParts);
assert.equal(stages.cells.length, 1152);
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

// cutJets and its implicit physical jet evaluator retain the original engine object.
// The split-flux worker replaces its methods after construction.
const {createFastMomentumTailEngine} = await import(url(path.join(dependencies, 'f6tail_fast_momentum.mjs')));
const {createFastSplitFluxMomentumTailEngine} = await import(url(path.join(dependencies, 'f6tail_fast_split_flux_engine.mjs')));
const {createMomentumPhysicalJetEvaluator} = await import(url(path.join(dependencies, 'f6tail_momentum_physical_jets.mjs')));
const first = stages.cells[0];
const options = {modes: cfg.modes, spacing: cfg.spacing, quadrature: cfg.quadrature,
  mu: first.mu, orientation, projectionFloor: cfg.projectionFloor};
const engine = withCuspAwareRK(createFastMomentumTailEngine(options));
const jets = createMomentumPhysicalJetEvaluator(engine, {spacing: cfg.spacing});
Object.assign(engine, withCuspAwareRK(createFastSplitFluxMomentumTailEngine(options)));
const core = checked(path.join(scripts, '950f-tail-stage-core.mjs'),
  '53fdd936cf65f0a42929b6ce42c6ea12f183628abc9c9f3a351aac9c31ffbd6d');
const start = core.indexOf('function cutJets(node)');
const end = core.indexOf(' const graphCache', start);
assert(start >= 0 && end > start);
const cutJets = Function('K', 'M', 'rho', 'engine', 'profile', 'jetsEvaluator', 'spacing',
  'return ' + core.slice(start, end))(2 * cfg.modes, cfg.modes, rho, engine, first.profiles.at(-1), jets, cfg.spacing);
const cut = cutJets(new Float64Array(2 * cfg.modes));
const linearSlope = modes.map((_, j) => {
  const node = new Float64Array(2 * cfg.modes);
  node[j] = 1e-18;
  node[cfg.modes + j] = node[j] * graphs[0][j];
  const result = cutJets(node);
  return result.slope[j] / result.height[j];
});
fs.mkdirSync(destination);
function save(file, data, indent) {
  const contents = JSON.stringify(data, null, indent) + '\n';
  fs.writeFileSync(path.join(destination, file), contents, {flag: 'wx'});
  return digest(contents);
}
const hashes = {
  cfg: save('config.json', cfg, 2),
  graph: save('linear-graph.json', {graphs, gains}),
  port: save('linear-port.json', {cut, linearSlope}),
};
const parameters = {...physical.parameters, modes: cfg.modes, spacing: cfg.spacing,
  depth: stages.cells.length, physicalDepth: stages.rawDepth, shootingParts: stages.parts,
  steps: cfg.steps, quadrature: cfg.quadrature, linearFar: cfg.linearFar, linearSteps: cfg.linearSteps,
  linearMethod: 'stable-momentum-cusp-subdivision', projectionFloor: cfg.projectionFloor,
  farPadding: cfg.linearFar - stages.rawDepth, nodeIndex: 0, rhsEvaluation: 'split-linear-flux-v1'};
hashes.solver_port = save('solver-port.json', {modes, parameters, cut, linearSlope,
  source: {config_sha256: hashes.cfg, graph_sha256: hashes.graph, linear_port_sha256: hashes.port}}, 2);
save('summary.json', {scope: 'New finite M3/M24 linear physical tail', hashes, stats: physical.stats}, 2);
console.log(JSON.stringify(hashes));
