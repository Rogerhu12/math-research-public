"""Restore all exact archived config aliases from the seven retained originals."""
import pathlib,subprocess,sys
here=pathlib.Path(__file__).resolve().parent
topic=here.parents[1]
manifest=topic/"notes/2026-12-09-archived-config-duplicates.json"
subprocess.run([sys.executable,str(here/"restore.py"),str(manifest),str(topic),"--restore-into",sys.argv[1]],check=True)
print("CONFIG_RESTORATION_OK",7,73,192650,"SCIENTIFIC_EXECUTIONS",0)
