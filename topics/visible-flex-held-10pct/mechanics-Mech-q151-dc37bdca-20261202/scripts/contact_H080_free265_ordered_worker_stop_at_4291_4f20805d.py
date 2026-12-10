"""The 8th field's material worker timed out inside an ordered parallel reduction."""
from pathlib import Path
from hashlib import sha256

# Preserve the original material worker, engine and numerical comparisons.
# The same point must pass its original force and direction tests before work resumes.
_legacy = 'contact_H080_free265_from_the_accepted_fifth_field_with_ordered_material_work_4f20805d.py'
_original = ['scripts/'+_legacy,'d3eb6b4caa77f0e13db0323c56d0116b0a3f225e300eb2aa5c68c8ddfa3a314d']
_blob = Path(__file__).with_name(_legacy).read_bytes()
if sha256(_blob).hexdigest()!=_original[1]:
    raise ValueError('Different numerical sources')
_prefix,_separator,_cli = _blob.decode().rpartition("\nif __name__=='__main__':")
if not _separator:
    raise ValueError('Different dispatch')
exec(compile(_prefix,__file__,'exec'),globals())

EIGHTH = '312895214de21f4c0aee1109c0d0ce8107ac24fc2d3fa12da93e721459eb0585'
EXACT = 'Material evaluation failed: TimeoutError: Saved committed physical fields and every completed material tile'


def accepted_stop(prior, index, old):
    stop=prior['stop']
    if index!=8:
        return stop['type']=='TimeoutError'
    return (old['readback'][1]==EIGHTH and old['archive']['archive_id']==16452235146
            and prior['solver_step']=='failure' and stop['type']=='RuntimeError'
            and stop['error']==EXACT and stop['trace'].rstrip().endswith('RuntimeError: '+EXACT))


binding=adapted(later.binding,[
    ("anchor['entry'] in (SECOND,own())",
     "anchor['entry']==(SECOND if index==3 else THIRD if index==5 else PREVIOUS if index==8 else own())",1),
    ("prior['stop']['type']=='TimeoutError'","accepted_stop(prior,index,old)",1)],
    THIRD=THIRD,PREVIOUS=_original,own=own,accepted_stop=accepted_stop)
context=later.scoped(later.context,binding=binding)


def adapt_run(a):
    return adapted(later.run,[("previous['entry']==(SECOND if len(keys)==1 else own())",
        "previous['entry']==(PREVIOUS if idx==8 else own())",1)],PREVIOUS=_original,
        contract=contract,scoped=precondition,own=own,context=context,binding=binding,HERE=HERE)(a)


if __name__=='__main__':
    exec(compile(_separator+_cli,__file__,'exec'),globals())
