# Invariance of the zero-digit determinant over a supersingular residue disk

Let $p>37$ and use a good short supersingular equation over $\mathbf Z_p$,
$$
                   y^2=x^3+A x+B,\qquad dz=dx/(2y).
$$
Use the notation $q=p^2$, $e=q-1$ and
$$
 X(z)=z^{-2}+\sum_{r\ge4}(r-1)G_r z^{r-2},\qquad
 D_a=\frac{(a-1)G_a+G_{pa}}{pa}-\frac{G_{e+a}}{e+a}
$$
of [the two exact zero-digit coordinates](R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope.md). Odd $G_r$ and $G_2$ are zero. Bars or congruences denote reduction modulo $p$ when the expression in question is integral. Let $a,b$ be even with $a+b=p+1$, $4\le a,b\le p-3$.

**Theorem (proved).** The residual determinant
$$
                         G_bD_a-G_aD_b\pmod p                          \tag{1}
$$
is independent of the lift of the same short equation over $\mathbf F_p$. More precisely, consider the deformation
$$
   A(t)=A+6pBt,\qquad B(t)=B-\tfrac43p A^2 t,\qquad
   \partial=6B\partial_A-\tfrac43A^2\partial_B .
$$
Then (1) is the following identity of polynomials over $\mathbf F_p$:
$$
  (G_bD_a-G_aD_b)(t)=(G_bD_a-G_aD_b)(0)
                   +\left(G_a\frac{\partial G_b}{b}
                         -G_b\frac{\partial G_a}{a}\right)(t-t^p).    \tag{2}
$$
All coefficients on the right are evaluated at the original equation and reduced. In particular the formal derivative need not describe the change in values between $\mathbf F_p$-rational parameters. This gives invariance, with no claim that the constant in (2) vanishes.

## 1. The derivative and the lifting parameter

We use the following identities over characteristic zero:
$$
   \partial G_r=\frac r2\left((r+3)G_{r+2}-
                         \sum_{i+j=r+2}G_iG_j\right),\qquad
   \partial\zeta=-\zeta X-\tfrac12 X'-Az/3,\qquad \zeta'=-X .        \tag{3}
