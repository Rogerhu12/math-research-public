# At most four parameters for a direction in the totally ramified cubic disc at the Frobenius marking

Use the $e_\infty$ annulus and notation of [the common slope calculation](R2119-a-common-slope-for-the-ramification-orbit-and-the-second-quadratic-cm-lift.md). Here $e_\infty$ denotes the nonsplit involution given by Frobenius $\Pi_F$ on the good special fiber at two. Put
$$
               H=h/2,\qquad A=A_\infty,\qquad
                  \mu=\min(v_2(H),v_2(A)),\qquad v_2(2)=1 .
$$
Take a rational marked vertex reducing to the geometric special class of $e_\infty$ and suppose its three binary subgroups form a totally ramified cubic field over $\mathbf Q_2$. We use the unique embedding of this cubic field into $L=\mathbf Q_2(\pi)$, $\pi^3=2$. Indeed a totally ramified cubic here is tame, and a uniformizer can be multiplied by the cube root of a unit to make its cube two. The field $L$ has no nontrivial cube root of unity. Its trace-zero plane has basis $\pi,\pi^2$.

**Theorem.** Fix any line in this plane after extension of scalars to the dyadic coefficient field. If $\mu<1$, there are at most **four** marked vertex parameters in this disc for which the logarithm of the binary point $B$ belongs to the line, counting also zero logarithms. If $v_2(H+A)=\mu$ there are at most **two**, at most one of each parity in the coordinate below. In particular this two-parameter bound holds at the exceptional induced residual system whenever $h\notin4R$.

This is a test for a fixed direction, such as the direction of a nonzero comparison logarithm when the standard multiplicity is one. It places no bound on the number of comparison fields.

## 1. A coarse vertex coordinate

On the good deformation disc use the parameter $a$ of $y^2+a xy+y=x^3$ with the first of the two Frobenius-fixed special three-lines. The other one gives a parameter $a'$ up to the unit normalization of the good coordinates. Use the fine binary parameters $z,z'$ of the common slope calculation so that
$$
              a=z^2+2/z,\qquad a'=(z')^2+2/z',\qquad U=zz'
$$
after the harmless cube-root choices. The coarse binary parameter satisfies $U^3=uu'$ independently of those choices. It extends over the integral formal binary model. Here $z'$ is $z$ times an integral formal unit by the change of good coordinates, and the cube root used to fix $U$ lifts uniquely with its prescribed reduction. The fine map to the base is finite free of rank three by $z^3-az+2=0$.

Let $U_i$ be the three binary values. Their elementary symmetric functions are integral on this base by the finite free algebra, and invariant under the order-two stabilizer interchanging the two three-lines. Their product is four, since its cube is $8^2$ and the product is rational over the ground disc. Write $b=\sum_{i<j} U_iU_j$. Modulo two the three $z$ values are zero and the double root $\sqrt a$. At the double root the corresponding $z'$ squares to $a'$ since it differs by a unit factor. Thus $\sum U_i$ is divisible by two and $b$ reduces to $aa'$ up to a fixed unit. The residual change $a\mapsto a'$ has order one at zero since it is an automorphism of the good deformation disc preserving the special point. Consequently $b$ has residual order two.

Over a sufficiently large unramified base ring $\mathcal O$, the invariant ring on the vertex is $\mathcal O[[b]]$. Indeed Weierstrass division gives degree two over this regular subring. The stabilizer acts nontrivially on the vertex, since a generic deformation has no projective automorphism, and integrality then gives the equality by normality. The parameter $b$ descends since the markings and the two distinguished three-lines descend on the special fiber. Hence
$$
             \prod_i(X-U_i)=X^3-2P(b)X^2+bX-4,\qquad
                           P\in\mathbf Z_2[[b]] .                  \tag{1}
$$
The CM values $2,2\pm\sqrt2$ give $P(10)=3$, so $P(0)$ is odd.

The three conjugate $U_i$ have valuation $2/3$ by their product, so $b\in4\mathbf Z_2$. Set $b=4Q$ and $U=\pi^2 y$. The embedded root in $L$ is the unique one satisfying
$$
                y^3-P(4Q)\pi y^2+Q\pi^2 y-1=0,\qquad y=1\bmod\pi.
                                                                    \tag{2}
