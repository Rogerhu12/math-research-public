"""Assemble original signed QP sources for consumers of byte-exact source text."""
import ast
from pathlib import Path
from textwrap import indent

def restore_qp(path):
    shared=Path(path).with_name('curvature_qp_formulas.py').read_text()
    blocks={n.name:''.join(shared.splitlines(True)[n.lineno:n.end_lineno])
            for n in ast.parse(shared).body if isinstance(n,ast.FunctionDef)}
    src=Path(path).read_text()
    lines=src.splitlines(True)
    edits=[]
    for n in ast.walk(ast.parse(src)):
        if isinstance(n,ast.Assign) and ast.unparse(n.targets[0])=='_qp_shared':
            edits.append((n.lineno-3,n.end_lineno,''))
        if not isinstance(n,ast.FunctionDef) or not isinstance(n.body[-1],ast.Return):
            continue
        v=n.body[-1].value
        if isinstance(v,ast.Call) and ast.unparse(v.func).startswith('_qp_shared.'):
            edits.append((n.body[0].lineno-1,n.end_lineno,
                          indent(blocks[v.func.attr],' '*n.col_offset)))
    for i,j,rep in sorted(edits,reverse=True):
        lines[i:j]=[rep]
    return ''.join(lines).encode()
