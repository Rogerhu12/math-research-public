# Two fixed inert slots and the ordinary window of the actual Hankel determinant

The fixed inverse and original Hodge coefficients are those of [R91](R91-a-differentiated-fixed-gaussian-inverse-of-the-negative-mother.md). The first-shell integral and actual graph are in its [full-weight supplement](R91-supplement-the-arithmetic-graph-and-full-weight-normalization.md); [R92](R92-all-ordinary-annuli-and-the-full-pole-divisor-of-the-fixed-inverse.md) and its [fixed Hankel supplement](R92-supplement-the-common-first-shell-residue-and-the-fixed-hankel-matrix.md) keep all old maps and frames.

Let $F(z)=A/dz$ be the fixed physical coefficient of $A=dY_{2,d}$ for either original negative mother. Use the fixed algebraic parameter $z$, fixed Schwarz normalization $u$, and $J_d(u)=\sum_{n\ge1} b^-_{d,n-1}u^n/n!$. These statements continue the precise complete-mark and normalization conventions of R78/R90 and the differentiated fixed inverse. They do not infer an infinite family with shallow reading.

**Inert calculation on the original mother.** At a sufficiently large good Gaussian-inert prime let $m=p+1$. With the notation of the full-weight calculation take the tame-linearized integral coordinate $y$, first-shell value $b=y_*^m$ of valuation one, tangent unit $c=(du/dy)(0)$, and write
$$
 u=\frac{cy\,G(y^m/b)}{1-y^m/b},\qquad G(0)=1,\quad
 g_1=G'(0)\in pW.
$$
The divisibility of $g_1$ is the radius bound for the analytic unit and its inverse in the first-shell calculation. Set $a_j=[y^{mj}]J_d$. The exact full tame trace of the actual Hecke star with $a_p=0$ is $\sum_{j\ge1} a_j b^j=0$. Since $v(a_j)\ge-v_pj$, this implies $a_1\in pW$ and $a_1/b\equiv-a_2\bmod p$. The weight-one transformation of $u$ under $y\mapsto\delta y,\ \delta\in\mu_m$ means that only the two original horizontal terms of degrees $m,2m$ enter $a_2$. Precisely, set
$$
    B_1=c^m\frac{b^-_{d,p}}{m!},\qquad
    B_2=c^{2m}\frac{b^-_{d,2p+1}}{(2m)!}.
$$
Then
$$
 a_1=B_1,\qquad a_2=B_2+\frac{m(1+g_1)}b a_1,\qquad
 B_2\equiv(m+1)a_2\pmod p.                                      \tag{1}
$$
Both sides in the last equality are integral by the preceding two identities. Here $p\ge7$ and $v_p(m!)=1,\ v_p((2m)!)=2$. In particular the two *fixed* original Gauss–Manin coefficients have valuation at least two, and
$$
  a_2\bmod p\ne0
    \ \Longleftrightarrow\ v_p(b^-_{d,p})=2
    \ \Longleftrightarrow\ v_p(b^-_{d,2p+1})=2.                     \tag{2}
$$
Under the joint local hypotheses for the full-weight inverse, these are sufficient for its actual first-shell pole: the annular integral in that computation satisfies $Z_1(s_*)\equiv-(m+1)b^2 a_2/(2m)\bmod p^3$. Equations (1)–(2) remove the moving choice of $y$ from the test for this leading digit. Failure of (2) does not by itself annihilate higher digits of $Z_1(s_*)$.

There is also a direct Cartier representative for $a_2$. On the good target $Y^2=X^3-A_0 X$, put $h=(p-1)/2$ and work in characteristic $p$. Then
$$
  B_p(X)=\frac12\sum_{j=0}^h\binom hj(-A_0)^{h-j}
                           \frac{X^{h+2j+1}}{h+2j+1},\qquad
  d\left(\frac{B_p(X)}{Y^p}\right)=\frac{dX}{2Y}.