$$
For example first check
$\partial X=\zeta X'+2X^2+4A/3$
by substituting this candidate in the variation of $(X')^2=4(X^3+AX+B)$. The first-order homogeneous difference is a constant multiple of $X'$ and thus zero by parity. Integration gives the zeta formula, and the coefficient of $z^{r-1}$ gives the first formula by symmetrizing the convolution. All the sums use ordered pairs.

Write $f=x^3+Ax+B$, $h=(p-1)/2$, $\mathcal H=[x^{p-1}] f^h$ and $\beta=[x^{p-2}]f^h\bmod p$. One has
$$
                    \partial\mathcal H\equiv\beta\ne0.                 \tag{4}
$$
Indeed with $Q=-2x^2-4A/3$ direct calculation gives
$-\partial f=2xf+2Q'f-Qf'$. Modulo $p$ this yields
$\partial f^h=xf^h+(Q f^h)'$, and the coefficient at $x^{p-1}$ of the derivative vanishes. The nonvanishing and the identification $\beta=\bar X_{p-1}$ are the Cartier calculation for $x\,dz$ in [the odd angular local test, §4](R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts.md). In particular $p G_{p+1}\equiv\beta$.

We record the integral truncations in some detail, as the $t^p$ term in (2) is essential. Let $v=x^{-1/2}$ with linear coefficient one in $z$, so that
$$
 z(v)=\int_0^v(1+A w^4+B w^6)^{-1/2}\,dw.
$$
Work throughout over the family, with coefficients in $\mathbf Q_p[t]$. Remove just the slot $v^q$ and write
$$
        z(v)=Z(v)+\frac{c_q}{p}v^q,\qquad c_q=p[v^q]z(v).
$$
Through degree $q+p-1$, $Z$ is integral and $c_q$ is integral with
$$
                                  c_q\equiv-1.                       \tag{5}
$$
Here and in what follows the upper endpoint for an inverse or composite may be shortened to the coefficients actually used. For degrees below $q$, integrality follows from supersingularity and the truncated logarithm computation. In the remaining range only $q$ is divisible by $p$. In degree $q$, applying $z([p](v))=p z(v)$ at the original equation gives (5) since $[p](v)\equiv-v^q\bmod p$ there. More explicitly the coefficient of the linear logarithm term on the left is $-1$ modulo $p$. Terms of outer degree $2,\ldots,q-1$ use only coefficients of $[p]$ below degree $q$, all divisible by $p$, and the outer degree $q$ contributes $p^q[v^q]z$, of positive valuation. Integrality and these reduction facts hold coefficientwise over $t$: the varying coefficients of $[v^n]z$ at $t^i$, $i\ge1$, have valuation at least $i-v_p(n)$. For the constancy of $c_q$ modulo $p$ one can apply the same multiplication argument in the family, or note that its possible varying term modulo $p$ has degree at most one and vanishes at all rational parameters.

Let $V(z)$ be inverse to $Z$, and write $X^\circ=V^{-2}$. Only one occurrence of the removed coefficient can enter a relative weight below $2e$. Series inversion and the chain rule give
$$
           X(z)=X^\circ(z)-\frac{c_q}p V(z)^q (X^\circ)'(z)          \tag{6}
$$
through all relative weights used here, where the relative weight of $z^n$ in $X$ is $n+2$. The inverse and coefficients of $X^\circ$ in this range are integral. Also $V/z=1+O(z^4)$, so $(V/z)^q\equiv1\bmod p^2$ in degrees less than $p$. This gives
$$
    pG_e\equiv1,\qquad
    pG_{e+r}\equiv(r-1)G_r\quad (4\le r\le p-1,\ r\ {\rm even}).     \tag{7}
$$
For $r=0$ the correction uses the derivative of $z^{-2}$ and the denominator $q-2$. For $r\ge4$ it uses $(r-2)X_{r-2}$ and $q+r-2$ in the denominator.

One also needs that $R_0=p G_{q+1}$ is integral at every rational parameter. Here the coefficient $X_{q-1}$ has no correction in (6), since $X^\circ$ has zero constant term and $V/z$ has no quadratic term. Moreover the derivative of $Z(v)$ coincides modulo $p$ with the invariant differential through degree $q+1$, since the removed derivative coefficient is $p c_q$. Compute $D^{p-1}x$ in the coordinate $Z$, where $D=d/dz$ is the invariant derivation. Up through the coefficient of degree $q-p$ this can be done by ordinary differentiation in $Z$ modulo $p$. Indeed the error in the differential starts beyond degree $q+1$, and the initial Laurent pole has order two. The result is constant by supersingularity, so $(p-1)!X^\circ_{q-1}\equiv0$. This proves the assertion since $qG_{q+1}=X_{q-1}$.

## 2. Degree control and the term invisible to formal differentiation

All polynomial degree bounds below concern reduction modulo $p$. At relative weights $r<e$, the integral expansion of $X$ from $Z$ uses polynomials in the coefficients $[v^n]Z$ of total relative weight $r$, assigning weight $n-1$ to that coefficient. Indeed this grading is preserved by reversion and inversion of a unit series. In reduction modulo $p$ each degree of the varying parameter costs weight at least $p-1$. Modulo $p^2$ the degree is at most $\lfloor r/(p-1)\rfloor+1$, by the valuation estimate in §1. For clarity, a factor contributing degree $i\ge1$ costs at least $i$ powers of $p$ unless $p\mid n$, in which case it costs at least $i-1$ and has weight at least $p-1$.

Consequently $G_a$ is constant modulo $p$, and $G_{pa}$ has degree at most $a+1<p$ modulo $p^2$ since $a\le p-3$. The congruence $G_{pa}\equiv G_a$ from the exact coordinate calculation holds coefficientwise by this degree bound and evaluation at all rational parameters. Together with (7) this proves $D_a\in\mathbf Z_p[t]$. In (6) the correction term after removal of its factor $1/p$ contributes modulo $p^2$ in degree at most two in $t$ at our relative weight $e+a$: only $c_q$ may need degree two, and $X^\circ_{a-2}$ varies first at order $p$. Here $c_q$ is constant modulo $p$ and has degree at most two modulo $p^2$, by the same estimate at $q$.

It remains to track $X^\circ_{q+a-3}(t)$ modulo $p$. With subscript zero denoting evaluation at $t=0$, one has
$$
               Z_t(V_0(z))=z+\beta t z^p+d t z^q
                                            \pmod{p,z^{q+p}}        \tag{8}
$$
for some $d\in\mathbf F_p$. Indeed the change modulo $p$ is linear in $t$, with zero derivative in $z$ because all the invariant differentials agree modulo $p$. Below degree $q$ the composite is additive by the equality of the two reduced group laws, as in the odd local test. Thus only the $p$th power can occur there. The coefficient is $\beta$ by (4): modulo $p$ the polynomial $p[v^p]z$ is the Hasse coefficient, as is also immediate from the binomial expansion of the displayed integral for $z(v)$. Only the $q$th power can then occur up to degree $q+p-1$.

Inverting (8), the change on the input of $X^\circ_0$ is
$$
            w=z-\beta t z^p+\big((\beta t)^{p+1}-d t\big)z^q
                          \pmod{p,z^{q+p}}.
$$
The coefficient needed in $X^\circ_0(w)$ is at degree $q+a-3$. A single occurrence of the $z^q$ correction cannot be accompanied by any $z^p$ correction here, since $a<p-1$. The part from $z-\beta t z^p$ has degree at most $p+1$ in $t$ by weight. Its would-be term of degree $p+1$ has binomial coefficient $\binom{a-2}{p+1}=0$. The term of degree $p$ comes from input exponent $p+a-3$, and $\binom{p+a-3}{p}=1\bmod p$. Consequently
$$
 \begin{split}
    [t^{p+1}]X^\circ_{q+a-3}(t)&=\beta^{p+1}(a-2)X_{a-2},\\
    [t^p]X^\circ_{q+a-3}(t)&=-\beta^p X_{p+a-3}(0).
 \end{split}
$$
Combining with (6) and the bounds on $G_{pa}$, we obtain $\deg\bar D_a\le p+1$ and
$$
       [t^{p+1}]\bar D_a=-\beta^{p+1}\bar G_a,\qquad
       [t^p]\bar D_a=\beta\frac{\bar G_{p+a-1}(0)}{a-1}.              \tag{9}
$$
In particular the $t^{p+1}$ terms cancel in the determinant (1).

## 3. Its formal derivative

We first compute pointwise at each rational parameter, always using (3) at the corresponding equation. In the full range of weights needed up to $q+p-2$, all $G_i$ are integral except possibly those at $p+1$ and $e+r$ with $0\le r\le p-1$. For the lower range this follows by integrality of $X_{i-2}$, with divisibility when $i=sp+1$, $2\le s\le p-2$, from the constant $D^{p-1}x$, as in the odd local test. The remaining exceptional lower exponent $s=p-1$ gives an odd $i$. The possible upper denominators are at most $p$ by (6), (7) and the assertion about $R_0$.

For $4\le a\le p-3$ even, (3) now gives
$$
 \frac{\partial G_{pa}}a\equiv-\beta G_{(a-1)p+1}.
$$
The only possibly nonintegral factors in that convolution occur at $p+1$. For the higher term (3) gives
$$
 \begin{split}
  \frac{p\partial G_{e+a}}{e+a}
   \equiv{}&
          \frac{(a+2)(a+1)}2 G_{a+2}
                   -G_{a+2}-R_0G_a-\beta G_{q-p+a}\\
          &\quad
                   -\sum_{i+j=a+2}(i-1)G_iG_j .
 \end{split}                                                       \tag{10}
$$
The single $-G_{a+2}$ term comes from $pG_e\equiv1$. The next two terms use the exceptional weights $q+1$ and $p+1$. The last sum comes from all the terms $e+i$ with $i\ge4$, using (7). No two nonintegral factors can occur together in these convolutions. By symmetry the last sum without its sign is $(a/2)\sum_{i+j=a+2}G_iG_j$. Substitution and (3) therefore give
$$
         p\partial D_a\equiv
                -\frac{\partial G_a}a+R_0 G_a+
                  \beta\big(G_{q-p+a}-G_{(a-1)p+1}\big).            \tag{11}
$$

The actual derivative in $t$ is computed by the fixed tangent $p(6B,-4A^2/3)$, whereas (11) uses the moving tangent. Their difference is $p^2$ times an integral tangent at the point in question. Such tangents are integral combinations of $\partial$ and the weight derivation $4A(t)\partial_A+6B(t)\partial_B$, since the determinant is a unit multiple of the discriminant. By (11) $p\partial D_a$ is integral, and the weight derivation on $D_a$ has denominator at most $p$ by its definition and (7). Thus this difference has no effect modulo $p$.

The low and boundary Kronecker transposes used here read
$$
   (b-1)!G_b\equiv\beta^{b-1}G_a,\qquad
   G_{q-p+a}\equiv-(b-1)!\beta^{a-1}G_{1+(b-1)p}.                  \tag{12}
$$
The first is the weight-$a,b$ relation in [R1763, §2](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md) and the second is (1) of [the torsion-pole boundary theorem](R2119-the-divided-kronecker-boundary-and-all-positive-digit-angles.md) with odd index $b-1$. It follows that $G_bG_{q-p+a}\equiv-G_aG_{1+(b-1)p}$. Using this and the exchanged identity in (11), and noting that $G_a,G_b$ are constant modulo $p$, one finds
$$
   \frac d{dt}(G_bD_a-G_aD_b)
                  \equiv G_a\frac{\partial G_b}b-G_b\frac{\partial G_a}a.
                                                                    \tag{13}
$$
The right side is constant modulo $p$ over the family, since $G_a,G_b$ and their first derivatives at these low weights are polynomials integral at $p$. This pointwise computation gives a polynomial identity over $\mathbf F_p$: the determinant already has degree at most $p$ by (9), so its derivative has degree less than $p$.

## 4. The term of degree $p$

Write $K_{r,s}$ for the coefficients of $e^{\widehat\theta zu}\Theta(z,u)$ in the boundary calculation. Apply R1763, (6), with its index $q$ there equal to $b+1$ and $n=1$. This gives
$$
                 \bar G_{p+a-1}=-b!\beta^{-b}\bar K_{1,b}.
$$
By symmetry $K_{1,b}=K_{b,1}$, and the coefficient of $u$ in the kernel is $((\zeta(z)+\widehat\theta z)^2-X(z))/2$. Thus (3) implies
$$
                   K_{1,b}=-\partial G_b/b-\widehat\theta G_b.
$$
Consequently (12) and $a-1\equiv-b$ give
$$
           \frac{\beta G_bG_{p+a-1}}{a-1}
                        \equiv-G_a\big(\partial G_b/b+\theta G_b\big).
$$
Subtract its exchange to conclude from (9) that the coefficient of $t^p$ in (1) is exactly the negative of (13). Together with the degree bound, this proves (2).

Finally, scaling $A,B$ by $u^4,u^6$ with $u\in1+p\mathbf Z_p$ leaves (1) unchanged. Indeed $G_r$ scales by $u^r$; writing $u=1+p t$, the possible change in $D_a$ modulo $p$ is
$$
          (a-1)t G_a - t\,pG_{e+a}\equiv0
$$
by (7), since $u^{pa}\equiv1\bmod p^2$. At every starting lift the two tangents form a basis. Thus one step of the linear deformation and one scaling by a unit in $1+p\mathbf Z_p$ reach any prescribed lift modulo $p^2$. Repeating from that point with the parameters divisible by $p$, then $p^2$, and so on, reaches any lift as a limit. The coefficients in (1) are continuous in the lifting equation for fixed $p$, so the equality passes to the limit. This proves the assertion over the whole residue disk.
