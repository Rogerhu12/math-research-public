# Two parameters or fewer for a direction at every Frobenius-fixed marking on the deep cubic shells

Let $J\in\mathbf Q_2$ satisfy $k=v_2(J)>12$ and $3\mid k$. Take any rational nonsplit-normalizer marking at an odd prime $p>67$ above $J$, and any split binary Steinberg quotient with integral cocharacter coordinates as in [the fine annuli](R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking.md), §1. Fix the residual marking $e$ on $C:y^2+y=x^3$ in the canonical good model below. It is Frobenius-fixed. In the fine parameter $z=-x/y$ denote the projected slope and first positive Laurent unit coefficient by $M,A$ at the chosen coefficient place, and write $v(2)=1$.

**Theorem.** If $\min(v(M),v(A))<1$, the condition that the trace-zero binary logarithm lie on a fixed line over the coefficient completion gives at most **two** values of $J$ across these shells at this marking. It gives at most **one** if $v(A)<v(M)$ or if $v(A)=v(M)$ and $A/M$ does not reduce to one. This includes zero logarithms in the direction test.

Whenever $v(A)<1$, any allowed line of slope $d$ in the basis $\pi,\pi^2$, $\pi^3=2$, must have finite slope and satisfy
$$
                               v(d-2)\ge 2-v(A).                    \tag{1}
$$
The slope means the second coordinate divided by the first. The bound is per prescribed direction and marking, with no restriction to the two distinguished markings.

## 1. The deep parameter

The equation
$$
                   J=s(s-24)^3/(s-27)
$$
has a unique root of valuation $k-9$. Indeed insert $s=2^{k-9}w$ and divide by $2^k$. The resulting equation on units has simple reduction at $w=1$. Since the valuation is a multiple of three and cubing is an automorphism on the dyadic units, write
$$
                             s=a^3,\qquad a=4D,\quad D\in\mathbf Z_2 .
$$
The model $y^2+a xy+y=x^3$ has invariant $J$ and good reduction $C$. At these valuations there are no extra characteristic-zero automorphisms. Thus the original curve over $\mathbf Q_2$ differs at most by quadratic twisting, which changes neither the projective markings nor the binary lines. Prime-to-two specialization is an isomorphism of the label sets and identifies the rational markings with Frobenius-fixed ones in the special fiber. For fixed $e$ the parameter $D$ therefore specifies the original marked vertex.

The binary root satisfies $z^3-az+2=0$, Eisenstein at two. Let $L=\mathbf Q_2(\pi)$, $\pi^3=2$, and put $z=-\pi y$. Then
$$
                       y^3-2\pi D y=1,\qquad y\equiv1\bmod\pi.      \tag{2}
$$
There is a unique such solution in $\mathcal O_L\langle D\rangle$ by Hensel lifting. The cubic has just this one embedded root in $L$ since $L$ contains no primitive third root of unity and the three residue roots for $y$ are distinct. The basis $\pi,\pi^2$ spans the trace-zero plane.

## 2. The first variation with full precision two

Use the lift on the fine annulus over $\mathbf Q_2$ and work first in individual integral torus coordinates. Write
$$
      W(z)=c z^M F(z),\qquad
      F(z)=1+\sum_{j\ge1}a_j z^j+\sum_{j\ge1}b_j(2/z)^j,\qquad A=a_1 .
$$
The fine lift is rational by the Frobenius condition on $e$ and the constant period lattice, as in [the inert calculation](R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md), §2. Let $C(D)$ denote the $\pi,\pi^2$ coordinates of $2\log W(-\pi y)$, dropping the rational slot. These are the trace-zero logarithm coordinates with a common factor two. Period corrections are rational in the local field variable and the binary sum is zero.

The following congruences are coefficientwise, including as restricted power series.
$$
 \begin{split}
             C(0)&\equiv (c_2,\,2c_2)\pmod4,\\
       \frac{C(D)-C(0)}4&\equiv
                        (M D,\,M D^2+A D)\pmod2,                  \tag{3}
 \end{split}
$$
where $c_j$ is the coefficient of $z^j$ in $zF'/F$ and $c_2\equiv A\bmod2$. We give details for both congruences.

