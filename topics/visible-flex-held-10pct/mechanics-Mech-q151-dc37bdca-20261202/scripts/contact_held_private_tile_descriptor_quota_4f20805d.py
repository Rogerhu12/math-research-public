"""Transport the four fixed StreamedShell arrays using the existing lossless and private mapping implementations."""
from contextlib import suppress
from copy import copy
from pathlib import Path
from time import perf_counter
from types import MethodType
import mmap
import resource
import os
import shutil
import tempfile
import zipfile


def attach(stream, folder, budget_mib, context, guard, reserve_bytes=2*2**30, fd_reserve=64, descriptor_quota=None):
    # Production calls this after importing the six frozen physical modules.
    import numpy as np
    from amplitude_private_mapped_samples_4f20805d import offsets, views, stamp
    from amplitude_stride_preserving_samples_4f20805d import layout, reconstruct
    from amplitude_fixed_sample_disk_cache_4f20805d import array_record, read_numeric_archive, write_numeric_archive
    from contact_F15_30deg_fine_4f20805d import check, raw

    check(stream.en is None and stream.temp is None and stream.dir is None and stream.limit == 0,
          'Expected the original four-array sampler')
    report = dict(enabled=False, context=context, rule=stream.rule, budget_bytes=int(budget_mib*2**20),
                  free_reserve_bytes=max(2*2**30,int(reserve_bytes)), reserved_descriptors=int(fd_reserve),
                  promotions_limited_by_descriptors=False, build_s=0., compressed_write_s=0., compressed_read_s=0.,
                  mapped_write_verify_s=0., mapped_read_setup_s=0., builds=0, compressed_hits=0, mapped_hits=0,
                  compressed_bytes_read=0, logical_mapped_bytes_returned=0, compressed_stored_bytes=0,
                  mapped_stored_bytes=0, max_temporary_combined_bytes=0, fallbacks=0,
                  mapped_tiles=0, compressed_tiles=0, original_tiles=len(stream.schedule), examples=[])
    if budget_mib <= 0:
        return report
    try:
        temp=tempfile.TemporaryDirectory(prefix='held-four-arrays-',dir=folder,ignore_cleanup_errors=True)
    except OSError as exc:
        report['cache_start_error']=type(exc).__name__
        return report
    report['enabled']=True
    old=copy(stream)
    original=type(stream)._data
    schedule=stream.schedule
    source_u=stream.u
    root=Path(temp.name)
    compressed={}
    mappings={}
    visited=set()
    declined=set()
    example=set()
    handled=(OSError,ValueError,EOFError,KeyError,zipfile.BadZipFile,BufferError)
    def storage():
        return report['mapped_stored_bytes']+report['compressed_stored_bytes']
    def room():
        return min(report['budget_bytes']-storage(),shutil.disk_usage(root).free-report['free_reserve_bytes'])
    def open_map(item):
        handle,starts,fingerprint,header=item
        check(stamp(handle.fileno())==fingerprint,'Changed immutable mapping descriptor')
        private=mmap.mmap(handle.fileno(),0,access=mmap.ACCESS_COPY)
        return views(private,header,starts,False)
    def descriptors_available():
        if descriptor_quota is not None and len(mappings)>=descriptor_quota:
            report['promotions_limited_by_descriptors']=True
        if report['promotions_limited_by_descriptors']:
            return False
        try:
            limit=resource.getrlimit(resource.RLIMIT_NOFILE)[0]
            used=len(os.listdir('/proc/self/fd'))
            report['descriptor_soft_limit']=limit
            report['descriptor_count_before_last_promotion']=used
            enough=limit==resource.RLIM_INFINITY or limit-used>report['reserved_descriptors']+3
        except (OSError,ValueError):
            enough=False
        if not enough:
            report['promotions_limited_by_descriptors']=True
        return enough

    def promote(index,arrays,header,source,compressed_size):
        # Preserve all reachable tiles before consuming extra bytes to save decompression.
        if len(visited)!=len(schedule) or index in declined:
            return None
        starts,size=offsets(header)
        if room()<size or not descriptors_available():
            return None
        fd=None
        name=source.with_suffix('.raw')
        try:
            with name.open('xb+') as out:
                os.posix_fallocate(out.fileno(),0,size)
                with mmap.mmap(out.fileno(),size,access=mmap.ACCESS_WRITE) as mapped:
                    dest=views(mapped,header,starts,True)
                    for k,a in arrays.items():
                        np.copyto(dest[k],a,casting='no')
                    del dest
                os.fchmod(out.fileno(),0o400)
            fd=name.open('rb')
            name.unlink()
            item=(fd,starts,stamp(fd.fileno()),header)
            check(item[2][-1]==0,'Mapped geometry still has a link')
            result=open_map(item)
            for k,a in result.items():
                check(array_record(a)==header['arrays'][k] and layout(a)==header['original_layouts'][k],
                      'Mapped tile failed its original SHA, stride or alignment')
            source.unlink()
            compressed.pop(index)
            report['max_temporary_combined_bytes']=max(report['max_temporary_combined_bytes'],storage()+size)
            report['mapped_stored_bytes']+=size
            report['compressed_stored_bytes']-=compressed_size
            report['compressed_tiles']-=1
            report['mapped_tiles']+=1
            mappings[index]=item
            fd=None
            return result
        finally:
            if fd is not None:
                fd.close()
            with suppress(OSError):
                name.unlink(missing_ok=True)
    def obtain(self,i,chart,side,q):
        ch,sg,radial,_=schedule[i]
        check(self.old is old.old and self.u is source_u and ch==chart and sg==side and np.array_equal(q,radial),
              'Changed source rule or material owner')
        visited.add(i)
        if i in mappings:
            t=perf_counter()
            try:
                result=open_map(mappings[i])
                report['mapped_hits']+=1
                report['logical_mapped_bytes_returned']+=sum(a.nbytes for a in result.values())
                return result
            except handled:
                fd,_,fingerprint,_=mappings.pop(i)
                fd.close()
                report['mapped_stored_bytes']-=fingerprint[2]
                report['mapped_tiles']-=1
                declined.add(i)
                report['fallbacks']+=1
            finally:
                report['mapped_read_setup_s']+=perf_counter()-t
        if i in compressed:
            path,size,header=compressed[i]
            t=perf_counter()
            try:
                data=read_numeric_archive(path,header['arrays'])
                data={k:reconstruct(v,header['original_layouts'][k]) for k,v in data.items()}
                report['compressed_hits']+=1
                report['compressed_bytes_read']+=size
            except handled:
                compressed.pop(i)
                report['compressed_stored_bytes']-=size
                report['compressed_tiles']-=1
                declined.add(i)
                with suppress(OSError):
                    path.unlink(missing_ok=True)
                report['fallbacks']+=1
                data=None
            finally:
                report['compressed_read_s']+=perf_counter()-t
            if data is not None:
                t=perf_counter()
                try:
                    other=promote(i,data,header,path,size)
                    return data if other is None else other
                except handled:
                    declined.add(i)
                    report['fallbacks']+=1
                    return data
                finally:
                    report['mapped_write_verify_s']+=perf_counter()-t
        t=perf_counter()
        data=original(old,i,chart,side,q)
        report['build_s']+=perf_counter()-t
        report['builds']+=1
        check(set(data)=={'y0','B','H','extra'},'Unexpected material factors')
        if i in declined or any(not a.flags.c_contiguous for a in data.values()):
            return data
        stage=root/(str(i)+'.part')
        t=perf_counter()
        try:
            nbytes=sum(a.nbytes for a in data.values())
            if room()<max(65536,nbytes//3):
                return data
            header=dict(arrays={k:array_record(a) for k,a in data.items()},
                        original_layouts={k:layout(a) for k,a in data.items()})
            write_numeric_archive(stage,data)
            size=stage.stat().st_size
            if storage()+size>report['budget_bytes'] or shutil.disk_usage(root).free<report['free_reserve_bytes']:
                return data
            path=stage.with_suffix('.npz')
            stage.replace(path)
            compressed[i]=(path,size,header)
            report['compressed_stored_bytes']+=size
            report['compressed_tiles']+=1
            if (chart,side) not in example:
                report['examples'].append(dict(chart=chart,side=side,index=i,radial_sha256=raw(q),
                    array_identities=header['arrays'],actual_layouts=header['original_layouts']))
                example.add((chart,side))
        except handled:
            declined.add(i)
            report['fallbacks']+=1
        finally:
            report['compressed_write_s']+=perf_counter()-t
            with suppress(OSError):
                stage.unlink(missing_ok=True)
        return data
    previous_close=stream.close
    def close():
        try:
            for fd,_,_,_ in mappings.values():
                fd.close()
            mappings.clear()
            temp.cleanup()
        finally:
            previous_close()
    stream._data=MethodType(obtain,stream)
    stream.close=close
    return report
