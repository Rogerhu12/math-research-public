"""Supply the two original synchronous W arrays from the real 588 archive.

This is an input library, not a physical worker. It reads signed saved arrays
only, keeps their actual 588 containers and provenance, and supplies no A/H0,
historical field, material work, substitute basis or accepted result.
"""
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
from zipfile import ZipFile

import numpy as np

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H080-original-sync-W-from-actual-588-input-library-v1'
EXTRACTOR = ['scripts/extract_H080_original_sync639_and_627_bases_from_the_verified_657_matrix_4f20805d.py',
             '69b31b4b9eba6326f5e0193f5534ec8574ef2f001a8a3c37c0938d05c0187295']
TRANSPORT = ['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
             '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
REPORT = ['results/runs/48399218635/extension-1-extract-H080-original-sync639-W-from-saved657/output/H080_original_sync639_and_627_W_extracted_from_saved657.json',
          '183749a63be8604cca4eb8d6db5a38d65413fe856f28a394f12665a8a82ac20a']
RUN = ['results/runs/48399218635/extension-1-extract-H080-original-sync639-W-from-saved657/run.json',
       'f50a958e8b85e1fd69214135a0d60ab0cedd9ace32fefad89931eba7af093b91']
RAW = {'W627':'4eb4cd32522887bd4a5684952e7cfb1e1e449e51f973994c28a4f2eb3deaafa0',
       'W639':'d819611c1ab6b061a7f09b67a88fba1c0e79fcb64ad64385374581db78716bca'}
FULL_RAW = '85168b888cab991423400be722139e78a6e51f16ac7807145a5bd030ae2abffd'
CASE = 'extract-H080-original-sync639-W-from-saved657'
PUBLICATION = dict(source_commit='28eaa24c7d4a807463102e0ea3ea332a0de83a17',
    actual=dict(path=REPORT[0],bytes=6990,sha256=REPORT[1],git_blob='667f8bbb723ac01f98ad29af60c9a028ecd83905'),
    run=dict(path=RUN[0],bytes=3367,sha256=RUN[1],git_blob='478f3ee48683169c6c976b7e10a9c7358a33306d'))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def raw(value):
    return digest(np.ascontiguousarray(value).tobytes())


def signed(ref):
    path = (BASE / ref[0]).resolve()
    require(path.is_relative_to(BASE) and path.is_file() and not path.is_symlink(), 'Missing signed W input text')
    data = path.read_bytes()
    require(0 < len(data) < 100000 and digest(data) == ref[1], 'Different signed W input text ' + ref[0])
    return data


def module(ref, name):
    signed(ref)
    spec = importlib.util.spec_from_file_location(name, BASE / ref[0])
    require(spec is not None and spec.loader is not None, 'Invalid signed W input module')
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def materialize(request, directory, destination):
    """Return (W627, W639, delivery) after checking every original container.

    A caller must separately bind actual recovered A/H0 and the original native
    capture. This function does not install hooks or alter a scientific owner.
    """
    p = json.loads(signed(request))
    entry = [HERE.relative_to(BASE).as_posix(), digest(HERE.read_bytes())]
    require(p['schema'] == SCHEMA and p['entry'] == entry and p['extractor'] == EXTRACTOR and
            p['transport'] == TRANSPORT and p['actual'] == REPORT and p['run'] == RUN and p['raw'] == RAW and
            p['publication'] == PUBLICATION,
            'Different actual original-W input binding')
    read_body, run_body = signed(REPORT), signed(RUN)
    read, run = json.loads(read_body), json.loads(run_body)
    execution, arc = p['original_execution'], p['archive']
    require(execution == dict(run_id=48399218635,job_id=148644062283,attempt=1,case=CASE,
                             source_commit='7692afbf9ec9983c474e271a3791457f90bf48c0') and
            arc == dict(run_id=execution['run_id'],job_id=execution['job_id'],source_commit=execution['source_commit'],
                        archive_id=16333399326,archive_name='q151-extension-48399218635-1-'+CASE,
                        archive_bytes=9326480,archive_sha256='24437002e154ae025bb5d949b4b4ac46820c261abf1dcaac1331090e725585cd') and
            p['original_step_conclusions'] == {'7':'success','10':'success','11':'success','12':'success'},
            'Different actual 588 extraction execution or archive')
    expected_execution = {k:execution[k] for k in ('run_id','attempt','case','source_commit')}
    require(read['entry'] == EXTRACTOR and read['execution'] == expected_execution and
            read['schema'] == 'q151-H080-original-sync-bases-from-saved657-v1' and
            read['original_matrix_raw_verified'] is True and read['original_A_and_H0_recovered'] is False and
            read['original_accepted_fields_reopened'] is False and read['original_zip_reconstructed'] is False and
            read['original_compressed_matrix_bytes_reconstructed'] is False and
            read['new_equilibria'] == read['new_hessian_integrations'] == read['new_material_integrations'] == 0 and
            read['observations']['actual_extracted_raw'] == read['observations']['original_expected_raw'] == RAW and
            read['observations']['added_rows_of_627_old_columns_are_zero'] is True and
            read['observations']['added_rows_of_639_old_columns_are_zero'] is True and
            read['observations']['full_W_raw'] == FULL_RAW,
            'Different actual extracted array evidence')
    require(str(run['run_id']) == str(execution['run_id']) and str(run['attempt']) == '1' and
            run['source_sha'] == execution['source_commit'] and run['case'] == run['job']['name'] == CASE and
            run['script_sha256'] == EXTRACTOR[1] and run['job']['script'] == Path(EXTRACTOR[0]).name and
            run['solver_step'] == run['source_recovery'] == 'success' and
            run['job']['args'][:4] == ['--plan','{task}/'+read['request'][0],'--plan-sha256',read['request'][1]] and
            run['outputs'][Path(REPORT[0]).name] == dict(bytes=len(read_body),sha256=REPORT[1]),
            'Different original extraction manifest or request')
    names = {'W627':('H080_original_sync_W627_from_saved657.npz',[627,620]),
             'W639':('H080_original_sync_W639_from_saved657.npz',[639,632])}
    needed = [[Path(REPORT[0]).name,len(read_body),REPORT[1]],read['preserved_complete_W'],
              *read['preserved_source_documents']]
    for key, (name, shape) in names.items():
        item = read['arrays'][key]
        recorded = run['outputs'][name]
        require(item['member'] == name and item['shape'] == shape and item['dtype'] == '<f8' and
                item['raw_sha256'] == RAW[key] == recorded['npy_raw_payload_sha256']['values.npy'] and
                (item['bytes'],item['sha256']) == (recorded['bytes'],recorded['sha256']),
                'Different registered extracted W member')
        needed.append([name,item['bytes'],item['sha256']])
    require(read['preserved_complete_W'] == read['source_array'] and
            read['source_owner']['payload'] == {'W':FULL_RAW}, 'Different complete original W source')
    for name,count,expected in needed:
        recorded=run['outputs'][name]
        require((recorded['bytes'],recorded['sha256']) == (count,expected),
                'Different actual published W member '+name)
    require(run['outputs'][read['preserved_complete_W'][0]]['npy_raw_payload_sha256']['W.npy'] == FULL_RAW,
            'Different published complete W raw identity')
    destination, directory = Path(destination), Path(directory)
    destination.mkdir(parents=True,exist_ok=True)
    directory.mkdir(parents=True,exist_ok=True)
    require(all(Path(row[0]).name == row[0] and 0 < row[1] < 5000000 for row in needed) and
            len({row[0] for row in needed}) == len(needed), 'Unsafe or duplicate saved W member')
    inherited = all((destination/row[0]).is_file() and not (destination/row[0]).is_symlink() and
                    (destination/row[0]).stat().st_size == row[1] and
                    digest((destination/row[0]).read_bytes()) == row[2] for row in needed)
    extraction = module(EXTRACTOR, '_q151_verified_W_input_extract_functions')
    actual=None
    if not inherited:
        transport = module(TRANSPORT, '_q151_verified_W_input_transport')
        path = directory/'original_W_extraction_16333399326.zip'
        actual = transport.original_download(p,path)
        require(actual['name'] == CASE and actual['job_id'] == execution['job_id'] and
                path.stat().st_size == arc['archive_bytes'] and digest(path.read_bytes()) == arc['archive_sha256'],
                'Different original extraction download')
        with ZipFile(path) as z:
            require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate extraction archive member')
            for row in needed:
                body = extraction.member(z,row,5000000)
                extraction.write(destination/row[0],body)
    arrays = {}
    for key,(name,shape) in names.items():
        item = read['arrays'][key]
        with np.load(destination/name,allow_pickle=False) as f:
            require(set(f.files) == {'metadata','values'}, 'Different extracted W inventory')
            metadata = json.loads(f['metadata'].item())
            value = f['values'].copy()
        expected = dict(schema=read['schema']+'/array',entry=read['entry'],request=read['request'],
            execution=read['execution'],source_archive=read['original_archive'],source_array=read['source_array'],
            original_frame=read['original_frame'],matrix=key,row_stop=shape[0],column_stop=shape[1],
            original_raw_sha256=RAW[key],payload={'values':RAW[key]})
        require(metadata == expected and list(value.shape) == shape and value.dtype.str == '<f8' and
                np.isfinite(value).all() and raw(value) == RAW[key], 'Different original W array or owner')
        arrays[key] = value
    with np.load(destination/read['preserved_complete_W'][0],allow_pickle=False) as f:
        require(set(f.files) == {'metadata','W'} and json.loads(f['metadata'].item()) == read['source_owner'],
                'Different complete W metadata')
        full = f['W'].copy()
    require(full.shape == (657,650) and full.dtype.str == '<f8' and raw(full) == FULL_RAW and
            np.array_equal(full[:639,:632],arrays['W639']) and not np.any(full[639:,:632]) and
            np.array_equal(full[:627,:620],arrays['W627']) and not np.any(full[627:,:620]),
            'Changed exact inherited columns of the original W')
    stored_read = (destination/Path(REPORT[0]).name).read_bytes()
    require(stored_read == read_body, 'Different archived extraction receipt')
    proof = dict(schema=SCHEMA+'/delivery',entry=entry,request=request,original_execution=execution,
        original_archive=arc,actual=REPORT,actual_run=RUN,source_publication=p['publication'],
        original_job_checked_during_download=actual,
        mode='verified_inherited_original_containers' if inherited else 'copied_from_verified_actual_588_archive',
        preserved_members=needed,original_raw=RAW,full_W_raw=FULL_RAW,
        current_execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),source_commit=os.environ['GITHUB_SHA'],
                               attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),case=os.environ['CASE']),
        original_W_raw_verified=True,original_A_or_H0_supplied=False,
        historical_field_supplied=False,new_equilibria=0,new_material_integrations=0,
        original_expired_ZIP_recreated=False,original_expired_NPZ_bytes_recreated=False)
    body = (json.dumps(proof,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    require(len(body)<100000, 'Oversized W input delivery receipt')
    label='W_input_delivery_'+str(proof['current_execution']['run_id'])+'_'+str(proof['current_execution']['attempt'])+'.json'
    temp=destination/(label+'.partial');temp.write_bytes(body);temp.replace(destination/label)
    return arrays['W627'],arrays['W639'],proof
