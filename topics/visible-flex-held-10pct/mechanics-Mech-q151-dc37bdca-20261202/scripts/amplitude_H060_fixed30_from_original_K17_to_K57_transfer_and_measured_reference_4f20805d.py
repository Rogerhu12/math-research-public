"""Resume the H.6 fixed-amplitude path with the original K17 to K57 transfer records."""
import hashlib
import inspect
import json
from pathlib import Path, PurePosixPath
import subprocess
from types import SimpleNamespace
from zipfile import ZipFile

import amplitude_H060_fixed30_full_curve_material_corrections_4f20805d as original
import read_H060_first_full_fixed_curve_source_stop_and_actual_arrays_4f20805d as previous

parent, radial, require = original.parent, original.radial, original.require
bind = original.source.native.bind


def git_member(base, ref, name):
    key = ref + ':./' + str(name)
    if subprocess.run(['git','cat-file','-e',key], cwd=base,
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
        from archive_restore_diagnostics_4f20805d import git_transfer
        git_transfer(base,'fetch','--depth=1','--no-tags','--filter=blob:none','origin',ref)
    return subprocess.check_output(['git','show',key],cwd=base)


def original_case(a, registration, tmp):
    refs = registration['segment_publications']

    class Historical(parent.OriginalCase):
        def __init__(self, archive, base, receipt):
            super().__init__(archive, base, receipt)
            key = str(receipt.get('artifact_id', receipt.get('archive_id')))
            self.ref = refs[key]
            self.receipt = receipt

        def manifest(self):
            name=self.directory/'run.json'
            if name.is_file() and parent.file_digest(name)==self.manifest_sha:
                return name
            rel=name.relative_to(a.base)
            raw=git_member(a.base,self.ref,rel)
            require(hashlib.sha256(raw).hexdigest()==self.manifest_sha,'Different original segment manifest')
            destination=tmp/(self.manifest_sha+'.json')
            destination.write_bytes(raw)
            return destination

        def read(self, member):
            require(not PurePosixPath(member).is_absolute() and '..' not in PurePosixPath(member).parts,
                    'Invalid original segment member')
            if member in self.names:
                return self.archive.read(member)
            if self.outputs is None:
                self.outputs = json.loads(self.manifest().read_bytes())['outputs']
            require(member in self.outputs,'Unknown original segment output '+member)
            path = self.directory/'output'/member
            expected=self.outputs[member]['sha256']
            if path.is_file() and parent.file_digest(path)==expected:
                return path.read_bytes()
            data=git_member(a.base,self.ref,path.relative_to(a.base))
            require(hashlib.sha256(data).hexdigest()==expected,'Different archived original segment output '+member)
            return data

    return Historical


def corrected_fields(a, p, tmp, registration):
    text = inspect.getsource(parent.original_fields)
    signature_guard = "progress['embedded_K17']['new_K']==90 and"
    current_guard = """progress['embedded_K17']['new_K']==57 and
                        max(progress['embedded_K17']['six_jet_relative'])<=1.e-9 and
                        progress['embedded_K17']['ring_delta_mm']<=1.e-9 and
                        progress['embedded_K17']['frame_delta']<=1.e-8 and"""
    manifest = "manifest=z.directory/'run.json'"
    require(text.count(signature_guard)==1 and text.count(manifest)==1,'Different measured path reader')
    text = text.replace(signature_guard,current_guard).replace(manifest,'manifest=z.manifest()')
    env = dict(parent.original_fields.__globals__,OriginalCase=original_case(a,registration,tmp))
    exec(compile(text,parent.__file__+'::original_57_global_plus_33_local','exec'),env)
    return env['original_fields'](a,p,tmp)


def recover_setup(a, registration, tmp):
    proof=registration['readback']
    path=a.base/proof['path']
    raw=(path.read_bytes() if path.is_file() else git_member(a.base,proof['ref'],proof['path']))
    require(len(raw)==proof['bytes'] and hashlib.sha256(raw).hexdigest()==proof['sha256'],
            'Different original source archive receipt')
    readback=json.loads(raw)
    record=readback['original_stop']['incomplete.json']
    archive=readback['source']
    require(archive==registration['source_archive'] and
            record['record']==dict(plan_sha256=registration['physical_plan'][1],kind='ValueError',
                                   reason='Changed actual pre-embedding source field') and
            not readback['source_cursors'] and not readback['field_records'] and len(readback['completed_setup'])==2,
            'Different original numerical stopping point')
    archive_file = tmp/'original_fixed30_geometry_and_natural_references.zip'
    previous.source.archive_download(archive,archive_file)
    try:
        with ZipFile(archive_file) as z:
            names=z.namelist()
            require(len(names)==len(set(names))==readback['archive_member_count'] and
                    sorted({PurePosixPath(n).parts[0] for n in names})==sorted(readback['top_level']) and
                    hashlib.sha256(z.read('incomplete.json')).hexdigest()==record['sha256'],
                    'Different original reference archive')
            restored={}
            for member in names:
                parts=PurePosixPath(member)
                require(not parts.is_absolute() and '..' not in parts.parts,'Invalid original reference member')
                if z.getinfo(member).is_dir() or member=='incomplete.json':
                    continue
                output=a.out/member
                output.parent.mkdir(parents=True,exist_ok=True)
                hashed=hashlib.sha256()
                with z.open(member) as src, output.open('wb') as dst:
                    while data:=src.read(1024*1024):
                        dst.write(data)
                        hashed.update(data)
                restored[member]=hashed.hexdigest()
            require(all(restored[k]==v['sha256'] for k,v in readback['completed_setup'].items()),
                    'Different archived source frame')
            radial.save(a.out/'original_fixed30_reference_recovery.json',dict(
                original_archive=archive['archive_id'],raw_members=restored,old_source_fields=0,
                old_deformed_source_blocks=0,old_K=17,global_K=57,physical_radial_basis_size=90))
    finally:
        archive_file.unlink()


def run(a, registration, tmp):
    p=json.loads(parent.bound(a,registration['physical_plan']).read_bytes())
    require(all(radial.sha(a.base/k)==v for k,v in registration['operators'].items()) and
            p['degree']==30 and p['h_mm']==.6, 'Different original numerical operators or shell')
    recover_setup(a,registration,tmp)
    proxy=SimpleNamespace(**vars(parent))
    proxy.original_fields=lambda a,p,tmp:corrected_fields(a,p,tmp,registration)
    resume=bind(original.resume,__file__=__file__)
    return bind(original.run,parent=proxy,resume=resume,__file__=__file__)(a,p,tmp)


if __name__=='__main__':
    bind(original.joint.main,run=run)()
