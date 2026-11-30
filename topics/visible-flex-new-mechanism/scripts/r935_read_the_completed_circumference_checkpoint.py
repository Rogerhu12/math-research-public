"""Read only the completed circumference run's summary from its Actions ZIP and keep its actual finite operations."""
import argparse,hashlib,io,json,os,tempfile,zipfile
from urllib import request,error
from pathlib import Path

PATH='.github/workflows/visible-r935-circumference-protected-material.yml'

def get(req):
    return request.urlopen(req,timeout=120)


def github(path):
    host='https://api.github.com/repos/'+os.environ['GITHUB_REPOSITORY']+'/'
    return request.Request(host+path,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],
                                              'Accept':'application/vnd.github+json'})


class Redirect(request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        # The short-lived artifact URL carries its own authorisation.
        return None


def download_url(path):
    try:
        r=request.build_opener(Redirect).open(github(path),timeout=120)
    except error.HTTPError as e:
        if e.code not in (301,302,303,307,308):raise
        loc=e.headers['Location'];e.close()
        if not loc.startswith('https://'):raise ValueError('invalid artifact redirect')
        return loc
    else:
        r.close();raise ValueError('missing Actions archive redirect')


class Archive(io.RawIOBase):
    def __init__(self,url):
        self.url=url;self.at=0;self.nread=0;self.local=None;self.blocks={}
        first=get(request.Request(url,headers={'Range':'bytes=0-0','Accept-Encoding':'identity'}))
        with first:
            if first.status==206:
                rg=first.headers['Content-Range']
                if not rg.startswith('bytes 0-0/'):raise ValueError('wrong initial byte range')
                self.length=int(rg.split('/')[-1])
            elif first.status==200:
                # Some storage endpoints do not implement byte ranges.
                import shutil
                self.local=tempfile.TemporaryFile();shutil.copyfileobj(first,self.local)
                self.length=self.local.tell();self.nread=self.length
            else:raise ValueError('unexpected archive response')
    def seekable(self):return True
    def readable(self):return True
    def tell(self):return self.at
    def seek(self,pos,whence=0):
        q=(0,self.at,self.length)[whence]+pos
        if q<0:raise ValueError('negative archive position')
        self.at=q;return q
    def read(self,n=-1):
        a=self.at;b=self.length if n<0 else min(a+n,self.length)
        if b<=a:return b''
        if self.local is not None:
            self.local.seek(a);v=self.local.read(b-a)
        else:
            if (a,b) not in self.blocks:
                hdr={'Range':'bytes=%d-%d'%(a,b-1),'Accept-Encoding':'identity'}
                with get(request.Request(self.url,headers=hdr)) as res:
                    if res.status!=206 or res.headers.get('Content-Range')!='bytes %d-%d/%d'%(a,b-1,self.length):
                        raise ValueError('incorrect source range')
                    block=res.read()
                if len(block)!=b-a:raise ValueError('incomplete source range')
                self.blocks[a,b]=block;self.nread+=len(block)
            v=self.blocks[a,b]
        self.at=b;return v


def receive(run,where):
    with get(github('actions/runs/%d'%run)) as r:meta=json.load(r)
    if meta['id']!=run or meta['status']!='completed' or meta['conclusion']!='success' or meta['path']!=PATH:
        raise ValueError('selected run is not the completed circumference-protected solver')
    name='r935-circumference-material-%d-%d'%(run,meta['run_attempt'])
    with get(github('actions/runs/%d/artifacts?per_page=100'%run)) as r:all_art=json.load(r)
    matches=[a for a in all_art['artifacts'] if a['name']==name and not a['expired']]
    if len(matches)!=1:raise ValueError('completed run has no unique material operand')
    art=matches[0];source=Archive(download_url('actions/artifacts/%d/zip'%art['id']))
    with zipfile.ZipFile(source) as z:
        names=[n for n in z.namelist() if n.split('/')[-1]=='summary.json']
        if len(names)!=1:raise ValueError('missing or ambiguous finite spatial summary')
        body=z.read(names[0])
    s=json.loads(body)
    print('accepted finite methods',[v['method'] for v in s['history']],flush=True)
    for level in s.get('stages',[]):
        print('parent verified grids',level['level'],[(a['eta'],a['location'],a['physical_at_worst'])
              for a in level['full_registered_grams']],flush=True)
        for geometry in level['full_geometry']:
            print('accepted whole-shell sample',level['level'],geometry['grid'],geometry['max_violation'],
                  geometry['max_seam'],geometry['unidentified_vertex_coincidences'],flush=True)
    for step in s.get('candidates',[]):
        if step.get('physical_passed') is not False:continue
        if 'geometry_error' in step:
            print('rejected physical evaluation',step['step'],step['geometry_error'],flush=True);continue
        for grid in step.get('geometry',[]):
            for phase in grid['phases']:
                print('rejected physical component',step['step'],phase['beta'] if 'beta' in phase else grid['phases'].index(phase),
                      'radius',phase['radius'],'curvature_times_radius',phase['curvature_radius_product'],
                      'signed_ball_witnesses',phase['both_ordered_balls'],'weld',phase['welded_six_peak'],
                      'coincident',phase['coincident_vertex_witness'],'grip',phase['grip'],
                      'diameter',phase['diameter'],'held',phase['antipodal_actual_PL_distance'],flush=True)
    out=dict(run=run,head=meta['head_sha'],artifact=art['id'],summary_sha256=hashlib.sha256(body).hexdigest(),
             downloaded_bytes=source.nread,archive_bytes=source.length,frozen=s['frozen'],
             frozen_sha256=s['frozen_sha256'],history=s['history'],status=s['status'])
    where.write_text(json.dumps(out,separators=(',',':'),allow_nan=False))
    print('parent',run,meta['head_sha'],art['id'],out['summary_sha256'],len(out['history']),
          'bytes transferred',source.nread,'total archive',source.length,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',type=int,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();receive(a.run,a.out)
