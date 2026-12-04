"""Cache the four immutable arrays used by an existing StreamedShell block, in its own temporary directory."""
from copy import copy
from contextlib import suppress
from pathlib import Path
import shutil
import tempfile
from time import perf_counter
from types import MethodType
import zipfile

import numpy as np
from amplitude_fixed_sample_disk_cache_4f20805d import array_record, read_numeric_archive, write_numeric_archive
from contact_F15_30deg_fine_4f20805d import check,raw


def attach(stream,folder,budget_mib,context,guard):
    check(stream.en is None and stream.temp is None and stream.dir is None and stream.limit==0,
          'Expected the original four-array source sampler without another disk cache')
    if budget_mib<=0:return dict(enabled=False)
    try:temp=tempfile.TemporaryDirectory(dir=folder,prefix='held-source-fixed-samples-',ignore_cleanup_errors=True)
    except OSError as exc:
        return dict(enabled=False,reason='temporary cache directory unavailable',os_error=type(exc).__name__)
    stream.temp=temp
    checksum_u=raw(stream.u)
    uncached=copy(stream);uncached.temp=None
    original=type(stream)._data
    slots={};used=0;first=set();blocked=set()
    stats=dict(enabled=True,budget_bytes=int(budget_mib*2**20),free_reserve_bytes=2*2**30,
               signature=context,rule=stream.rule,hits=0,fallbacks=0,misses=0,stored=0,source_bytes=0,
               compressed_bytes=0,bytes_read=0,first_tiles_checked=[],
               seconds=dict(source_build=0.,compressed_read=0.,compressed_write=0.,mapped_read=0.),
               mapped_reads=0,storage='compressed tiles')
    def timed(category,operation,*args):
        started=perf_counter()
        try:return operation(*args)
        finally:stats['seconds'][category]+=perf_counter()-started

    def obtain(self,i,chart,side,q):
        nonlocal used
        ch,sg,radial,_=self.schedule[i]
        check(self.old is uncached.old and ch==chart and sg==side and np.array_equal(q,radial)
              and self.u is uncached.u, 'Changed rule or geometry owner during fixed sample cache')
        key=(i,chart,side,raw(q),checksum_u)
        name=Path(temp.name)/('%06d.npz'%i)
        if key in slots:
            try:
                data=timed('compressed_read',read_numeric_archive,name,slots[key]);stats['hits']+=1;stats['bytes_read']+=name.stat().st_size
                return data
            except (OSError,ValueError,EOFError,KeyError,zipfile.BadZipFile):
                size=0
                with suppress(OSError):size=name.stat().st_size
                with suppress(OSError):name.unlink(missing_ok=True)
                used=max(0,used-size)
                slots.pop(key);blocked.add(key);stats['fallbacks']+=1
        data=timed('source_build',original,uncached,i,chart,side,q);stats['misses']+=1
        check(set(data)=={'y0','B','H','extra'},'Changed source block fields')
        if (key in blocked or not all(v.flags.c_contiguous for v in data.values())):return data
        nbytes=sum(v.nbytes for v in data.values())
        try:remaining=min(stats['budget_bytes']-used,shutil.disk_usage(folder).free-stats['free_reserve_bytes'])
        except OSError:
            stats['fallbacks']+=1
            return data
        # Avoid writing a trial archive if even a typical compressed tile could not fit. Data are still sampled normally.
        if remaining<max(2**16,nbytes//3):return data
        stage=name.with_suffix('.part');guard()
        records={k:array_record(v) for k,v in data.items()}
        try:
            timed('compressed_write',write_numeric_archive,stage,data);size=stage.stat().st_size
            if size>remaining or shutil.disk_usage(folder).free<stats['free_reserve_bytes']:return data
            if (chart,side) not in first:
                other=timed('compressed_read',read_numeric_archive,stage,records)
                check(all(array_record(other[k])==records[k] for k in data),'Fixed-sample roundtrip differs')
                first.add((chart,side))
                stats['first_tiles_checked'].append(dict(chart=chart,side=side,index=i,raw_arrays=records))
            stage.replace(name);slots[key]=records;used+=size
            stats['stored']+=1;stats['source_bytes']+=nbytes;stats['compressed_bytes']=used
        except (OSError,ValueError,EOFError,KeyError,zipfile.BadZipFile):
            blocked.add(key);stats['fallbacks']+=1
        finally:
            with suppress(OSError):stage.unlink(missing_ok=True)
        return data
    stream._data=MethodType(obtain,stream)
    return stats
