from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json, sys

def check(source_path, last_path):
    src = source_path.read_bytes()
    raw = last_path.read_bytes()
    assert sha256(src).hexdigest() == 'd0e3bd35379e16b195284f62d81697384c38906ad53b1cafa2e282ba2e67ccf3'
    assert sha256(raw).hexdigest() == '8fd6174f30cf08a0d62c151a8de5608a9381a6f164e0290fd9b20862fe97e189'
    base = json.loads(src, parse_float=F)
    rows = json.loads(raw)['rows']
    err, room, loss = [], [], []
    for row in rows:
        direction = row['direction']
        for b in range(5):
            a = [F(x) for x in base['center'][b][:2]]
            norm = sum(abs(x * y) for x, y in zip(a, direction))
            centre = sum(x * y for x, y in zip(a, direction))
            signed_error = abs(F(row['centers'][b]) - centre)
            scalar = F('3.479143e-6') * F('1.503783e-9')
            envelope = sum(abs(u) * (min(F(z['halfWidth'][b][j]) for z in base['budgets']) +
                            scalar * F(base['budgets'][0]['wholeWeighted'][j])) for j, u in enumerate(direction))
            extra = F('1.00001') * F(row['halfWidths'][b]) + F('1e-80') - envelope
            err.append(signed_error + F('1e-12') * norm)
            room.append(extra)
            loss.append(err[-1] / extra)
            assert extra > err[-1]
    assert len(err) == 40 and max(err) < F('4.883e-40') and min(room) > F('7.8513408e-23')
    assert max(loss) < F('2.753e-18')
    return len(err), float(max(err)), float(min(room)), float(max(loss))

if __name__ == '__main__':
    print(check(*map(Path, sys.argv[1:])))
