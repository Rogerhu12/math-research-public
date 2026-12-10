"""Read only original outcome scalars from the six archived fine hardware words."""
from pathlib import Path
from zipfile import ZipFile
import json,hashlib
z=Path('five_old_payload.zip')
assert z.stat().st_size==73087 and hashlib.sha256(z.read_bytes()).hexdigest()=='73f4f33f2dc5ddbb979b39dda16ae27159c3de51f6ead632ad8d3359bf87d37d'
with ZipFile(z) as zip:
    # Raw computed trial table remains in the Actions artifact.
    with zip.open('five_standard_checkpoint.json') as f: raw=json.load(f)
selected=[dict(index=i,o=row['o'],sampledLowerC=row['fixedLowerCurvatureDiagnostic'],
               Dnecessary=row['Dnecessary'],mark=row['trueFiveMark'],
               extraGate=row['fixedLowerCurvatureDiagnostic']*row['Dnecessary']<=10.)
          for i,row in enumerate(raw['allFine']) if row['tag']=='pass']
assert len(selected)==6
print('ORIGINAL_SIX_LOWER '+json.dumps(selected),flush=True)
