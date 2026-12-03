"""Plot the measured compliant-hand outer skin and its material-ring deformation at 270 degrees."""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np


def draw(path, u, actual, reference, centers, radius, inward, touching, fit, fingers):
    degrees=np.rad2deg(u)
    coeff=np.asarray(fit['coefficients_mm'])
    base=np.full_like(u,coeff[0])
    for m in range(1,(len(coeff)+1)//2):
        base+=coeff[2*m-1]*np.cos(m*u)+coeff[2*m]*np.sin(m*u)
    def closed(values):return np.r_[values,values[:1]]
    angle=np.r_[degrees,360.]
    navy='#244c67';dark='#27332f';orange='#bf6133';soft='#d9aa69'
    fig=plt.figure(figsize=(11.2,5.3),layout='constrained')
    grid=fig.add_gridspec(2,2,width_ratios=(1,1.2))
    left=fig.add_subplot(grid[:,0]);ax=fig.add_subplot(grid[0,1]);bottom=fig.add_subplot(grid[1,1],sharex=ax)
    left.plot(closed(reference[:,0]),closed(reference[:,1]),'--',c='#706d62',lw=1.5,label='Fitted phase family')
    left.plot(closed(actual[:,0]),closed(actual[:,1]),c=navy,lw=2,label='Loaded outer skin')
    for i,c in enumerate(centers):
        left.add_patch(Circle(c[:2],radius,facecolor=soft,edgecolor='#946a31',alpha=.47,
                               label='Finger sphere in projection' if i==0 else None))
    point=np.asarray([f['current_skin_body_mm'][:2] for f in fingers])
    left.scatter(point[:,0],point[:,1],c=orange,s=23,zorder=4,label='Peak pad pressure')
    widths=np.ptp(np.vstack((actual[:,:2],reference[:,:2],centers[:,:2]-radius,centers[:,:2]+radius)),axis=0)
    lim=max(widths)*.55
    left.set(xlim=(-lim,lim),ylim=(-lim,lim),aspect='equal',xlabel='Body x (mm)',ylabel='Body y (mm)',title='Waist cross-section')
    left.legend(fontsize=8,loc='lower left',framealpha=.93)
    for axis in (ax,bottom):
        axis.axhline(0,color='#aaa79c',lw=.7)
        axis.fill_between(angle,0,1,where=closed(np.any(touching,axis=1)),color=soft,alpha=.4,step='mid',
                           transform=axis.get_xaxis_transform(),label='Active pad arc')
        axis.set_xlim(0,360);axis.set_xticks([0,90,180,270,360]);axis.grid(axis='y',alpha=.17)
    ax.plot(angle,closed(inward),c=navy,lw=1.8,label='Phase-family offset')
    ax.plot(angle,closed(base),'--',c=dark,lw=1.4,label='Mean and harmonics 1–2')
    ax.set(ylabel='Inward offset (mm)',title='Normal displacement around the same material ring')
    ax.legend(loc='best',fontsize=8,ncols=2,framealpha=.9);ax.tick_params(labelbottom=False)
    bottom.plot(angle,closed(inward-base),c=orange,lw=1.8)
    for f in fingers:
        up=float(f['peak_material']['u'])
        bp=coeff[0]+sum(coeff[2*m-1]*np.cos(m*up)+coeff[2*m]*np.sin(m*up) for m in range(1,(len(coeff)+1)//2))
        bottom.scatter([np.rad2deg(up)%360],[f['inward_from_fitted_family_mm']-bp],c=orange,s=25,zorder=3)
    bottom.set(xlabel='Material angle (degrees)',ylabel='Residual inward (mm)',title='Residual after the contact-excluded low-harmonic fit')
    fig.suptitle('H150, 0.8 mm wall  ·  compliant fingers, free lower pole  ·  270°',fontsize=13,fontweight='semibold')
    fig.savefig(Path(path),dpi=175,facecolor='white',metadata={'Title':'Measured q151 compliant-finger material ring'})
    plt.close(fig)