$$
The solution is a restricted power series in $Q$ by Hensel lifting in $\mathcal O_L\langle Q\rangle$. In particular this is a single analytic choice over the entire closed unit disc.

## 2. The two nonconstant coordinates

For elements over $L$ let the coordinate pair mean their coefficients on $\pi,\pi^2$, dropping the rational slot. This computes the trace-zero logarithm of the binary point. Rational constants in the lift or logarithmic period corrections contribute only to the rational slot, and the sum of the three $B$-images is zero. Use the positive coefficients $c_j$ of $UF_\infty'(U)/F_\infty(U)$, so $c_1\equiv A\bmod4$ as the mixed terms include a factor four. The inversion symmetry gives
$$
 \log W(U)= H\,(2\log y)
       +\sum_{j\ge1}\frac{c_j}{j}\bigl(U^j-(4/U)^j\bigr)
                    \quad\text{up to a rational constant}.         \tag{3}
$$
Indeed one can take the logarithm on any closed interior annulus after removing the monomial. All $c_j$ are integral and $c_2\equiv A\bmod2$ by expanding the positive part. The omitted mixed terms in that congruence have a factor four.

Here is the coordinate calculation modulo four as restricted power series. We compute the first row before multiplying by $H$, which can have negative valuation.
$$
 \begin{array}{c|cc}
 &\pi&\pi^2\\ \hline
 2\log y & 3+2Q^2&2+2Q+2Q^4\\
 U-4/U & 2Q&3+2Q\\
 (U^2-(4/U)^2)/2 &1&2+2Q^2\\
 (U^4-(4/U)^4)/4&0&1
 \end{array}                                                        \tag{4}
$$
For verification, (2) gives
$$
                y\equiv 1+\pi+(1+Q)\pi^2+Q\pi^3\bmod\pi^4 .
$$
Substitution with $4/U=\pi^4/y$ gives the three algebraic rows. For $z_0=y-1$ the only terms of $2\log y$ which survive modulo four are
$$
                     2z_0-z_0^2-z_0^4/2-z_0^8/4 .
$$
One can replace $z_0$ here by $\pi+(1+Q)\pi^2$ since the resulting multiplicative change of $y$ is one modulo two. This gives the first row. All other algebraic rows have valuation at least two since $2j/3-v_2(j)\ge2$ for $j=3$ and $j\ge5$.

## 3. Reduction of the direction equation

Let $C(Q)$ denote the two coordinates from (3). Choose a scalar $d$ of valuation $\mu<1$ and denote the residues of $H/d,A/d$ by $u,v$. At least one is nonzero. Equation (4) gives the following coefficientwise reductions.
$$
 \begin{aligned}
        C(0)/d&\longmapsto (u+v,0),\\
        (C(Q)-C(0))/(2d)&\longmapsto
        \bigl(vQ+uQ^2,\ (u+v)Q+vQ^2+uQ^4\bigr).                    \tag{5}
 \end{aligned}
$$
For the constant second coordinate use $c_4\equiv c_2\equiv A\bmod2$ by the logarithmic derivative expansion in integral coordinates. The errors of precision four in the algebraic rows vanish after division by $2d$ since $\mu<1$. The error of the first row is multiplied by $H$, which also gives positive valuation after this division.

Take a primitive vector $D$ on the prescribed line. If $u+v\ne0$, a solution requires the reduction of $D$ to be horizontal by the first line of (5). Then the determinant of the second line with $D$ has derivative a nonzero constant modulo the maximal ideal. There is at most one solution in each parity class of $Q$. The divided difference of this determinant between any two arguments of the same parity is a unit.

If $u+v=0$, both are the same nonzero scalar. The two nonconstant polynomials in the second line of (5) have degrees two and four, so their determinant with any primitive $D$ reduces to a nonconstant polynomial of degree at most four. A constant term from $C(0)/(2d)$ with nonintegral determinant would preclude all solutions. Otherwise Strassmann's theorem gives at most four roots. This proves the two assertions.

At the exceptional induced system $A\equiv h\bmod2$ by the common slope calculation. If $v_2(h)<2$ then $v_2(H)<1$ and $v_2(A)>v_2(H)$, so the two-root case applies.
