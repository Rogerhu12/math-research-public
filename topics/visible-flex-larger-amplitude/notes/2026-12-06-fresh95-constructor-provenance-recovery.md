# Completed fresh-constructor provenance envelope

Run 43675377211 emitted `fresh-constructor-provenance.json` before the word-first solver's first actual request. It identifies this run's fresh constructor. The missing old ready/capacity payloads of parent91 have separate status. The original file is at commit `6ce38704273e045d80638f237d98583079595a39` in `topics/visible-flex-larger-amplitude/notes/public-actions-43675377211-1-current576native/native-word-first-current576/`. Its 53,801 bytes have Git blob `433064edce983ec02bd1524779c7e76d688b04f0` and SHA256 `0c11d4269467258fd813b6e9c022210d6a123943f58946e1f30b310c3869df61`.

Three independent original siblings at that commit suffice. The complete fresh `native_ready.json.gz` (6,849 bytes, `2c4233e6077d96fd5f9ee248f49df1dd60a14f4d275559a99b9adc69dc3732d8`) and `native_capacity.json` (2,525 bytes, `4f0f7aaab43f8ed90c478c2983026671f4c17ddcbe25d494746a4dafc96210dc`) preserve the actual observed payloads. The original `verified-launch-intent.json` (24,576 bytes, `7fb422bc00ad726b16e73c0a00d5d89c6280e163f3b2effab3c8546a010612dd`) carries all 91 source identities and both payload hashes. Retention 55 separately records that envelope as N14.

From a Git checkout, this is the producer's original field construction and serializer, with the three original values supplied by those siblings:

```python
import gzip, hashlib, json, pathlib, subprocess, sys
ref='6ce38704273e045d80638f237d98583079595a39'
path='topics/visible-flex-larger-amplitude/notes/public-actions-43675377211-1-current576native/native-word-first-current576/'
def read(name):
    return subprocess.check_output(['git','show',ref+':'+path+name])
intent=json.loads(read('verified-launch-intent.json'))
c=read('native_capacity.json')
r=read('native_ready.json.gz')
sha=lambda b:hashlib.sha256(b).hexdigest()
assert (sha(c),sha(r))==(intent['current_capacity_sha256'],intent['complete_current_ready_sha256'])
d=dict(schema='native-word-first-fresh-constructor-provenance-v1',
       current_sources=intent['current_sources'],current_capacity=json.loads(c),
       current_ready=json.loads(gzip.decompress(r)),old_ready_capacity_payload_not_present_in91=True,
       old_ready_capacity_bitwise_comparison_not_claimed=True,
       original_true_client_validation_not_bypassed=True,native_accepted=False)
b=(json.dumps(d,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
assert len(b)==53801 and sha(b)=='0c11d4269467258fd813b6e9c022210d6a123943f58946e1f30b310c3869df61'
pathlib.Path(sys.argv[1]).write_bytes(b)
```

At `794bf85df9a50f5a8521464c6b0e5f34f6be5713`, all 17,801 distinct topic/workflow text blobs were checked. The original writer is `computations/geometry_20261115_native_word_first_current576_solve.py`. The November 29 whitespace inventory records the envelope's historical size and hashes at its fixed November 29 tree. No numerical reader takes the envelope. Retentions 29, 53, 55, 56 and 58 reference other named records under this run. The full fresh ready, capacity, 91-source identity and old-parent boundary can be recovered individually.
