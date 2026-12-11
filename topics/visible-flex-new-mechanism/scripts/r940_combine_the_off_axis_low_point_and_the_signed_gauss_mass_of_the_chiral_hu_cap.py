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
