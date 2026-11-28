#!/usr/bin/env python3
"""Run the complete original shooting linear solve with typed COO storage.

Every original node, Jacobian entry, boundary row, scale, right-hand side,
SuperLU option and long-double refinement/residual expression is retained.
Only the COO container and two last-use references differ.  This is an
independent execution source, not a relabelled run of the frozen helper.
"""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parents[1]/'nonlinear_tail/m3_sparse_shooting_deliverable/sparse_shooting_linear.py'
ORIGINAL_SHA256 = 'a52567b2bfaded2fa9271a08f3cd969dc0291261f22cf2847c83234d93462fa5'
SCHEMA = 'original-all-node-shooting-typed-coo-storage-v1'

OLD_ASSEMBLY = """ratio=sc[1:]/sc[:-1];row=[];col=[];data=[]
for j in range(L):
 row.extend((j*K+np.arange(K)).tolist());col.extend((j*K+np.arange(K)).tolist());data.extend(np.ones(K).tolist())
 row.extend(np.repeat(j*K+np.arange(K),K).tolist());col.extend(np.tile((j+1)*K+np.arange(K),K).tolist());data.extend((-ratio[j]*Js[j]).ravel().tolist())
for k in range(M):
 row.extend([L*K+k,L*K+M+k,L*K+M+k]);col.extend([k,L*K+M+k,L*K+k]);data.extend([1.,1.,-g[k]])
A=coo_matrix((data,(row,col)),shape=(n,n)).tocsc();A.eliminate_zeros()
"""

NEW_ASSEMBLY = """ratio=sc[1:]/sc[:-1]
_complete_coo_count=L*(K*K+K)+3*M
_complete_index_dtype=np.int32 if max(n,_complete_coo_count)<=np.iinfo(np.int32).max else np.int64
row=np.empty(_complete_coo_count,dtype=_complete_index_dtype)
col=np.empty(_complete_coo_count,dtype=_complete_index_dtype)
data=np.empty(_complete_coo_count,dtype=float)
_complete_cursor=0
for j in range(L):
 _complete_end=_complete_cursor+K
 row[_complete_cursor:_complete_end]=j*K+np.arange(K)
 col[_complete_cursor:_complete_end]=j*K+np.arange(K)
 data[_complete_cursor:_complete_end]=np.ones(K)
 _complete_cursor=_complete_end
 _complete_end=_complete_cursor+K*K
 row[_complete_cursor:_complete_end]=np.repeat(j*K+np.arange(K),K)
 col[_complete_cursor:_complete_end]=np.tile((j+1)*K+np.arange(K),K)
 data[_complete_cursor:_complete_end]=(-ratio[j]*Js[j]).ravel()
 _complete_cursor=_complete_end
for k in range(M):
 _complete_end=_complete_cursor+3
 row[_complete_cursor:_complete_end]=[L*K+k,L*K+M+k,L*K+M+k]
 col[_complete_cursor:_complete_end]=[k,L*K+M+k,L*K+k]
 data[_complete_cursor:_complete_end]=[1.,1.,-g[k]]
 _complete_cursor=_complete_end
if _complete_cursor!=_complete_coo_count:raise RuntimeError('Incomplete original COO inventory')
A=coo_matrix((data,(row,col)),shape=(n,n)).tocsc();A.eliminate_zeros()
del row,col,data
"""


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def source_contract():
    """Recover the exact frozen source by reversing the declared edits."""
    before = ORIGINAL.read_text()
    if hashlib.sha256(before.encode()).hexdigest() != ORIGINAL_SHA256:
        raise ValueError('The complete original shooting linear source changed')
    converted = "Js=np.asarray(x['Js'],float).reshape(L,K,K);sc="
    metadata_anchor = "trace=os.environ.get('VISIBLE_FLEX_SPARSE_TRACE')\n"
    metadata = """out['linear_storage']=dict(_storage_provenance,
    complete_COO_entries_before_zero_elimination=int(_complete_coo_count),
    COO_index_dtype=np.dtype(_complete_index_dtype).name,
    copied_JSON_Js_reference_released=True,consumed_COO_inputs_released=True,
    all_original_rows_columns_refinements_and_residuals_retained=True)
"""
    changes = (
        (converted, "Js=np.asarray(x['Js'],float).reshape(L,K,K);del x['Js'];sc="),
        (OLD_ASSEMBLY, NEW_ASSEMBLY),
        (metadata_anchor, metadata+metadata_anchor),
    )
    after = before
    for old, new in changes:
        if after.count(old) != 1:
            raise ValueError('The original typed-COO source anchor is not unique')
        after = after.replace(old, new, 1)
    recovered = after
    for old, new in reversed(changes):
        if recovered.count(new) != 1:
            raise ValueError('The complete typed-COO change is not uniquely reversible')
        recovered = recovered.replace(new, old, 1)
    if recovered != before:
        raise ValueError('An undeclared original linear expression changed')
    # The whole solve, two refinements, and both residual diagnostics are
    # literally inherited.  Only the later scalar provenance is additional.
    original_math = before.split("mode=x['mode']\n", 1)[1].split(metadata_anchor, 1)[0]
    actual_math = after.split("mode=x['mode']\n", 1)[1].split(metadata, 1)[0]
    if actual_math != original_math:
        raise ValueError('The original full RHS/solve/refinement/residual block changed')
    provenance = dict(schema=SCHEMA, source=ref(__file__), original_source=ref(ORIGINAL),
        original_source_sha256=ORIGINAL_SHA256,
        executed_source_sha256=hashlib.sha256(after.encode()).hexdigest(),
        reversing_declared_storage_changes_restores_original=True,
        original_rhs_splu_refinements_residual_block_sha256=
            hashlib.sha256(original_math.encode()).hexdigest(),
        original_COO_insertion_order_preserved=True,
        complete_index_rule='int32 iff max(n, complete_COO_entries) <= int32.max; otherwise int64',
        no_mode_or_column_or_endpoint_reduction=True,
        mathematical_acceptance_inferred=False)
    return after, provenance


def description():
    return source_contract()[1]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv in (['--describe'], ['--help'], ['-h']):
        print(json.dumps(description(), indent=2, allow_nan=False), flush=True)
        return 0
    if argv:
        raise ValueError('Use the original stdin protocol or --describe')
    source, provenance = source_contract()
    namespace = dict(__name__='__main__', __file__=str(Path(__file__).resolve()),
                     _storage_provenance=provenance)
    exec(compile(source, str(Path(__file__).resolve())+'::<original-complete-linear-solve>', 'exec'), namespace)
    return 0


if __name__ == '__main__':
    sys.exit(main())
