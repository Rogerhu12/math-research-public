import { createHash } from 'node:crypto';
import { readFileSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';

export const reference = '5aab33fac36c5203cb16fdfffceaaebf0d878cc8';
export const sources = [
  {
    "h_mm": 0.1,
    "path": "results/H150_h010_L2_125_actual_zero_connections_4f20805d.csv",
    "sha256": "43b2fea587012011591f285f89917d6da712e6885f58d94836887e1ce1b3ff28",
    "body": "H150",
    "bytes": 66302
  },
  {
    "h_mm": 0.2,
    "path": "results/H150_h020_L2_125_actual_zero_connections_4f20805d.csv",
    "sha256": "eb21773f1239f0d897b13cad9931f04fc465e17fb9049219f344358dd522712e",
    "body": "H150",
    "bytes": 65881
  },
  {
    "h_mm": 0.4,
    "path": "results/H150_h040_L2_125_actual_zero_connections_4f20805d.csv",
    "sha256": "2d2faf1ac49a2ccadb37a23c7a5e0484a5d52a06952b1c3c7bd540470b562ec9",
    "body": "H150",
    "bytes": 65177
  },
  {
    "h_mm": 0.6,
    "path": "results/H060_L2_fixed_125_4f20805d.csv",
    "sha256": "71145a5fe2f4c970f1969811c3fd37a90df58f8d53adef4250d1eb7ab801e98c",
    "body": "H150",
    "bytes": 60340
  },
  {
    "h_mm": 0.8,
    "path": "results/H150_h080_L2_125_actual_zero_connections_4f20805d.csv",
    "sha256": "f5f43d4e7bae7ad4d6b2c4e3e75746ae0260191c3f26e26a88fb5f03a7940e0a",
    "body": "H150",
    "bytes": 64706
  },
  {
    "path": "results/D150_h060_L2_125_own_zero_endpoints_4f20805d.csv",
    "h_mm": 0.6,
    "body": "D150",
    "sha256": "58a66787320dcb6ed0133f9201e41b06de1e78dd660453d6fff8be6b103e238d",
    "bytes": 63732
  }
];

export function receive(sources, bodies, reference) {
    const measures = ['total_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs','maximum_surface_abs'];
    const sections = [];
    for (const source of sources) {
        const lines = bodies[source.path].trimEnd().split(/\r?\n/);
        const header = lines.shift().split(',');
        const aliases = [['U_J','total_J'],['Um_J','membrane_J'],['Ub_J','bending_J'],
            ['mid_abs','quadrature_mid_abs'],['exterior_abs','quadrature_exterior_abs'],
            ['interior_abs','quadrature_interior_abs'],['surface_max_abs','maximum_surface_abs']];
        const columns = aliases.map(names => header.indexOf(names.find(name => header.includes(name))));
        const angle = header.includes('degree') ? header.indexOf('degree') : header.indexOf('angle_deg');
        const index = header.includes('i') ? header.indexOf('i') : header.indexOf('i_from_full');
        if ([angle,index,...columns].some(v => v < 0) || lines.length !== 125) throw Error('Changed fixed-control table');
        const raw = lines.map(line => {
            const row = line.split(',');
            if (row.length !== header.length || [angle,index,...columns].some(j => row[j].trim() === '' || !Number.isFinite(Number(row[j])))) throw Error('Invalid numeric observation');
            return row;
        });
        const curves = [];
        for (const degree of [0,30,45,60,90]) {
            const rows = raw.filter(row => Number(row[angle]) === degree).sort((a,b) => Number(a[index]) - Number(b[index]));
            if (rows.length !== 25 || rows.some((r,i) => Number(r[index]) !== i)) throw Error('Incomplete signed amplitude series');
            const values = columns.map(j => rows.map(r => Number(r[j])));
            const peaks = values.map(v => Math.max(...v));
            const ids = values.map((v,k) => v.flatMap((value,i) => value === peaks[k] ? [i] : []));
            const U = values[0];
            const innerMin = [], innerMax = [];
            for (let i=1; i<24; ++i) {
                if (U[i] < U[i-1] && U[i] < U[i+1]) innerMin.push(i);
                if (U[i] > U[i-1] && U[i] > U[i+1]) innerMax.push(i);
            }
            curves.push({degree,peak_control_indices:ids,peak_values:peaks,
                sampled_energy_rise_from_full_J:peaks[0]-U[0],strict_interior_energy_minima:innerMin,
                strict_interior_energy_maxima:innerMax});
        }
        sections.push({body:source.body,h_mm:source.h_mm,source,curves});
    }
    return {source_commit:reference,space:'original signed L2/F15 fixed C and S curves',measure_order:measures,
        controls_per_curve:25,number_of_curves:30,sections,
        scope:'Peak indices refer to the original measured fixed controls. Spatial refinement of a peak and convergence over every intermediate control are separate numerical questions.'};
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
    const base = resolve(dirname(fileURLToPath(import.meta.url)), '..');
    const bodies = {};
    for (const s of sources) {
        const path = resolve(base,s.path);
        const hash = bytes => createHash('sha256').update(bytes).digest('hex');
        let bytes = existsSync(path) ? readFileSync(path) : Buffer.alloc(0);
        if (hash(bytes) !== s.sha256) bytes = execFileSync('git',['-C',base,'show',reference+':./'+s.path],{maxBuffer:100000});
        if (bytes.length !== s.bytes || hash(bytes) !== s.sha256) throw Error('Different fixed-control source '+s.path);
        bodies[s.path] = bytes.toString('utf8');
    }
    process.stdout.write(JSON.stringify(receive(sources,bodies,reference),null,2)+'\n');
}
