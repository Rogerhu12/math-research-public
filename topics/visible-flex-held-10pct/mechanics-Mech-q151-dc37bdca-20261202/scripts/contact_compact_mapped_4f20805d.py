"""Memory-mapped frozen trial tables with per-meridian checkpointing and complete-file verification."""
import copy
import fcntl
import json
import mmap
from pathlib import Path

import contact_dense_space_correction_4f20805d as model
import numpy as np
from q151_ritz import Grid,Ritz,HALF,forms


def discard_pages(array):
    pages=getattr(array,'_mmap',None)
    if pages is not None and hasattr(pages,'madvise'):
        pages.madvise(mmap.MADV_DONTNEED)


def cache_rows(folder,name,shape,identity,fill):
    folder=Path(folder)
    folder.mkdir(parents=True,exist_ok=True)
    path=folder/(name+'.npy')
    journal=folder/(name+'.json')
    with (folder/(name+'.lock')).open('a+b') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        if journal.exists():
            head=json.loads(journal.read_text())
            model.check(head['identity']==identity and head['shape']==list(shape),'Incompatible operator cache '+name)
        else:
            head=dict(identity=identity,shape=list(shape),finished=0)
            table=np.lib.format.open_memmap(path,mode='w+',dtype=np.float64,shape=shape)
            del table
            model.save(journal,head)
        if head['finished']<shape[0]:
            table=np.lib.format.open_memmap(path,mode='r+')
            for row in range(head['finished'],shape[0]):
                table[row]=fill(row)
                if (row+1)%2==0 or row+1==shape[0]:
                    table.flush()
                    discard_pages(table)
                    head['finished']=row+1
                    if row+1==shape[0]:
                        head['sha256']=model.sha(path)
                    model.save(journal,head)
            del table
        model.check(head['finished']==shape[0] and head['sha256']==model.sha(path),'Incomplete or changed operator cache '+name)
    return np.lib.format.open_memmap(path,mode='r')


def identity(old):
    return dict(natural=model.rawsha(old.grid.y0),
        enrichment=model.rawsha(np.concatenate([old.enrichment_coeff[k] for k in old.enrichment])),
        old_source=model.sha(model.HERE/'free_shell_4f20805d.py'),
        ritz_source=model.sha(model.HERE/'q151_ritz.py'))


class MappedLegacy:
    def __init__(self,harmonics,table):
        self.harmonics,self.table=harmonics,table
        self.size,self.shape,self.B,self.H=harmonics.size,harmonics.shape,harmonics.B,harmonics.H
        self.extra=[table[...,j].transpose(1,0,2,3) for j in range(table.shape[-1])]

    def apply(self,x):
        y=self.harmonics.apply(x[:self.size])
        for i in range(0,len(self.table),8):
            sl=slice(i,i+8)
            y[:,sl]+=(self.table[sl]@x[self.size:]).transpose(1,0,2,3)
            discard_pages(self.table)
        return y

    def adj(self,force):
        lower=self.harmonics.adj(force)
        higher=np.zeros(len(self.extra))
        for i in range(0,len(self.table),8):
            sl=slice(i,i+8)
            higher+=np.einsum('rjuck,jruc->k',self.table[sl,1:],force[:,sl],optimize=False)
            discard_pages(self.table)
        return np.r_[lower,higher]

    def position_adjoint(self,force):
        mer=np.einsum('ruc,um->rmc',force,self.H[0],optimize=True)
        lower=np.einsum('rmk,rmc->mkc',self.B[0],mer).ravel()
        higher=np.zeros(len(self.extra))
        for i in range(0,len(self.table),8):
            sl=slice(i,i+8)
            higher+=np.einsum('ruck,ruc->k',self.table[sl,0],force[sl],optimize=False)
            discard_pages(self.table)
        return np.r_[lower,higher]


def build_shell(a,old,sp):
    model.check(old.scale==1. and a.nt>=old.grid.nt and a.nt%old.grid.nt==0,
                'The common H150 angular lattice must contain every old angular node')
    sh=copy.copy(old)
    sh.grid=g=Grid(old.grid_dir,old.grid.nr,a.nt,ss=old.grid.ss)
    model.check(all(np.array_equal(getattr(old.grid,k),getattr(g,k)) for k in ('q','w','side','d','dq','dqq')),
                'The common shell must have the original signed meridians')
    sh.s=Ritz(g,old.K,old.M,'free','q151')
    sh.s.Cm,sh.s.Cb=sh.Cm,sh.Cb
    sh.weights=sh.s.weights
    sh.area=float(np.sum(sh.weights))
    sh.centroid=np.einsum('ruc,ru->c',g.y0[0],sh.weights)/sh.area
    sh.centered=g.y0[0]-sh.centroid
    sh._geom=sp.geometry
    factor=g.nt//old.grid.nt
    def build_row(i):
        chart='shoulder' if g.dq[i]<0 else 'cap'
        view=old.sample(chart,g.q[[i]],g.u,int(g.side[i]))
        out=np.stack([f[:,0] for f in view.basis.extra],axis=-1)
        for j,field in enumerate(old.basis.extra):
            out[:,::factor,:,j]=field[:,i]
        return out
    key=identity(old)|dict(angular=a.nt,radial=model.rawsha(g.q),sampler='frozen chart sample then restore exact embedded native F5 nodes')
    table=cache_rows(a.operator_cache,'legacy-native-'+str(a.nt),(len(g.q),6,g.nt,3,len(old.basis.extra)),key,build_row)
    sh.basis=MappedLegacy(sh.s.basis,table)
    sh.s.basis=sh.basis
    sh.size=old.size
    sh.position_adjoint=sh.position_row=sh.basis.position_adjoint
    sh.sample=lambda chart,q,u,side:old.sample(chart,q,u,side)
    _,_,_,rev_jac=forms(g.yr)
    rev_w=rev_jac*g.w[:,None]*(2*np.pi/g.nt)
    sh.registration_weights=rev_w/rev_w.sum()
    sh.registration_template=g.yr[0]-np.einsum('ru,ruc->c',sh.registration_weights,g.yr[0])
    sh.rings=np.argsort(abs(g.d-HALF))[:2]
    model.native_geometry(sh)
    er=np.stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)),axis=-1)
    sh.natural_observables=np.array([np.sum(g.y0[0,sh.rings]*er*(2*trig(2*g.u)/(len(g.u)*len(sh.rings)))[None,:,None]) for trig in (np.cos,np.sin)])
    sh.natural_C=float(sh.natural_observables[0])
    return sh
