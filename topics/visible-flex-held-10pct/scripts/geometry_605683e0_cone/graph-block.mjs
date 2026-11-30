const graphFile=process.env.CONE_GRAPH_PATH,graphMode=process.env.CONE_GRAPH_MODE;
let wholeGraph;
if(graphMode==='save'){
  wholeGraph=buildStableStageGraphs(physical,stages,{modes:M,spacing,linearFar,linearSteps});
  const pack=rows=>rows.map(row=>Buffer.from(Float64Array.from(row).buffer).toString('base64'));
  const record={config:process.env.CONE_CONFIG_SHA,graphs:pack(wholeGraph.graphs),gains:pack(wholeGraph.gains)};
  fs32.writeFileSync(graphFile,zip32.gzipSync(JSON.stringify(record)+'\n'));
  console.log(JSON.stringify({event:'saved_exact_full_stable_graph',physicalSpans:stages.cells.length,
     sha256:hash32('sha256').update(fs32.readFileSync(graphFile)).digest('hex')}));process.exit(0);
} else {
  const bytes=fs32.readFileSync(graphFile);
  if(hash32('sha256').update(bytes).digest('hex')!==process.env.CONE_GRAPH_SHA)throw Error('Exact linear graph checksum mismatch');
  const record=JSON.parse(zip32.gunzipSync(bytes));
  if(record.config!==process.env.CONE_CONFIG_SHA||record.graphs.length!==1153||record.gains.length!==1152)throw Error('Incompatible 1152-span physical grid');
  const unpack=rows=>rows.map(row=>{const buf=Buffer.from(row,'base64');if(buf.length!==8*M)throw Error('Wrong graph dimensions');return new Float64Array(buf.buffer.slice(buf.byteOffset,buf.byteOffset+buf.byteLength));});
  wholeGraph={graphs:unpack(record.graphs),gains:unpack(record.gains)};
}
