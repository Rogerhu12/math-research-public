"""Exact rational certificates for the true low point of the centrally opposite Hu cap."""
from fractions import Fraction as F

R,H,r=map(F,('1.06','.315','.27'))
mass=F('.216462564')
pi_lower=F('3.14159')


def square_gap(z,b2,terms=8):
    """Compare the Taylor lower angular integral to the proved signed mass."""
    assert terms%2==0 and 0<b2<R*R and 0<z<H
    det=R*R-b2
    C=[None,F(1),R/det]
    for m in range(2,2*terms):
        C.append(((2*m-1)*R*C[m]-(m-1)*C[m-1])/(m*det))
    total=F(0);coef=F(1)
    for k in range(1,terms+1):
        coef*=F(2*k-1,2*k)
        total+=(-1)**(k+1)*coef*(H-z)**(2*k)*C[2*k]
    assert total>0
    return (2*pi_lower*total)**2-mass**2*det


if __name__=='__main__':
    z=F('.062332')
    floor=square_gap(z,4*r*r-(r+z)**2)
    assert floor>F('0.00000028265')
    for height,cutoff,excess in (('.065','.443','.00010468'),('.070','.472','.00010709'),
                                  ('.080','.525','.00016473'),('.100','.614','.00009117')):
        assert square_gap(F(height),F(cutoff)**2)>F(excess)
    print('The minimum is above .062332. The four strict radial cutoffs passed.')


def rolling_circle_lower(z,b,n):
    """Downward ray support of the whole exterior ball, in integer area ticks."""
    from math import isqrt
    unit=10**9;S=10**18
    he,rb,rad=315000000,1060000000,270000000
    assert 0<=b<rb-rad
    total=0
    for i in range(1,n+1):
        u=n*n+i*i;v=n*n-i*i
        for sign in (-1,1):
            d=rb*u+sign*b*v;a=(rad-he+z)*u;rr=rad*u;A=d*d+a*a
            root=isqrt(A-rr*rr)
            root+=root*root<A-rr*rr
            lower=A-rr*a-d*root
            assert lower>0
            total+=4*n*lower*S//(u*A)
    return F(total,S)


if __name__=='__main__':
    assert 416377970**2<=4*270000000**2-(270000000+73845000)**2
    lower=rolling_circle_lower(73845000,416377970,16384)
    assert lower==F(216465771446372794,10**18) and lower>mass
    print('The complete exterior ball forces the actual minimum above .073845.')

    for z,b,expected in ((38950000,0,216468954608082664),(71000000,400000000,216583937552698040),
                         (114400000,600000000,216749401752858353),(145600000,700000000,216777433757476645),
                         (164500000,750000000,217000554096854396)):
        area=rolling_circle_lower(z,b,16384)
        assert area==F(expected,10**18) and area>mass
    print('The five full exterior-center lower bounds passed.')
