"""Continue the H.2 mm, 295-degree source read from the signed 2048-angle equilibrium."""
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve()
PREVIOUS = HERE.with_name('contact_H020_soft_free_1931_actual2048_independent4096_partial_4f20805d.py')
PREVIOUS_SHA256 = '4a36590052918f4d2ed56704502015a9925dc8c0c527c74b41288aa21bc59f90'


def run_original():
    body = PREVIOUS.read_bytes()
    if sha256(body).hexdigest() != PREVIOUS_SHA256:
        raise ValueError('Changed original 4096-angle corrector or archive reader')
    text = body.decode('utf8')
    anchor = '            path=Path(name)\n'
    if text.count(anchor) != 1:
        raise ValueError('The original archived member loop has changed')
    replacement = """            if name == 'field/fine_trials.jsonl' and name not in z.namelist():
                # The producer appends this line log during relaxation. A restart reads its terminal and arrays.
                producer.save(a.out/'absent_fine_trial_log.json',
                              dict(member=name, listed_by_producer=run['outputs'][name], in_archive=False))
                continue
""" + anchor
    scope = dict(__name__='__main__', __file__=str(HERE))
    exec(compile(text.replace(anchor, replacement), str(PREVIOUS), 'exec'), scope)


if __name__ == '__main__':
    run_original()
