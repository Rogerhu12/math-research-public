# Six free marks with two scalar gluings at every exceptional prime

Let $E/\mathbf Q$ be non-CM with a sufficiently large actual exceptional prime $p$ and Cartan sign field $K$. Use the period and weight-eight normalization of [the odd scalar gluing](R2119-an-odd-scalar-gluing-with-even-binary-lattice-at-every-exceptional-prime.md) and [its first-term theorem](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md). We replace the three diagonal marks by six even marks, each with trivial stabilizer in the full permutation group of $E[2]\setminus\{0\}$. The small odd modulus $f$ is now squarefree with two prime factors.

**Theorem (proved).** There are $p^{1/2+o(1)}$ profiles with two choices of scalar gluing, indexed by $\tau=1,w$ in the table below. Let $W_\tau$ be the ratio, between the two conjugate signs of the $p$-graph, of the products of the six normalized evaluations in §2. Each nonzero ratio is in $K^\times$ with norm one and height $O(h(j(E))+\log p)$. With $r,s,t$ as in §1 put
$$
             b_\tau=\frac{t-s+\tau^2}{2f}\asymp\sqrt p .
$$
At every true pole, with $d=-v_q(j(E))/p$, the evaluations for $\tau=1$ are nonzero and $v_q(W_1-1)=b_1d$. Both choices have nonvanishing individual evaluations there. The depths $b_1$ are integral and $b_w$ half-integral by (2) and parity. Every depth value occurs on at most $p^{o(1)}$ profiles even allowing both choices. At a prime $q\nmid2fp$ split in $K$ where both geometric reductions are indecomposable, a nonzero valuation of a ratio forces complete splitting in $K\mathbf Q(E[2])$. Thus for this complete-splitting assertion the remaining issue is product reduction.

## 1. Reduced matrices with the short vector in the radical at $f$

Take
$$
\begin{array}{c|rrrr}
 p\bmod8&1&3&5&7\\\hline
 f&15&33&35&21\\
 w&4&10&6&8
\end{array}
$$
so $fp\equiv3\bmod4$, $(2/p)(-2/f)=-1$ with a Jacobi symbol in the second factor, and $w$ is even with $1<w<f/2$ and $w^2\equiv1\bmod f$. Write $n=fp$. Obtain reduced positive matrices
$$
         G_B=\begin{pmatrix}r&-s\\-s&t\end{pmatrix},\quad
         r=2fm,\quad 0<s<r/2,\quad f\mid s,\quad
         rt-s^2=n,\quad t\equiv-1\bmod f                              \tag{2}
$$
as follows. Take odd primitive ideal norms $m$ of discriminant $-fp$ with
$$
          \sqrt p/(100 f)<m\le\sqrt p/(50 f),\qquad
                         2m\equiv-p\bmod f .
$$
There are $p^{1/2+o(1)}$ distinct $m$. Indeed the argument of §1 of the odd scalar gluing works with the fundamental character $\chi=\chi_{-fp}$ and every character $\rho\bmod f$. In the twisted ideal convolution the two factors away from $2f$ are $\rho$ and $\rho\chi$. The second is $(\cdot/p)$ times a fixed-period function, so the same Burgess interval estimate applies. Every nonprincipal $\rho$ has zero mean on the coprime range, and the multipliers $\rho(e^2)$ in the primitive inversion are bounded by one. Orthogonality therefore gives the primitive count on the indicated progression by replacing the factor $1/2$ selecting a sign by $1/\varphi(f)$. Siegel and the divisor bound give the claimed number of distinct norms. For these $m$ all prime divisors split, hence $(m/p)=(m/f)$. By reciprocity and the table this gives
$$
                    (r/p)=(2f/p)(-2p/f)=-1 .
$$

Take a root of $-fp\bmod m$, divide it by $f$ modulo $m$ to obtain the residue of $h$, and choose $s=f h$ with $h$ odd, $0<h<m$, up to negating the root. Then $t=(p+fh^2)/(2m)$ is even by the congruence modulo four and has the indicated residue modulo $f$. We have $\sqrt p/50<r\le\sqrt p/25$ and $t\asymp\sqrt p$ with absolute constants. The shortest vector is unique up to sign. Discard $s<p^{1/3}$, costing $O(p^{1/3+o(1)})$ choices since $r\mid n+s^2$. Take one profile per $r$.

