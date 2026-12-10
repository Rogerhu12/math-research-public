// Lossless file encoding for the two L1 charts made by contact_summary_4f20805d.py.
// Run after producing the original plots. Node 24, pngjs 7. No plotting or resampling.
const {PNG} = require('pngjs')
const fs = require('node:fs')
const hash = b => require('node:crypto').createHash('sha256').update(b).digest('hex')
const catalog = 'figures/contact_figure_sources_4f20805d.json'
const index = JSON.parse(fs.readFileSync(catalog))
function chunks(b) {
  const parts = []
  for (let pos = 8; pos < b.length;) {
    const n = b.readUInt32BE(pos)+12
    parts.push([b.toString('ascii',pos+4,pos+8), b.subarray(pos,pos+n)])
    pos += n
  }
  return parts
}
const replacements = []
for (const key of ['loads','shell']) {
  const file = 'figures/q151_contact_'+key+'_L1_4f20805d.png'
  const orig = fs.readFileSync(file)
  const src = index.files[file]
  if (hash(orig) !== src.sha256 || orig.length !== src.bytes) throw Error(file)
  const grid = PNG.sync.read(orig)
  const tmp = PNG.sync.write(grid, {colorType:2, inputColorType:6, filterType:0,
                                     deflateLevel:9, deflateStrategy:0})
  const meta = chunks(orig).filter(([tag]) => !['IHDR','IDAT','IEND'].includes(tag))
  if (meta.some(([tag]) => !['tEXt','pHYs'].includes(tag))) throw Error('Unexpected PNG chunk')
  const out = Buffer.concat([tmp.subarray(0,33), ...meta.map(x => x[1]), tmp.subarray(33)])
  const ver = PNG.sync.read(out)
  if (grid.width!==ver.width || grid.height!==ver.height || !grid.data.equals(ver.data))
    throw Error('Decoded pixels differ')
  const rec = {sha256:hash(out),bytes:out.length,rgba_sha256:hash(grid.data)}
  const expected = index.lossless_png?.files[file]
  if (expected && (rec.rgba_sha256 !== expected.rgba_sha256 || rec.sha256 !== expected.sha256))
    throw Error('Different encoded stream or pixels')
  replacements.push({file, out, rec})
}
for (const {file, out, rec} of replacements) {
  fs.writeFileSync(file, out)
  console.log(JSON.stringify([file,rec]))
}
