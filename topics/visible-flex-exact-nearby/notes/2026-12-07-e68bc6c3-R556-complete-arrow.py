"""Directed perturbation of both R500 material arrows on the R556 field."""
from decimal import Decimal as D,localcontext,ROUND_CEILING
import json

def price():
    with localcontext() as c:
        c.prec=64;c.rounding=ROUND_CEILING
        def root(v):return v.sqrt().next_plus()
        def up(v):return str((v*10**12).to_integral_value(rounding=ROUND_CEILING)/10**12)
        P,b,W,J,w,u=map(D,['3.64','.386','.630','.990','1.723','1.01'])
        dp,db,dw,du,dj,dk,df=map(D,['6.7e-7','.0000322','.0000052','1.4e-8','4.41e-10','.000003585','.000600002'])
        G=P/(J*b);dG=dp/(J*b)+G*(db/b+dj*(1+db/b))
        dH=P*df/(W*b)
        dUX=du*D('8.154')/b+u*db/b+u*D('8.154')*db/b**2
        dyz=6*(w*D('2.2e-10')+dw+2*db)
        result=[]
        for side,x in enumerate([('1.471','.464','.000021385','.000079433','20.5006','8.129'),('3.661','.198','.001521384','.004400856','2.2586','9.865')]):
            inv,act,r,log,mu,e=map(D,x);ll=D('.781');collar=D('.000140001')
            invNew=inv*(1+D('.502')*r)+2*root(collar/mu)
            diag=ll*(du+2*dk*G+3*dH+dUX)+2*D('.347')*dG
            xz=12*dk*inv+16*(dw+db)*act+45*df*invNew
            cost=diag+xz+ll*dyz+log+31*collar
            result.append(dict(side=side,reciprocal=up(invNew),squaredExponentIncrease=up(cost),gain=up(((e+cost)/2).exp().next_plus())))
        return result

if __name__=='__main__':print(json.dumps(price()))
