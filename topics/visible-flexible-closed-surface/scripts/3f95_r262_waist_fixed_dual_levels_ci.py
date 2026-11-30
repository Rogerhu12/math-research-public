"""Run genuinely higher fixed-shape shoulder fields, their complete Gram bounds and geometry."""
import hashlib
import importlib.util
import inspect
from pathlib import Path

HERE=Path(__file__).resolve().parent
RULE_DRIVER='1d25e89646dcd09063c5420381ddb20944004179b663ab8e4b1157506f8f2be5'
source=HERE/'3f95_r262_waist_twofold_large_ci.py'
if hashlib.sha256(source.read_bytes()).hexdigest()!=RULE_DRIVER:
    raise ValueError('Rule-check driver changed')
spec=importlib.util.spec_from_file_location('original_rule_driver',source)
base=importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
body=inspect.getsource(base.main)
start=body.index("    producer = scripts/")
end=body.index("    def run(label", start)
body=body[:start]+'''    producer=scripts/'3f95_r262_waist_dual_harmonic_shoulder.py'
    verifier=scripts/'3f95_r262_waist_dual_harmonic_levels.py'
    if sha(producer)!='28d024b27841fc78208fb0222a4e35a8c177750ccd51b781fa569f0d40cbab4f':
        raise ValueError('Changed fixed two-harmonic field')
    if sha(verifier)!='075c7a164b21d836aa4e5298c225ebb3ba0fd4a06d72319a3904b4f6c73ed268':
        raise ValueError('Changed complete-shoulder proof')
'''+body[end:]
start=body.index('    for amplitude,reference in historical.items()')
body=body[:start]+'''    from fractions import Fraction as Q
    lower=Q(478383351577306439,360287970189639680000000000)
    parent='461239b2b42fa73e33d17df25afac46f96db545a43a01fc8f5813b7b3a0d309b'
    completed=[]
    for mode,angles in ((96,432),(108,480),(144,624)):
        label=str(mode)
        folder=root/('field-'+label)
        physical=run('generate-'+label,producer,'--out',folder,'--modes',mode,'--angles',angles,
                     '--step','.00032','--cells',144,'--observation',289,527)
        path=folder/f'compensated-m{mode}.npz'
        field=sha(path)
        if len(physical)!=2 or any(p['field']!=field for p in physical):
            raise ValueError('Actual field/observer mismatch')
        result=run('gram-'+label,verifier,path,'--mode',mode)[0]
        if result['field']!=field or result['integration_sites']!=[144,21,8192]:
            raise ValueError('Complete Gram field mismatch')
        upper=Q(result['exact_upper'])
        descending=upper<lower
        emit('same-fixed-input-level',mode=mode,field=field,compared_parent=parent,
             parent_lower=str(lower),upper=str(upper),strict=descending)
        completed.append((upper,mode,path,result))
        if descending:
            parent=field
            lower=Q(result['exact_lower'])
    upper,mode,path,result=min(completed,key=lambda row:row[0])
    receipt=root/f'gram-{mode}.jsonl'
    shape=run('cover-best-'+str(mode),verifier,path,'--mode',mode,'--geometry',receipt)[0]
    if (shape['field']!=sha(path) or shape['source_gram_receipt']!=sha(receipt)
            or not shape['projection_injective'] or shape['panels']!=144):
        raise ArithmeticError('Full geometry cover failed')
    pull_rules()
'''
base.SCIENCE='c2acc8fdf06d8d010c13d5248b62846d6bf41957'
scope=dict(vars(base))
scope['__file__']=str(Path(__file__))
exec(compile(body,str(source),'exec'),scope)
if __name__=='__main__':
    scope['main']()
