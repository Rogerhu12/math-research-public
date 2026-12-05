"""Divide measured spare filesystem space between immutable physical sample caches."""
import os
from pathlib import Path
import resource
import shutil


class RuleDiskBudget:
    def __init__(self, a, reg, save, attach):
        self.attach = attach
        self.save = save
        self.path = a.out / 'actual_material_cache_allowance.json'
        output = sum(p.stat().st_size for p in a.out.rglob('*') if p.is_file())
        estimate = (max(output,reg['producer_output_bytes']) * 145 + reg['accepted_count'] - 1) // reg['accepted_count']
        self.reserve = 2 * 2**30 + max(512 * 2**20, 2 * estimate, output + reg['zip_bytes'])
        try:
            free = shutil.disk_usage(a.grid_dir).free
        except OSError:
            free = 0
        self.remainder = max(0, free - self.reserve)
        # A negative command-line allowance selects measured available disk space.
        if a.kernel_cache_mib >= 0:
            self.remainder = min(self.remainder, int(a.kernel_cache_mib * 2**20))
        try:
            limit = resource.getrlimit(resource.RLIMIT_NOFILE)[0]
            used = len(os.listdir('/proc/self/fd'))
            self.fd_remaining = None if limit == resource.RLIM_INFINITY else max(0, limit-used-64-3)
        except (OSError,ValueError):
            limit, used, self.fd_remaining = None, None, 0
        self.rows = {}
        self.report = dict(available_bytes=free, retain_free_bytes=self.reserve, physical_output_bytes=output,
                           spendable_disk_bytes=self.remainder, fd_limit=limit, open_descriptors=used,
                           reserved_descriptors=64, rules=self.rows)
        self.save(self.path, self.report)

    def install(self, stream, folder, unused_budget_mib, context, guard):
        order, nt = context['order'], context['nt']
        key = (order,nt)
        if key not in ((5,512),(3,256)) or (key==(3,256) and 'g5t512' not in self.rows):
            raise ValueError('Different chronology source rule or priority')
        # Four original float64 factors y0, B, H, extra for the 639-coordinate model.
        # These sizes only choose a disk budget. Every physical tile still verifies
        # its own real shapes, strides, signed zeros and raw hashes on promotion.
        sizes=[]
        for _,_,q,_ in stream.schedule:
            n=len(q)
            sizes.append(8*(6*n*nt*3+3*n*17*12+3*nt*17+27*6*n*nt*3)+4*63)
        total=sum(sizes)
        # During the last promotion a raw tile and its compressed predecessor coexist.
        need=total+max(sizes,default=0)+65536
        budget=min(self.remainder,need)
        self.remainder-=budget
        quota=len(sizes) if self.fd_remaining is None else min(self.fd_remaining,len(sizes))
        if self.fd_remaining is not None:
            self.fd_remaining-=quota
        label='g%dt%d'%key
        self.rows[label]=dict(tiles=len(sizes), upper_mapped_bytes=total, requested_disk_bytes=need,
                              assigned_disk_bytes=budget, assigned_mapping_descriptors=quota,
                              remaining_disk_bytes=self.remainder)
        self.save(self.path,self.report)
        return self.attach(stream,folder,budget/2**20,context,guard,reserve_bytes=self.reserve,
                           fd_reserve=64,descriptor_quota=quota)