Put the binary form into the shape of the scalar gluing by lifting a primitive radical column modulo $n$. At $f$ take $(1,0)^t$ and at $p$ take $(s,r)^t$. Lift this column to the second column of $S\in\mathrm{SL}_2(\mathbf Z)$. Thus
$$
          M=S^tG_B S=\begin{pmatrix}a&nb\\nb&nc'\end{pmatrix},
                   \qquad ac'-nb^2=1 .
$$
In the adjugate $B=\operatorname{adj}(M)$ use the basis $v_1,v_2$ giving (2), and denote their second coordinates by $y_1,y_2$. Since $B[v]\equiv a y^2\bmod n$, one has
$$
             f\mid y_1,\quad (y_2,f)=1,\qquad
             c'\equiv-y_2^2\bmod f,\qquad (c'/p)=-1 .
$$
Choose a trace-zero rotation $u$ with $u^2=c'\bmod p$. Use the two maps $U_\pm$ on $E[n]$ given at $p$ by $\pm u$, and at $f$ by the same scalar
$$
                     \lambda_\tau=-y_2/\tau\bmod f,\qquad
                               \tau\in\{1,w\}.
$$
Use the same $u$ for both choices. The isotropy conditions $c'+\det U_\pm\equiv0\bmod n$ follow from the displayed congruences. The construction of the two principal polarizations with pullback $\operatorname{diag}(M,n)$ is then exactly the odd scalar gluing, with the small-level calculation applied at both primes of $f$.

Two multiplicities will be useful. A fixed difference $J_0=t-s$ has multiplicity $p^{o(1)}$ by
$$
                     n+J_0^2=(s+J_0)(r-s+J_0).
$$
This proves the depth multiplicity. Also a fixed $N_0=r+4t-4s$ has multiplicity $p^{o(1)}$. This is the primitive norm $B[v_1+2v_2]$. On completing the vector to an integral basis, the mixed term modulo $N_0$ is a root of $-n\bmod N_0$, and the determinant fixes the other entry. There are at most $O(2^{\omega(N_0)})$ roots since $n$ is odd squarefree. Equivalent matrices have the same minimum $r$ and we used just one per $r$.

## 2. The six marks and the two phases

Use the original character lattice $(v,z)$ with $y(v)+\lambda_\tau z=0\bmod f$ and the basis
$$
       e_0=(0,f),\qquad e_1=(v_1,0),\qquad e_2=(v_2,z_\tau),
                  \qquad z_1=1-f,\quad z_w=w .
$$
In this display a zero in the binary place denotes the zero vector. Put $v=yv_1+xv_2$, $l(v)=y y_1+x y_2$, $z=fk+z_\tau x$. The period formulas of the odd gluing are
$$
 \begin{split}
      G[k,y,x]&=(r y^2-2sxy+t x^2+z^2)/f,\\
      C_\pm[k,y,x]&\equiv
        \{\alpha(a l(v)^2+z^2)\pm2l(v)z\}/(f\gamma)\pmod p ,
 \end{split}                                                        \tag{3}
$$
where $\alpha=u_{11}$ and $\gamma=u_{21}\ne0$ in the Tate basis. They follow by the same change of coordinates, since $f$ is prime to $p$ and only its scalar graph was removed. Both $G$ and $P=pG^{-1}$ modulo two are the block sum of $1$ and the alternating plane with off-diagonal entries one. This uses that $z_\tau$ is even.

Let $w_0=e_0$ and $e=e_2$ in the multiplicity space of the intermediate elliptic cube modulo two. Translate the canonical odd refinement by each
$$
            b\otimes w_0+d'\otimes e,\qquad
            b,d'\in E[2]\setminus\{0\},\quad b\ne d'.
$$
In a dot-product basis $w_0$ becomes $(1,1,1)$ and $e$ has weight two. Thus each label has two repeated equal nonzero entries and a different nonzero entry. It is even and has trivial stabilizer under simultaneous permutations of the three nonzero binary labels. The set is Galois-invariant over $K$ and the signs of the quotient are exchanged over $\mathbf Q$. Form $W_\tau$ from these six marks as in the first-term theorem for the odd gluing, with the common graph pullback volume normalization. The same comparison gives the ratio of the products of sixteenth powers of theta constants. The norm-one and individual height arguments there apply unchanged, since square completion in the reduced basis gives uniform Gaussian bounds and $f$ ranges over a fixed finite set. The finite-pole leading units for all individual terms are also verified below.

