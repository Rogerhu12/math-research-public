// Byte-exact historical CommonJS source, reconstructed from readable line edits.
'use strict';
{
  const path = require('node:path');
  let root = path.dirname(__filename);
  while (path.basename(root) !== 'visible-flex-larger-amplitude') {
    const parent = path.dirname(root);
    if (parent === root) throw new Error('Topic root absent');
    root = parent;
  }
  const restore = require(path.join(root, 'scripts/restore_legacy_commonjs_sources.js')).restore;
  const source = restore(__filename, ...["computations/reverse_6b811939/ellipse_lp11/d2_sg_lightcone.js","d52adca6f882114ed3cc713b51ac6489c6eae68c6100e8a6d593ce4c3e6a3864","1d4a94c52ea73bf966e9e08c929d5f947e85ab9f8b9cc242f4df0ce8c5251b62",[[4,5,["const pi=Math.PI;\n","function solver(c=.18){\n"]],[13,14,["function inputs(C,N){if(C&&typeof C.provider==='function')return C.provider(N);\n"]],[80,82,["return {readControls,ellipseControls,inputs,makeWave,shape,rhs,run};}\n","const defaultSolver=solver(.18);if(typeof module!=='undefined')module.exports={...defaultSolver,solver};\n","if(typeof require!=='undefined'&&require.main===module){const fs=require('fs'),c=process.argv[2]==='ellipse'?defaultSolver.ellipseControls():defaultSolver.readControls(fs.readFileSync(process.argv[2],'utf8')),o=JSON.parse(process.argv[3]||'{}'),r=defaultSolver.run(c,o);if(process.argv[4])fs.writeFileSync(process.argv[4],JSON.stringify(r));delete r.rim;console.log(JSON.stringify(r));}\n"]]]]);
  if (require.main === module && process.argv.slice(2).join('\0') === '--restore-original-source') {
    process.stdout.write(source);
  } else {
    module._compile(source, __filename);
  }
}
