"""Reuse original independent quadrature geometry across chronological field readbacks."""
from copy import copy
from pathlib import Path
import shutil


class IndependentGeometry:
    def __init__(self, allocation, transport, folder, save, register_close):
        self.allocation = allocation
        self.transport = transport
        self.folder = Path(folder)
        self.save = save
        self.register_close = register_close
        self.primary = {}
        self.providers = {}
        self.quotas = {}
        self.stats = {}

    def share(self, stream):
        key = (stream.rule.get('order'), stream.rule.get('nt'))
        if stream.rule.get('kind') != 'source' or stream.en is not None or stream.size != 639:
            return stream
        if key in ((5,512),(3,256)):
            self.primary[key] = stream
            return stream
        if key not in ((3,512),(5,256)):
            return stream
        if len(self.primary) != 2:
            return stream

        if key not in self.providers:
            self.allocate()
            disk_bytes, descriptors = self.quotas[key]
            if disk_bytes == 0:
                return stream
            provider = copy(stream)
            label = 'g%dt%d' % key
            values = self.transport(provider, self.folder, disk_bytes/2**20,
                    dict(independent_rule=label, h_mm=stream.old.h, order=key[0], nt=key[1]),
                    stream.guard, reserve_bytes=self.allocation.reserve, fd_reserve=64, descriptor_quota=descriptors)
            self.stats[label] = values
            if not values['enabled']:
                self.quotas[key] = (0,0)
                return stream
            values['streams_attached'] = 0
            self.providers[key] = provider
            self.register_close(provider.close)
        provider = self.providers[key]
        import numpy as np
        if not (provider.old is stream.old and provider.sp.geometry is stream.sp.geometry and
                provider.rule == stream.rule and provider.size == stream.size and
                len(provider.schedule) == len(stream.schedule) and
                np.array_equal(provider.u,stream.u) and
                provider.u.dtype == stream.u.dtype and provider.u.strides == stream.u.strides and
                all(c==k and sign==side and np.array_equal(q,t) and np.array_equal(w,v)
                    for (c,sign,q,w),(k,side,t,v) in zip(provider.schedule,stream.schedule,strict=True))):
            return stream
        # The provider validates chart, side, and material q at every request.
        # Keep weights, quadrature evaluation, controller and state on the new stream.
        stream._data = provider._data
        self.stats['g%dt%d' % key]['streams_attached'] += 1
        return stream

    def allocate(self):
        if self.quotas:
            return
        needs = {}
        for primary_key, key in (((3,256),(3,512)),((5,512),(5,256))):
            stream = self.primary[primary_key]
            nt = key[1]
            sizes = [8*(6*len(q)*nt*3 + 3*len(q)*17*12 + 3*nt*17 + 27*6*len(q)*nt*3)+4*63
                     for _,_,q,_ in stream.schedule]
            needs[key] = (sum(sizes)+max(sizes,default=0)+65536,len(sizes))
        want_bytes = sum(n[0] for n in needs.values())
        want_fds = sum(n[1] for n in needs.values())
        try:
            net = max(0,shutil.disk_usage(self.folder).free-self.allocation.reserve)
        except OSError:
            net = 0
        # Quotas for both existing primary rules stay committed through closing.
        spare = min(want_bytes,self.allocation.remainder,net)
        slots = self.allocation.fd_remaining
        slots = want_fds if slots is None else min(want_fds,slots)
        for key,(space,files) in needs.items():
            self.quotas[key] = (spare*space//want_bytes,slots*files//want_fds)
        self.allocation.report['independent_spare_bytes'] = spare
        self.allocation.report['independent_quotas'] = {
            'g%dt%d'%key: dict(disk_bytes=q[0],fd_max=q[1],actual_source_tiles=needs[key][1])
            for key,q in self.quotas.items()}
        try:
            self.allocation.save(self.allocation.path,self.allocation.report)
        except OSError:
            pass

    def install(self, source_rule_type, stream_type, stack, out):
        original = source_rule_type.__init__
        def initialize(rule, wrapped, name, *args, **kwargs):
            stream = getattr(wrapped,'stream',None)
            if isinstance(stream,stream_type) and name in ('g5t512','g3t256','g3t512','g5t256'):
                self.share(stream)
            return original(rule,wrapped,name,*args,**kwargs)
        source_rule_type.__init__ = initialize
        stack.callback(setattr,source_rule_type,'__init__',original)
        def report():
            try:
                self.save(Path(out)/'independent_geometry_cache.json',self.stats)
            except OSError:
                pass
        stack.callback(report)
