"""Run the existing saved-array read and retain its actual failure and completed source rows."""
import hashlib
import json
from pathlib import Path
import sys
import traceback
from contextlib import ExitStack
from unittest.mock import patch


def main():
    out = Path(sys.argv[sys.argv.index('--out')+1])
    out.mkdir(parents=True,exist_ok=True)
    context = dict(stage='original module import', completed=[])
    def save(name, contents):
        target=out/name
        temp=target.with_suffix('.partial')
        temp.write_text(json.dumps(contents,indent=2,allow_nan=False)+'\n',encoding='utf8')
        temp.replace(target)
    try:
        import a60_released_chord_two_control_response_at_middle_and_saddle_4f20805d as original
        digest=lambda value:hashlib.sha256(value).hexdigest()
        if digest(Path(original.__file__).read_bytes())!='ab1e5493320b098e307dcb00841bae546b9a3880873b2528ce854e9964434e77':
            raise ValueError('Different original Cartesian response reader')
        original_read=original.source.original
        original_download=original.source.archive_download
        original_archive=original.read_archive
        original_field=original.read_field
        original_array=original.saved_array
        original_response=original.response
        def read(path,sha):
            context.update(stage='registered original file', file=path.name)
            return original_read(path,sha)
        def download(plan,dest):
            context.update(stage='registered numerical archive',archive=plan['archive_id'])
            return original_download(plan,dest)
        def archive(z,role,*rest):
            context.update(stage='original archive and connected source',role=role)
            return original_archive(z,role,*rest)
        def field(z,entry,role,label,*rest):
            context.update(stage='original coefficient / section constraints',role=role,rule=label,
                           state=entry['state_sha256'],original_x=entry['x'])
            row=original_field(z,entry,role,label,*rest)
            name='complete_'+role+'_'+label+'.json'
            save(name,row)
            context['completed'].append(dict(file=name,sha256=digest((out/name).read_bytes())))
            return row
        def array(z,folder,parts,shape):
            context.update(stage='original Cartesian matrix or force member',shape=list(shape))
            sample=original_array(z,folder,parts,shape)
            context['stage']='original Cartesian symmetry, stored hash or physical field'
            return sample
        def response(H,g,rows):
            context.update(stage='saved Cartesian tangent and two actual control lifts')
            result=original_response(H,g,rows)
            context['stage']='radial replay against saved source'
            return result
        with ExitStack() as stack:
            for mod,key,method in ((original.source,'original',read),(original.source,'archive_download',download),
                                (original,'read_archive',archive),(original,'read_field',field),
                                (original,'saved_array',array),(original,'response',response)):
                stack.enter_context(patch.object(mod,key,method))
            original.main()
    except Exception as exc:
        trace=traceback.extract_tb(exc.__traceback__)
        save('failure.json',dict(type=type(exc).__name__,message=str(exc)[:2000],context=context,
            traceback=[dict(file=Path(frame.filename).name,line=frame.lineno,function=frame.name,
                            statement=frame.line) for frame in trace[-25:]],
            existing_files=[dict(file=f.name,bytes=f.stat().st_size) for f in out.glob('*.json') if f.is_file()]))
        raise


if __name__=='__main__':
    main()