Write a characteristic as $[\alpha',\beta']$ in the displayed basis. The six marks are the following three pairs, with $j=0,1$:
$$
\begin{array}{c|cc}
     &\alpha'&\beta'\\ \hline
 A&0&j e_0+e_2\\
 B&e_0+e_1&j e_2\\
 C&e_1&j(e_0+e_2).
\end{array}                                                        \tag{4}
$$
Indeed the canonical odd mark is $[e_0,e_0]$. Angular translation by a multiplicity vector toggles the lower vector by itself and complementary translation toggles the upper vector by $P$ times it. Here $P e_2=e_1\bmod2$ and $P e_0=e_0\bmod2$. Listing the six ordered bases $(b,d')$ yields (4).

The corresponding sums have coordinates $(k,y,x)\in\mathbf Z^3+\alpha'/2$, with sign $(-1)^{\beta'\cdot(k,y,x)}$. In (4) the exponent is integral. Apart from the sign the summands are
$$
            T^{G[k,y,x]/2}\,\zeta_p^{\,C_\pm[k,y,x]/2},
                  \qquad T=Q^{1/p},                                \tag{5}
$$
with compatible fractional powers and the phases in $\mathbf F_p$. As before one takes integral period corrections divisible by eight. The reflection $k\mapsto-k$ on the entire slice $x=0$ identifies its two series exactly, since there $z=fk$. For the pair $B$ the two sums differ by $(-1)^x$, so their product is the square of the even-$x$ part minus the square of the odd-$x$ part.

## 3. The first distinguished slice

The shortest binary slots at $x=0$ are $y=0$ for $A$ and $y=\pm1/2$ for $B,C$. At $x=1$ the least binary costs are $t$ for $A$ at $y=0$ and $t-s+r/4$ for $B,C$ at $y=1/2$. Opposite slots for $x=-1$ give equal summands. In $B,C$ every other slot at $x=1$ has additional cost at least $\min(2s,2(r-s))$, and at $|x|\ge2$ the cost is at least $4n/r$ by square completion. Subleading binary slots at $x=0$ have additional cost at least $r$. These bounds and the square in pair $B$ imply that, relative to the leading terms, only pair $C$ at $(x,y)=\pm(1,1/2)$ contributes at depth $b_\tau$ up to a further gap $\gg p^{1/3}$. Here we allow every vertical $k$ in each of the displayed binary slots. In particular the first possible $A$ depth is at least $t/(2f)$, which exceeds $b_\tau$ by $(s-\tau^2)/(2f)$. The bounded vertical exponents at leading slots do not affect these gap assertions.

Write
$$
           Y=\zeta_p^{\,y_1/(2\gamma)},\qquad
           Z=\zeta_p^{\,(2y_2+y_1)/(2f\gamma)} .
$$
Both roots are primitive since $0<r,N_0<p$ for large $p$ and $a y_1^2\equiv r$, $a(2y_2+y_1)^2\equiv N_0\bmod p$.

At a true pole the leading coefficients of $A$ and $C$ are respectively one and twice a unit, by taking $k=0$ in the leading slots. For $B$ the two vertical choices $k=\pm1/2$ give, up to a common unit, $2(Y^{1/2}+Y^{-1/2})$, with powers modulo $p$. This is a unit since the root has odd order $p$ and the residue characteristic exceeds $p$. For $\tau=1$ the least vertical choice at $(x,y)=(1,1/2)$ is $k=1$, $z=1$. Its sign in both $C$ marks is positive. Dividing by the head of $C$ and using $a(y_2+y_1/2)^2-a y_1^2/4\equiv t-s\bmod p$ gives
$$
             W_1=1+32\,\zeta_p^{\alpha b_1/\gamma}
                    (Z-Z^{-1})T^{b_1}\pmod{v_q>b_1 d}.               \tag{6}
$$
The leading series on $x=0$ cancel identically before taking the correction. The coefficient in (6) is a unit. The same head check proves nonvanishing for both choices at the pole.

Finally at a prime as in the last assertion of the theorem, the sign is trivial on the decomposition group. A nonunit requires a vanishing marked theta constant in at least one reduction by the individual evaluation formula. On an indecomposable geometric principally polarized threefold there is at most one vanishing even characteristic. The decomposition group therefore fixes that mark. Its stabilizer on the elliptic binary labels is trivial, proving complete splitting.
