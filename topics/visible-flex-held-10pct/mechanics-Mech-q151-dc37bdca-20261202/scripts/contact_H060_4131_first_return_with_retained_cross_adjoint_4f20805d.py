"""Retain the exact Cartesian bulk/extra tangent blocks on the H060 4131-coordinate history."""
from contextlib import ExitStack
from copy import deepcopy
from hashlib import sha256
import inspect
import json
from pathlib import Path

import contact_H060_first_return_current_products_disk_4f20805d as producer

HERE=Path(__file__).resolve()
PARENT='446f806e8a9d9e3a8a4cee3bb80b05c53812393ab8112953fceb18f198a79c69'
CROSS='6337a1798c205d527392435b56f6b475ce00179ea98ae6c827cd545d0b1c731f'
CACHE='1893e2330424a39e56315f69ec11a8ca5f9ea780727dfd3693aa6ea9bbaadebd'
MEMORY='eb6ea1f8421c433ece6fa342c06c4d8896766dae642c14947e13d5e458e99788'
check,digest=producer.check,producer.digest


def remaining_ram():
    """Return the smallest reported host and enclosing memory-cgroup headroom."""
    from pathlib import PurePosixPath
    import re

    def unescape(field):
        return re.sub(r'\\([0-7]{3})',lambda m:chr(int(m.group(1),8)),field)

    try:
        values={s.split(':',1)[0]:s.split(':',1)[1].strip() for s in Path('/proc/meminfo').read_text().splitlines()}
        amount,unit=values['MemAvailable'].split()
        if unit!='kB':
            return None
        available=[1024*int(amount)]
        membership={}
        for line in Path('/proc/self/cgroup').read_text().splitlines():
            _,controllers,rel=line.split(':',2)
            if not controllers or 'memory' in controllers.split(','):
                membership['cgroup2' if not controllers else 'cgroup']=PurePosixPath(rel)
        visited=set()
        for line in Path('/proc/self/mountinfo').read_text().splitlines():
            head,tail=line.split(' - ',1)
            kind,_,options=tail.split()[:3]
            if kind not in membership or (kind=='cgroup' and 'memory' not in options.split(',')):
                continue
            fields=head.split()
            base=PurePosixPath(unescape(fields[3]))
            mount=Path(unescape(fields[4]))
            group=membership[kind]
            if group.is_relative_to(base):
                relative=group.relative_to(base)
            elif group==PurePosixPath('/'):
                relative=PurePosixPath('.')
            else:
                continue
            if '..' in relative.parts:
                return None
            visited.add(kind)
            folder=mount/relative
            if not folder.is_dir():
                return None
            while True:
                maximum,current=(('memory.max','memory.current') if kind=='cgroup2' else
                                 ('memory.limit_in_bytes','memory.usage_in_bytes'))
                cap=folder/maximum
                if cap.is_file():
                    limit=cap.read_text().strip()
                    if limit!='max':
                        available.append(max(0,int(limit)-int((folder/current).read_text())))
                if folder==mount:
                    break
                folder=folder.parent
        if set(membership)-visited:
            return None
        return min(available)
    except (OSError,KeyError,IndexError,ValueError):
        return None


def array_digest(a):
    import numpy as np
    h=sha256()
    for i in range(0,len(a),64):
        part=np.ascontiguousarray(a[i:i+64])
        h.update(memoryview(part).cast('B'))
    return h.hexdigest()


def compare(a,b):
    ah,bh=array_digest(a),array_digest(b)
    return dict(shape=list(a.shape),dtype=a.dtype.str,candidate_sha256=ah,original_sha256=bh,
                identical=(a.shape==b.shape and a.dtype==b.dtype and ah==bh))


def save_diagnostic(path, item):
    try:
        producer.save(path,item)
    except OSError as exc:
        print('OPTIONAL_MATERIAL_TRANSPORT_RECORD_UNAVAILABLE',str(exc),flush=True)


