"""Map a newly sampled 639-coordinate geometry tile when the entire rule has disk and descriptor allocations."""
from hashlib import sha256
import inspect
from pathlib import Path
from unittest.mock import patch

SOURCE = {
    'contact_held_private_tile_descriptor_quota_4f20805d.py': 'b7bea5e647c0dbbf5bf6788aa72c6da99447afaf0e2eb2c8dfde122e3ccb43e3',
    'contact_held_rule_priority_disk_budget_4f20805d.py': '8e540f1821d9eb7249c547b070430aef8582a29ff2546fdca9e92d5ce6d7c5c1',
    'contact_639_independent_source_geometry_4f20805d.py': 'a51353b6981f6cf8057e80c1fd93bc6e5787a977f2c7c0f1c22146af43cacd31',
}


def complete_allocation(stream, budget_mib, context, descriptor_quota):
    key = context.get('order'), context.get('nt')
    if (stream.size != 639 or stream.en is not None or stream.rule.get('kind') != 'source'
            or key != (stream.rule.get('order'),stream.rule.get('nt'))
            or key not in ((5,512),(3,256),(3,512),(5,256)) or not stream.schedule
            or descriptor_quota is None or descriptor_quota < len(stream.schedule)):
        return False
    # These are the same per-array bounds as the two signed allocating classes.
    nt = key[1]
    sizes = [8*(6*len(q)*nt*3 + 3*len(q)*17*12 + 3*nt*17 + 27*6*len(q)*nt*3)+4*63
             for _,_,q,_ in stream.schedule]
    return int(budget_mib*2**20) >= sum(sizes)+max(sizes)+65536


def mapped_transport(original):
    text = inspect.getsource(original)
    example = """            if (chart,side) not in example:
                report['examples'].append(dict(chart=chart,side=side,index=i,radial_sha256=raw(q),
                    array_identities=header['arrays'],actual_layouts=header['original_layouts']))
                example.add((chart,side))"""
    remember = '    def remember(chart,side,i,q,header):\n'+'\n'.join(line[4:] for line in example.splitlines())
    edits = [
        (example, '            remember(chart,side,i,q,header)'),
        ('    def obtain(self,i,chart,side,q):', remember+'\n    def obtain(self,i,chart,side,q):'),
        ('        if len(visited)!=len(schedule) or index in declined:',
         '        if (source is not None and len(visited)!=len(schedule)) or index in declined:'),
        ("        name=source.with_suffix('.raw')",
         "        name=(root/str(index) if source is None else source).with_suffix('.raw')"),
        ('            source.unlink()\n            compressed.pop(index)',
         '            if source is not None:\n                source.unlink()\n                compressed.pop(index)'),
        ("            report['compressed_tiles']-=1\n            report['mapped_tiles']+=1",
         "            if source is not None:\n                report['compressed_tiles']-=1\n            report['mapped_tiles']+=1"),
        ("    old=copy(stream)", """    report.update(direct_first_tiles=0,direct_first_fallbacks=0,
                  direct_first_attempt_seconds=0.,direct_first_errors={})
    old=copy(stream)"""),
        ("        stage=root/(str(i)+'.part')", "        direct=False\n        stage=root/(str(i)+'.part')"),
        ('            write_numeric_archive(stage,data)', """            first=perf_counter()
            try:
                result=promote(i,data,header,None,0)
                direct=result is not None
            except handled+(MemoryError,) as exc:
                reason=type(exc).__name__
                errors=report['direct_first_errors']
                errors[reason]=errors.get(reason,0)+1
            finally:
                elapsed=perf_counter()-first
                report['direct_first_attempt_seconds']+=elapsed
                t+=elapsed
            if direct:
                report['direct_first_tiles']+=1
                remember(chart,side,i,q,header)
                # The first scientific consumer receives the exact arrays produced by its original sampler.
                return data
            report['direct_first_fallbacks']+=1
            write_numeric_archive(stage,data)"""),
        ("            report['compressed_write_s']+=perf_counter()-t",
         "            if not direct:\n                report['compressed_write_s']+=perf_counter()-t"),
    ]
    for before,after in edits:
        if text.count(before) != 1:
            raise ValueError('Changed original cache implementation')
        text = text.replace(before,after)
    namespace = dict(original.__globals__)
    exec(compile(text,inspect.getsourcefile(original)+'::first_use','exec'),namespace)
    return namespace['attach']


def install(stack):
    import contact_held_private_tile_descriptor_quota_4f20805d as transport
    import contact_held_rule_priority_disk_budget_4f20805d as primary
    import contact_639_independent_source_geometry_4f20805d as secondary

    for module in (transport,primary,secondary):
        path=Path(module.__file__)
        if sha256(path.read_bytes()).hexdigest()!=SOURCE[path.name]:
            raise ValueError('Different allocated tile transport')
    original=transport.attach
    mapped=mapped_transport(original)

    def select(stream,folder,budget_mib,context,guard,**limits):
        source=mapped if complete_allocation(stream,budget_mib,context,limits.get('descriptor_quota')) else original
        return source(stream,folder,budget_mib,context,guard,**limits)

    first=primary.RuleDiskBudget.__init__
    second=secondary.IndependentGeometry.__init__

    def allocate(self,a,reg,save,attach):
        return first(self,a,reg,save,select if attach is original else attach)

    def independent(self,allocation,transport,folder,save,register_close):
        return second(self,allocation,select if transport is original else transport,folder,save,register_close)

    stack.enter_context(patch.object(primary.RuleDiskBudget,'__init__',allocate))
    stack.enter_context(patch.object(secondary.IndependentGeometry,'__init__',independent))
