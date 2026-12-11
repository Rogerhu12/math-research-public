# Byte-exact historical source shared with the original public workflow.
def _get_original(_caller):
    from pathlib import Path
    import runpy
    helper=Path(_caller).resolve().parents[0]/'restore_embedded_workflow.py'
    return runpy.run_path(str(helper))['recover'](_caller,*('53998cac331ac563c72a2b03e5f9e3f57a54e831', 'larger-6b811939-integral-balanced-whole-movie.yml', 78, 201, 10, 'aaae16e4201524618b74f4edbadbe06dd85582eaf0ce99a0baeca9f529f25bc9'))
exec(compile(_get_original(__file__),__file__,'exec'),globals())