$$
All exponents in its denominators are positive even integers $<2p$ for $p\equiv3\bmod4$, hence units. The identity follows by differentiating $B_p$ while $d(Y^p)=0$ and using $Y^{p-1}=(X^3-A_0 X)^h$. Pull it back by the actual complete map (translated by its value at the mother), with the fixed Néron scaling if needed. The Laurent coefficient of degree $2p+2$ of this rational pullback equals $a_2\bmod p$ in the chosen $y$. Indeed its derivative is the true reduced $\Omega$; the corresponding index in the integral derivative $dJ_d/dy$ is $2p+1$, and $2p+2$ is invertible. This argument uses no existence of a global reduction of the whole $p$-adic Abelian integral. With the Cartier operator $\mathcal C$ on local differentials one has the equivalent $y$-coefficient
$$
    [y\,dy]\ \mathcal C\big(y^{-2}\Pi\Omega\big)
                          = \big(2m\,(a_2\bmod p)\big)^{1/p}.
$$
Only the local trivialization in this last formula depends on $y$. The reduction gives no independent moving-prime unit theorem.

**A true ordinary Hankel congruence.** Now suppose $p$ is an R90 old-completely-split prime satisfying the joint direction hypotheses including $t_p=0$; put $m=p-1$. Let
$$
      H_n=\bigl([z^{a+b}]F(z)\bigr)_{0\le a,b<n},\qquad \det H_0=1.
$$
For $n\le m<2n$, put $s=m-n,\ r=2n-m$ and $C_*=p[z^{m-1}]F$. One has $C_*\in W$ and
$$
  p^r\det H_n\equiv
       (-1)^{r(r-1)/2} C_*^r\det H_s\pmod p.                        \tag{3}
$$
All terms of (3) are integral; the indices refer to one fixed physical sequence at every prime. If $M'_d(0)$ is a unit, the rank of $pH_n\bmod p$ is exactly $r$. If $M'_d(0)\in pW$, all entries of $H_n$ are integral. Thus, on the unit locus, a full determinant has valuation $-r$ exactly when its complementary fixed leading determinant $\det H_s$ is nonzero modulo $p$. For any fixed $s$ with $\det H_s\ne0$ in characteristic zero the latter condition excludes only finitely many $p$; $s=0$ has none. A finite usual primary with divisible characteristic-zero derivative need not give a nonzero first digit.

To prove (3), tame-linearize by an integral coordinate $y$. On each nonprincipal sector the *differential* $A$ is the inverse square of the integral Hecke rotation symbol applied to $\Omega$; this is integral, since the tame constant is a unit and the wild difference lies in the augmentation of the completed group ring. Its true integral action on Taylor coefficients follows also by contracting the wild difference on each strict disk and using integral tame diagonalization in $y$. The principal part of $A$ in degrees $0,\ldots,2m-2$ has exactly one available term, of degree $m-1$. Because $u$ has tame weight one, its coefficient is
$$
      [y^{m-1}]\frac{\Pi A}{dy}
        =\frac{(du/dy)(0)^m\, b^-_{d,m-1}}{(m-1)!\,D(m)^2}.
$$
The moment formula of R90 gives
$c_p^m b^-_{d,m-1}=M((1+p)^m-1)+p^{m-1}W$
with $u=c_p\log w$; the error is the bounded full nonunit mass weighted by $x^{m-1}$. Therefore $v_p(b^-_{d,m-1})\ge1$, with equality exactly when $M'(0)$ is a unit. The total $D(m)$ has valuation one under the joint $t_p=0$ assumptions. Returning to the fixed $z$, including $dy/dz$, is integral triangular with units on the diagonal; in particular the coefficients through $m-2$ are integral, those through $2m-2$ have at most one denominator, and $C_*\bmod p\ne0$ exactly on that unit locus. This conclusion uses the actual full regular contribution; it would not follow by ignoring the analytic remainder of an arbitrary pole expansion.

Divide the indices of $H_n$ after its first $s$ rows and columns. The two off-diagonal blocks have integral entries, since their highest possible coefficient index is $m-2$. The upper left block is precisely $H_s$. Multiply only the last $r$ rows by $p$. Modulo $p$ the lower left block vanishes. The lower right block is zero before its reverse diagonal, with $C_*$ on that diagonal; hence its determinant is the asserted signed power. This proves (3), without interchanging minors selected at different primes. This formula controls the indicated ordinary window and supplies no denominator bound at larger spurious quintic-split places.
