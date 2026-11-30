import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

// Expand the original administrative inventory in order. Only selected small text files occur in metadata runs.
export function originalInventoryRows(spec, directories) {
  if (Array.isArray(spec)) return spec;
  const targets = new Map();
  function target(dir, index) {
    const [name, git] = directories[dir][index];
    if (!/\.(md|py|mjs|js|json|sh|yml|yaml|txt|toml|csv)$/.test(name)) throw Error('Expected a verified historical text member');
    return git;
  }
  function indices(group) {
    const result = [];
    for (const span of group[2]) {
      if (Array.isArray(span)) {
        for (let index = span[0]; index <= span[1]; index++) result.push(index);
      } else result.push(span);
    }
    return result;
  }
  for (const group of spec.fixed_directory_members) {
    if (group[0] === 'literal') continue;
    for (const index of indices(group)) targets.set(target(group[1],index), null);
  }
  if (targets.size) {
    const result = execFileSync('git',['cat-file','--batch-check=%(objectname) %(objectsize)'],{
      input:Array.from(targets.keys()).join('\n')+'\n', encoding:'utf8', maxBuffer:1000000
    });
    for (const line of result.trimEnd().split('\n')) {
      const [git,size] = line.split(' ');
      if (!targets.has(git) || !Number.isInteger(Number(size)) || Number(size)<=0 || Number(size)>=100000) throw Error('Historical small object unavailable');
      targets.set(git,Number(size));
    }
  }
  const rows = [];
  for (const group of spec.fixed_directory_members) {
    const [mode,dir] = group;
    if (mode === 'literal') {
      rows.push(...dir);
      continue;
    }
    if (mode !== 'size' && mode !== 'size+sha256') throw Error('Unrecognized historical identity columns');
    for (const index of indices(group)) {
      const git = target(dir,index);
      const size = targets.get(git);
      const row = [dir,index,size];
      if (mode === 'size+sha256') {
        const bytes = execFileSync('git',['cat-file','blob',git],{maxBuffer:100000});
        if (bytes.length!==size) throw Error('Small source identity changed');
        row.push(createHash('sha256').update(bytes).digest('hex'));
      }
      rows.push(row);
    }
  }
  if (createHash('sha256').update(JSON.stringify(rows)).digest('hex')!==spec.whole_rows_sha256) throw Error('Complete preceding source registry differs');
  return rows;
}
