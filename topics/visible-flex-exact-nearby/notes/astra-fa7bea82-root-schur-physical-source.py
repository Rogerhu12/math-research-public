"""Receive complete physical sources after the actual low-head elimination."""
from fractions import Fraction as F
from math import isqrt
import json
def sqr_up(x,bits=160):
    n=x.numerator<<(2*bits);d=x.denominator
    r=isqrt(n//d)
    if r*r*d<n:r+=1
    return F(r,1<<bits)
def up(x,places=12):
    z=(x.numerator*10**places+x.denominator-1)//x.denominator
    t=str(z).zfill(places+1);return t[:-places]+'.'+t[-places:]
h=F('1.180704');m=F('.495698957');c=F('1.335')
epsilon=h*c/388
density=F('.73524954')/F(1,1)
d_up=sqr_up(F(1)/F('.983'))
density*=d_up
low=F('.876');means=F('2.207859')
row=sqr_up((m*h)**2+(1+m*epsilon)**2)
combined=row*density
inputs={
 'all97':('.649944','.477871','.495582'),
 'only99':('.648597','.476880','.494554'),
 'off99':('.041838','.030761','.031902'),
 'from106':('.014499','.010660','.011055'),
 'from170':('.006272','.004612','.004782')}
out={'same_density_schur_norm':up(row),'raw_schur_factor':up(combined),'raw_low_factor':up(low),'positive_graph':{}}
for key,(raw,high,mean) in inputs.items():
    raw,high,mean=map(F,(raw,high,mean))
    out['positive_graph'][key]={'high':up(min(combined*raw,high+m*low*raw)),'low':up(low*raw),'each_transformed_mean':up(mean+means*low*raw)}
raw,high,mean=map(F,('.006478691','.001936950','.000610219'))
out['changed_root']={'high':up(min(combined*raw,high+m*low*raw)),'low':up(low*raw),'each_transformed_mean':up(mean+means*low*raw)}
assert row<F('1.162') and combined<F('.862')
assert F(out['positive_graph']['off99']['high'])<F('.0361')
assert F(out['changed_root']['high'])<F('.00476')
print(json.dumps(out,sort_keys=True,separators=(',',':')))
