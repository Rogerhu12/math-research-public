"""Read the odd material orbit once per source block across several registered thickness histories."""

import amplitude_fixed_path_angular_source_4f20805d as reader
from fold_K65_angular_deformed_border_4f20805d import bound


def pooled_fields(a, plan, model, rule, tmp):
    fields = {}
    metadata = []
    roots = []
    for spec in plan['families']:
        # The source loader checks each original chart, x, parent receipt, and original even accumulator.
        physical = reader.path.geom.load_signed(a.base,spec['physical_plan'],spec['physical_plan_sha256'])
        roots.append((physical['original_anchor_plan'],physical['original_anchor_plan_sha256'],
                      physical['actual_natural_metric']))
        group, meta = reader.original(a,spec,model,rule,tmp)
        reader.require(not fields.keys() & group.keys(), 'Two producers name the same physical state')
        fields.update(group)
        metadata.append(meta)
    reader.require(len(roots)>=2 and all(root==roots[0] for root in roots) and
                   all(m['physical_rules']==metadata[0]['physical_rules'] for m in metadata) and
                   len(fields)==plan['expected_measured_fields']==len(plan['point_receipts']) and
                   {n for g in plan['families'] for n in g['point_receipts']}==set(fields)==set(plan['point_receipts']),
                   'Different model family, original ring, natural components or source membership')
    for group in plan['families']:
        reader.require(all(plan['point_receipts'][n]==v for n,v in group['point_receipts'].items()),
                       'Different combined field receipt')
    return fields,metadata[0]


def main():
    resume = bound(reader.restore,__file__=__file__)
    run = bound(reader.run,__file__=__file__,restore=resume)
    run.__globals__['original'] = pooled_fields
    bound(reader.main,__file__=__file__,run=run)()


if __name__=='__main__':
    main()