def install(stack,out,sh,W,A,owner):
    import contact_639_retained_cartesian_cross_adjoint_4f20805d as small
    import contact_source_material_tangent_reuse_4f20805d as cached
    import contact_H060_previous_material_search_4f20805d as memory
    check(digest(small.__file__)==CROSS and digest(cached.__file__)==CACHE and digest(memory.__file__)==MEMORY,
          'Changed source tangent or original matrix transport')
    check(sh.K==24 and sh.M==28 and sh.h==.6 and sh.size==4131 and sh.basis.size==4104 and
          len(sh.basis.extra)==27 and W.shape==(4131,4125) and A.shape==(6,4131),
          'Different true held chart or allowed frame')

    def room(row, block):
        if row['calibrated']:
            return True
        available=remaining_ram()
        n=block.size
        # Keep four dense-matrix buffers and 512 MiB spare above the original cap assembly.
        reserve=4*8*n*n+512*2**20
        row['first_cap_check_required_free_B']=reserve
        row['latest_first_cap_check_available_B']=available
        if available is None or available<reserve:
            row['first_cap_original_due_to_memory']=row.get('first_cap_original_due_to_memory',0)+1
            return False
        return True

    # Only the known geometry and memory handling differ from the 639-coordinate proof.
    # The 27 mixed columns and rows, complete cap comparison, original shoulder reference and HVP checks stay active.
    method=small.changed(small.install,[
        ('block.basis.size==612','block.basis.size==4104 and block.basis.shape==(57,24,3)',1),
        ('if x.shape!=(639,) or W.shape not in ((639,632),(639,633)):',
         'if x.shape!=(4131,) or W is not active_W or stream.stream.old is not active_shell:',1),
        ("if row['disabled'] or not eligible(block):\n            return kernel.cartesian_tangent(block,x)",
         "if row['disabled'] or not eligible(block) or not room(row,block):\n            return kernel.cartesian_tangent(block,x)",1),
        ('read_cap=read_cap,read_mixed=read_mixed)',
         'read_cap=original_on_memory_error(read_cap,kernel.cartesian_tangent,measure,"cap"),'
         'read_mixed=original_on_memory_error(read_mixed,shoulder.enrichment,measure,"shoulder"))',1)],
         compare=compare,room=room,original_on_memory_error=original_on_memory_error,active_W=W,active_shell=sh)
    method(stack,out)
    # Execution identity is recorded separately from the frozen material-source contract on the old matrix.
    save_diagnostic(Path(out)/'actual_4131_tangent_transport_owner.json',
                  dict(material_owner=owner,W=array_digest(W),A=array_digest(A),coordinates=4131,allowed=4125,
                       physical_tangent=producer.digest(producer.BASE/'scripts/contact_phase_shoulder_moments_4f20805d.py'),
                       original_driver=PARENT,cross_method=CROSS,execution=digest(HERE)))


def original_on_memory_error(candidate,reference,measure,chart):
    def read(block,arg):
        try:
            return candidate(block,arg)
        except MemoryError:
            row,_=measure(block,chart)
            row.update(disabled=True,disabled_reason='RAM unavailable for the optional tangent comparison')
        return reference(block,arg)
    return read


def bind_original_matrix(rule,memory,W,record,out):
    """Use the original 4125 checked matrix itself whenever its exact field key is requested."""
    from contact_source_material_tangent_reuse_4f20805d import MaterialTangentCache
    cache=rule.stream
    meta,H=memory.latest
    check(isinstance(cache,MaterialTangentCache) and rule.name=='g5t512' and memory.W is W and
          meta['owner']==memory.owner and H.shape==(4125,4125) and not H.flags.writeable,
          'Different original full material matrix or source frame')
    key=((4131,),meta['linearization_x'],tuple(W.shape),memory.owner['W'])
    # A different input has a different cache key. An actively loaded newer entry remains first.
    if cache.entries and key not in cache.entries:
        return
    if key in cache.entries:
        check(array_digest(cache.entries[key][0])==array_digest(H),'Different full material matrix at identical source and x')
        return
    cache.entries[key]=(H,deepcopy(meta['original_HVP_check']))
    info=dict(kind='original_material_H_available_at_exact_x',owner=memory.owner['material_owner'],
              x=key[1],W=key[3],source_control=meta['source_control'],theta_rad=meta['source_theta'],
              matrix_raw_sha256=array_digest(H),source_rule=rule.name,extra_shell_traversals=0)
    record(info)
    save_diagnostic(Path(out)/'original_material_H_exact_field_reuse.json',info)


def main():
    import contact_639_retained_cartesian_cross_adjoint_4f20805d as small
    check(digest(producer.__file__)==PARENT and digest(small.__file__)==CROSS,'Different completed parent execution')
    s=Path(producer.__file__).read_text()
    start="    if bool(a.resume)!=bool(a.resume_sha256):p.error('Incomplete partial archive registration')"
    check(s.count(start)==1,'Different original argument parser')
    # Keep the original CLI, budget handling and failure record.
    s=s[s.index("if __name__=='__main__':"):]
    with ExitStack() as stack:
        body=inspect.getsource(producer.run)
        changes=[
            ("'b962abbf6fbe0129c05badd5d9c3d9c24ea0b0462f6bd0c735f6c9f5e3ca0d03',digest(__file__))",
             "'b962abbf6fbe0129c05badd5d9c3d9c24ea0b0462f6bd0c735f6c9f5e3ca0d03',PARENT,digest(__file__))"),
            ("            high.stream=MaterialTangentCache(ShoulderMomentTangent(high.stream,emit),capacity=1)",
             "            install(stack,a.out,sh,W,A,model_sha)\n            high.stream=MaterialTangentCache(ShoulderMomentTangent(high.stream,emit),capacity=1)"),
            ('                            if restored:lineage=edge',
             '                            if restored:\n                                lineage=edge\n                                bind_original_matrix(fine,memory,c.W,emit,a.out)')]
        for old,new in changes:
            check(body.count(old)==1,'Different original numerical execution at '+old)
            body=body.replace(old,new)
        env=dict(producer.run.__globals__,__name__='__main__',__file__=str(HERE),PARENT=PARENT,
                 stack=stack,install=install,bind_original_matrix=bind_original_matrix)
        exec(compile(body,str(HERE)+'::same_4131_history','exec'),env)
        exec(compile(s,str(HERE)+'::original_cli','exec'),env)


if __name__=='__main__':
    main()
