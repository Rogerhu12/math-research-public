"""Install an audit-only radix-3 extension next to an immutable q20 native source."""
import json
from resume import HERE, digest, once


def import_metric_384(s, code):
    metric = s.parent/'repro/source-root/topics/large-amplitude-twist-flex/scripts/f6tail_actual_metric.mjs'
    if digest(metric) != '36e4e642014d5afd733ed3fecc13267d23c40927e1bd2113e53abcdbb588dcb4':
        raise ValueError('Different immutable R16 periodic metric audit')
    fft_url = json.dumps((HERE/'audit_fft.mjs').as_uri())
    body = once(metric.read_text(), 'function fft(re,im,inverse=false){',
                'function fft(re,im,inverse=false){return metricFFT(re,im,inverse,radix2);}\n'
                'function radix2(re,im,inverse=false){')
    dest = s/'q20-metric-384.mjs'
    dest.write_text('import {metricFFT} from '+fft_url+';\n'+body)
    return once(code,"await import(sourceURL('f6tail_actual_metric.mjs'))",
                "await import('./q20-metric-384.mjs')")