The binary involution sends $z$ to $-2/z$ since the coarse three-line coordinate is $-z^3$, on which it acts by $u\mapsto-8/u$, and the special three-line and marking are Frobenius-fixed. The rational lift ensures the cube-root choice. Hence $F(z)F(-2/z)$ is constant by the minus sign on the abelian quotient. Consequently the logarithm of $F$ up to a constant is
$$
                 \sum_{j\ge1}\frac{c_j}{j}\bigl(z^j-(-2/z)^j\bigr).
$$
The positive coefficients are integral, $c_1\equiv A\bmod2$, and $c_2\equiv A\bmod2$. We also need $c_4\equiv c_2\bmod4$ and $c_8\equiv c_4\bmod4$. To justify these for a two-sided Laurent unit, first split off the positive unit factor over $\mathbf Z_2$. Indeed in the formal node ring
$\mathbf Z_2[[X,Y]]/(XY-2)$ every unit with constant residue one is a product of a constant unit and factors $1-u_jX^j$, $1-v_jY^j$ with $u_j,v_j\in\mathbf Z_2$. One proof is successive approximation in $(X,Y)$. In each degree reduce every mixed monomial by $XY=2$, then correct the pure terms or constant by a factor in that degree. Factors with the same positive powers can be collected into a single series in $X$, and those with negative powers into a series in $Y$. This converges in the complete ring and on each closed interior annulus. Factoring the resulting positive unit inductively by degree gives the stated positive factors. Hence
$$
                           c_j=-\sum_{d\mid j} d\,u_d^{j/d}.
$$
The congruences follow at indices $1,2,4,8$ by the integer power congruences. In particular the mixed terms in $F$ do not require any unsupported divisibility assumption.

At $z=-\pi$ the $M$ term has no trace-zero coordinates. The only possible terms of $2\log F$ contributing modulo four are $j=1,2,4,8$ by $v_2(2\pi^j/j)=1+j/3-v_2(j)$, with $j=3$ already of valuation two. Their respective coordinate pairs before multiplication by $c_j$ are
$$
                        (2,2),\quad(2,1),\quad(1,2),\quad(0,1)
                                                  \pmod4 .
$$
The first congruence of (3) follows by addition.

For the variation put $r=y-1$. Equation (2) gives $r=2\pi D/3+O(\pi^8)$ in the restricted series ring. Then
$$
                     2\log y\equiv 2r-r^2
                         \equiv 4\pi D+4\pi^2D^2 \pmod8 .
$$
Also $F(-\pi y)/F(-\pi)-1\equiv -A\pi r\bmod\pi^6$, since the terms with $j\ge2$ and the negative terms have variation of order at least $\pi^2r$, and $F(-\pi)\equiv1\bmod\pi$. The difference has valuation at least $5/3$. Its doubled logarithm modulo eight is therefore $-2A\pi r\equiv4A\pi^2D$. This proves the second congruence in (3). Both statements now project linearly to the coefficient lattice.

## 3. Directions and counting

Write $\mu=\min(v(M),v(A))<1$ and take $b$ of valuation $\mu$. The variations in (3) are integral after division by $4b$ and reduce to
$$
                              (\alpha D,\,\alpha D^2+\beta D),
                      \quad \alpha=\overline{M/b},\
                            \beta=\overline{A/b}.
$$
If $\alpha\ne0$ the two coordinate polynomials are linearly independent. Thus any determinant with a primitive vector of the prescribed line has a nonconstant reduction of degree at most two after subtracting its constant and scaling. If the scaled constant is not integral there are no roots. Otherwise Strassmann gives the two-root bound.

If $v(A)<1$, (3) implies that $C_1(D)$ has valuation $v(A)$ and $C_2(D)-2C_1(D)$ has valuation at least two. This proves (1) and forces the primitive direction to reduce to the horizontal line. In particular, when $\beta\ne0$ the reduced determinant of the variation is a unit multiple of $\alpha D^2+\beta D$. Its derivative is a unit at every integral argument, so there is at most one root per parity class by divided differences. When $\alpha\ne\beta$ these two parity values differ modulo the maximal ideal, so only one parity class can contribute. This proves all the assertions, including $\alpha=0$.
