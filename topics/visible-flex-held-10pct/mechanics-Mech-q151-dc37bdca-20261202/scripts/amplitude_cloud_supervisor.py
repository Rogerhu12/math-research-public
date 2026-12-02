"""Run frozen numerical code while publishing small recoverable progress receipts."""
import argparse,collections,json,os,queue,subprocess,sys,threading,time
from datetime import datetime,timezone
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--publisher',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--states',type=Path,required=True)
    for name in ('case','level','mode','label'):p.add_argument('--'+name,required=True)
    p.add_argument('--publish-seconds',type=float,default=180.)
    p.add_argument('command',nargs=argparse.REMAINDER)
    a=p.parse_args()
    cmd=a.command[1:] if a.command[:1]==['--'] else a.command
    if not cmd:raise ValueError('supply the numerical command after --')
    a.out.mkdir(parents=True,exist_ok=True);a.states.mkdir(parents=True,exist_ok=True)
    started=time.monotonic();last_publish=started
    tail=collections.deque(maxlen=16);events=queue.Queue()
    child=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                           text=True,bufsize=1)
    def read_output():
        for line in child.stdout:
            events.put(line)
        events.put(None)
    thread=threading.Thread(target=read_output,daemon=True);thread.start()
    eof=False;lines=0
    log=(a.out/'console.log').open('w')
    def progress():
        record=dict(run_id=os.environ.get('GITHUB_RUN_ID'),
            source_commit=os.environ.get('GITHUB_SHA'),case=a.case,level=a.level,
            mode=a.mode,label=a.label,at_utc=datetime.now(timezone.utc).isoformat(),
            elapsed_s=time.monotonic()-started,process_returncode=child.poll(),
            output_lines=lines,last_output=list(tail),status='progress only; not acceptance')
        path=a.out/'progress.json';tmp=path.with_suffix('.tmp')
        tmp.write_text(json.dumps(record,indent=2)+'\n');tmp.replace(path)
    try:
        while not eof or child.poll() is None:
            try:
                line=events.get(timeout=1.)
                if line is None:eof=True
                else:
                    lines+=1;log.write(line);log.flush();print(line,end='',flush=True)
                    tail.append(line.rstrip()[-1200:])
            except queue.Empty:
                pass
            if time.monotonic()-last_publish>=a.publish_seconds:
                progress()
                publish=[sys.executable,str(a.publisher),'--stage','progress',
                    '--case',a.case,'--level',a.level,'--mode',a.mode,
                    '--label',a.label,'--out',str(a.out),'--states',str(a.states)]
                result=subprocess.run(publish,check=False)
                if result.returncode==75:
                    child.terminate();child.wait()
                    raise SystemExit(75)
                if result.returncode:
                    print('Progress publication failed; next scheduled attempt will retry.',flush=True)
                last_publish=time.monotonic()
        code=child.wait();progress()
    finally:
        log.close()
    raise SystemExit(code)

if __name__=='__main__':
    main()
