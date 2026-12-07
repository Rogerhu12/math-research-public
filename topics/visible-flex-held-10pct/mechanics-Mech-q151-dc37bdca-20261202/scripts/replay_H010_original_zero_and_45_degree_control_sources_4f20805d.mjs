import { createHash } from 'node:crypto'
import { execFileSync } from 'node:child_process'
import { readFileSync, writeFileSync } from 'node:fs'
import { resolve } from 'node:path'

const [folder, selectedCase, destination] = process.argv.slice(2)
if (!folder) throw Error('Expected the project directory, optionally followed by a case identifier and a destination.')
const file = resolve(folder, 'results/source_receipts/H010_zero_and_45_degree_original_control_and_source_registrations_4f20805d.json')
const source = readFileSync(file, 'utf8')
const table = JSON.parse(source)
const tokenPattern = /"(?:\\[\s\S]|[^"\\])*"|-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?|true|false|null|[[\]{},:]/g
const tokens = text => text.match(tokenPattern)

function elements(text, kind) {
  const items = tokens(text)
  const result = []
  let cursor = 1
  while (cursor < items.length - 1) {
    let key = null
    if (kind === 'object') {
      key = JSON.parse(items[cursor++])
      if (items[cursor++] !== ':') throw Error('Missing object field separator')
    }
    const first = cursor
    let level = 0
    while (cursor < items.length) {
      const item = items[cursor]
      if (level === 0 && [',', '}', ']'].includes(item)) break
      if (item === '{' || item === '[') level++
      if (item === '}' || item === ']') level--
      cursor++
    }
    result.push([key, items.slice(first, cursor).join('')])
    if (items[cursor] === ',') cursor++
  }
  return result
}

function originalFormatting(text) {
  const pieces = tokens(text)
  let result = ''
  let depth = 0
  const line = () => '\n' + '  '.repeat(depth)
  for (const [i, token] of pieces.entries()) {
    if (token === '{' || token === '[') {
      result += token
      depth++
      if (!['}', ']'].includes(pieces[i + 1])) result += line()
    } else if (token === '}' || token === ']') {
      depth--
      if (!['{', '['].includes(pieces[i - 1])) result += line()
      result += token
    } else if (token === ',') result += ',' + line()
    else if (token === ':') result += ': '
    else result += token
  }
  return result + '\n'
}

const prefix = execFileSync('git', ['rev-parse', '--show-prefix'], { cwd: folder, encoding: 'utf8' }).trim()
function historical(ref, path) {
  return execFileSync('git', ['show', ref + ':' + prefix + path], { cwd: folder })
}
const shardRows = new Map()
for (const entry of table.shards) {
  const data = historical(table.shard_commit, table.shard_directory + '/' + entry.path)
  if (data.length !== entry.bytes || createHash('sha256').update(data).digest('hex') !== entry.sha256)
    throw Error('Different canonical input ' + entry.path)
  shardRows.set(entry.path, elements(data.toString('utf8'), 'array').map(([, v]) => v))
}
const tableCases = new Map(elements(source, 'object')).get('cases')
const caseTokens = elements(tableCases, 'array').map(([, body]) => new Map(elements(body, 'object')))
let count = 0
for (const [j, row] of table.cases.entries()) {
  if (selectedCase && String(row.degree) !== selectedCase) continue
  const sourceCase = caseTokens[j]
  const controlTokens = elements(sourceCase.get('controls'), 'array')
  const ctrl = row.controls.map((v, i) => {
    const originalRow = shardRows.get(v.source)[v.source_row]
    const original = JSON.parse(originalRow)
    if (original.i !== v.i || original.x_sha256 !== v.x_sha256 || original.C_mm !== v.C_mm ||
        (original.G3?.gradient_sha256 ?? null) !== v.source_gradient_sha256.G3 ||
        (original.G5?.gradient_sha256 ?? null) !== v.source_gradient_sha256.G5) throw Error('Different control ' + v.i)
    const additions = new Map(elements(new Map(elements(controlTokens[i][1], 'object')).get('additions'), 'object'))
    const index = table.shards.find(s => s.path === v.source)
    const extra = v.added_keys.map(k => JSON.stringify(k) + ':' + (k === 'index' ? JSON.stringify(index) : additions.get(k)))
    return JSON.stringify(String(v.i)) + ':' + originalRow.slice(0, -1) + ',' + extra.join(',') + '}'
  })
  const raw = '{"body":'+sourceCase.get('body')+',"h_mm":'+sourceCase.get('h_mm')+',"degree":'+sourceCase.get('degree')+
    ',"original_fields":{'+ctrl.join(',')+'},"accepted_midpoint":'+sourceCase.get('accepted_midpoint')+',"midpoint_recomputed":'+sourceCase.get('midpoint_recomputed')+'}'
  const result = Buffer.from(originalFormatting(raw))
  const hash = createHash('sha256').update(result).digest('hex')
  if (result.length !== row.bytes || hash !== row.sha256 || !result.equals(historical(table.source_commit, row.path)))
    throw Error('Different completed input registration ' + row.path)
  if (destination) {
    if (!selectedCase) throw Error('Select the angle to save one complete input record')
    writeFileSync(destination, result)
  }
  count++
  console.log(row.degree, row.controls.length, result.length, hash)
}
if (!count) throw Error('No input registration at the requested angle')
