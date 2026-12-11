# Byte-exact historical source shared with the original public workflow.
def _get_original(_caller):
    from pathlib import Path
    import runpy
    helper=Path(_caller).resolve().parents[0]/'restore_embedded_workflow.py'
    return runpy.run_path(str(helper))['recover'](_caller,*('53998cac331ac563c72a2b03e5f9e3f57a54e831', 'larger-6b811939-three-reversing-lobes-and-two-parabolic-poles.yml', 48, 191, 10, '5fde9fbc2ac3e8f4ec2e6a3721f1a28f7647583551491f6f627294247e50a551'))
exec(compile(_get_original(__file__),__file__,'exec'),globals())
