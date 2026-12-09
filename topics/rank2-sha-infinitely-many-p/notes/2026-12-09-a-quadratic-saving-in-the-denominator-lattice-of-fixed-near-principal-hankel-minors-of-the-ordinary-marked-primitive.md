# A quadratic saving in the denominator lattice of fixed near-principal Hankel minors of the ordinary marked primitive

Let $E:y^2=x^3+225$. Use the genuine degree-90 spherical section $S$ with the polynomial $P_{225}$ and all six old terms of its oriented Mehler formula. Write $u_k=S^{(k)}(0)$ and let $p$ range over sufficiently large split primes of $\mathbf Q(\sqrt{-3})$. The differential, frame and finite exceptional set are those of [the two fixed Euler ladders](2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). In particular all $u_k$ are $p$-integral, $u_0=0$, $u_6=35\cdot6!$, and
$$
 e_p=v_p(u_{p-1})\ge1,\qquad
 \#\Sha(E/\mathbf Q)[p^\infty]=\infty\ \Longrightarrow\ e_p\ge2.
 \tag{1}
$$
Allow $e_p=\infty$. The unit-annulus measure at seven gives (1) for this spherical section because the spherical-to-annular multiplier on the trivial tame branch is a unit. The curve studied arithmetically is $E$; the oscillator equation used for $S$ is $y^2=x^3+1$.

We compute the actual denominator elementary divisors of one rational Hankel matrix in a prime-sized range. All complex and nonarchimedean statements below use the **same selected rows and entries**. The change in the allowed denominator length in this range is at least $(3/2+o(1))m^2$ after weighting by $\log p$, if the usual primary group is infinite at all but finitely many of the primes in question. This is a saving relative to the unconditional bound. No hypothesis is made that this unconditional bound is attained at a positive proportion of primes.

## The measure behind the first circle

Use the integral ordinary measure of the first spherical slot, restricted to $\mathbf Z_p^\times$ in an Igusa frame. The construction in [the unary theta measure theorem](2026-12-09-two-integral-unary-theta-measures-and-the-first-logarithmic-moment-of-the-original-coefficient-225-section.md) applies directly to the even spherical section as an integral section. On the cutoff at seven the change is a unit scalar, a unit dilation, and an operator of the form $1-\beta[\lambda/\bar\lambda]$ on the measure, with the opposite marking treated by inversion. On the trivial tame component the latter is invertible: its constant term in the group algebra of $\Gamma=1+p\mathbf Z_p$ is $1-\beta$, a unit outside a fixed set. The determinant of the unit dilation is immaterial here. Equivalently the compact classical change of variables giving the two seven terms and the equality of all integral moments give the same identity of measures by polynomial density. Hence on this component the spherical mass vanishes, and in the infinite usual-primary case the spherical logarithmic moment also vanishes.

Let $\mu$ be the trivial tame projection of the multiplicative convolution square of this unit measure. Retain the same Igusa period in each slot. The tame projector is the idempotent average of the $p-1$ rotations of the unit line and commutes with convolution. Thus $\mu$ is the product of normalized uniform measure on $\Delta=\mu_{p-1}$ and a measure on $\Gamma$. Write its series as $M(T)$ for $T=[\gamma]-1$, with a topological generator $\gamma$. It is divisible by $T^2$ unconditionally and by $T^4$ in the infinite case. Indeed on a unit-measure factor the first two augmentation coefficients are the mass and the integral of $\log_p x/\log_p\gamma$; the two factors are identical.

For $j\ge1$ the following integral, in the additive Igusa parameter $z$, is a bounded series:
$$
 I_j(z)=\int_{\mathbf Z_p^\times}x^{-j}(1+z)^x\,d\mu(x).
$$
Then $(1+z)dI_j/dz=I_{j-1}$. For a primitive $p$th root $\zeta$, $a\in\mathbf F_p^\times$, and Teichmüller lift $\omega$, there is the exact equality
$$
 I_j(\zeta^a-1)
 =\frac{\omega(a)^j}{p-1}
   \left(\sum_{b\in\mathbf F_p^\times}\omega(b)^{-j}\zeta^b\right)
           M(\gamma^{-j}-1).                                      \tag{2}
$$
It follows simply by writing $x=b u$ with $b\in\Delta$, $u\in\Gamma$. For $j=1$, the Gauss sum divided by $\zeta-1$ is a unit: expand $\zeta^b$ in $\zeta-1$ using integer representatives; the constant sum is zero and the linear coefficient reduces to $-1$. This holds also when $j=p^k$. Moreover $I_1(0)=0$ by the tame character. Consequently the actual residue of $I_1(z)\,d\log(1+z)/\log(1+z)$ at every $\zeta^a-1$ is $I_1(\zeta^a-1)$. After the Gauss factor each of these residues is divisible by $p^4$ in the infinite case. More generally (2) with $j=p^k$ is divisible by $p^{4(k+1)}$ after the same Gauss factor in that case. The trivial tame projection is essential to (2).

There is also an exact denominator calculation which dispenses with the variable projector in the determinant. For example, take the fixed unprojected Hurwitz entries $b_j=u_{6j}^2/(6j+1)^4$. On indices $0\le j\le2m-2$ with $q=(p-1)/6\le2m-2$ and $6(2m-2)<7p-1$, their only possible denominator at $p$ occurs at $j=q$. The next positive multiple of six congruent to $-1$ modulo $p$ is $7p-1$, and $u_{7p-1}\equiv a_p^7u_6\ne0\bmod p$ by the ordinary curvature relation $u_{n+p}=a_pu_{n+1}\bmod p$. Thus the interval is meaningful for the actual section. If $e_p=1$, the pole part of $(b_{i+j})_{0\le i,j<m}$ is supported on the anti-diagonal $i+j=q$, of length $\min(q+1,2m-1-q)$, and contributes precisely this many denominator factors of size $p^2$. All other entries are integral, so the complementary Schur block is integral. If $e_p\ge2$, the whole matrix is integral. We now give the fixed-$v$ result, in which both the nonlinear change of variable and the factorials remain.

## The only term above the first denominator layer

Use $v=x_0 t^3$, $x_0=-4/27$, $Z=tB/A$, $W=(1-v)^{-1}$, $H_-=W/A^2$, with the two Gauss periods $A,tB$. Put $Y=At^6 f_2$ and $y_k=[Z^k]Y$. Write $P=P_{6,-}$ for the fixed sixth step of the ordinary-sign Euler ladder and $a_j=[v^j]P$. The source above proves
$$
 \frac{v^2P}{H_-}
 =x_0^2\sum_{6\mid k,\ k\ge6}\frac{y_k Z^k}{(k+1)^6},
 \qquad
 y_k=\frac{(-540)^{-k}}{35^2\,6!(-540)^{-6}}\frac{u_k^2}{k!}.
 \tag{3}
$$
Set $h=(p-1)/3$ and $n=h-2$. For any $N$ with $n\le N$ and $N+2<2h$, the truncation at degree $N$ has the form
$$
 P\equiv \eta_p v^n V_p(v)+E_p(v)\pmod {v^{N+1}},
 \qquad v_p(\eta_p)=2e_p-6,\quad V_p(0)=1.
 \tag{4}
$$
Here $V_p\bmod v^{N-n+1}$ is integral, every coefficient of $E_p$ at degrees $\le N$ is in $p^{-1}\mathbf Z_p$, and all its coefficients below degree $n$ are integral. If $u_{p-1}=0$, take the first term to be zero. This is an assertion about the original rational coefficients of $P$; all scalars of the six-term formula are retained.

To verify it, isolate $k=p-1$ in (3). This gives $\eta_p=x_0^{2-h} y_{p-1}/p^6$ and $V_p=H_-(B/A)^{p-1}$. At split $p$ the coefficients of $A,A^{-1},H_-$ are integral on the open unit disk. This follows either from the parameter-threshold count in [the first-period Newton calculation](2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md) or directly by counting the two upper thresholds relative to the single lower one for each $p^i\equiv1\bmod6$. Up to index $2h-1$, $B$ is integral below $h$ and has coefficients in $p^{-1}\mathbf Z_p$ throughout: the first lower threshold is $h$, and a second negative level would require index at least $(p^2-1)/3$. Since $N-n<h$, the needed $V_p$ is integral.

For $k<p-1$, both $k!$ and $k+1$ are units. In $B^k$ up to degree $N+2-k/3<2h$ at most one coefficient of index $\ge h$ occurs in any product. For $k>p-1$ that can occur in (3), one has $p<k\le3(N+2)<2p$, so $k!$ has just one factor of $p$ and $k+1$ is a unit. The index needed in $B^k$ is now $<h$, so one incurs only this one factorial denominator. At degrees below $n$ even that denominator and the first $B$ denominator cannot occur. These three cases prove (4).

Fix $d\ge0$. Take any $m$ increasing row indices $I$ in $[0,m+d-1]$ and columns $0,\ldots,m-1$. Consider the rational matrix
$$
           H_I=(a_{i+j})_{i\in I,\ 0\le j<m}.
$$
Use the band of split primes
$$
                   m+d\le n\le2m-2 .                               \tag{5}
$$
Then $N=2m+d-2$ satisfies the preceding inequalities. Put $L_I=\#\{i\in I:i\ge n-m+1\}=2m-1-n+O(d)$. If $e_p=1$, the denominator elementary divisors of $H_I$ are exactly $p^4$ with multiplicity $L_I$. If $e_p=2$, they are exactly $p^2$ with multiplicity $L_I$. If $e_p\ge3$, there are at most $L_I$ denominator elementary divisors, all of size at most $p$. By denominator elementary divisors we mean the nontrivial invariant factors of $(H_I\mathbf Z_p^m+\mathbf Z_p^m)/\mathbf Z_p^m$; the assertion applies also to singular matrices.

Indeed for $e_p=1,2$ put $\delta=6-2e_p>1$. The reduction of $p^\delta H_I$ has zero rows for $i<n-m+1$. For every remaining row $i$ its first nonzero entry occurs at the distinct column $n-i$ and is a unit by (4). Thus its rank is $L_I$. Every small row is integral even before the scaling. Permute the large rows and a set of pivot columns to the upper left. The upper left block is $p^{-\delta}$ times an integral invertible block. Elimination of its neighboring columns uses an integral unimodular operation; the small rows therefore stay integral. The residual lower left entries can then be cleared using integral row operations. This proves the exact statements. When $e_p\ge3$, the same small rows are integral and every other entry is in $p^{-1}\mathbf Z_p$, which proves the last bound.

In particular the unconditional allowed denominator length $4L_I$ in this band drops to at most $2L_I$ under (1) in the infinite case. The weighted difference of these two explicit bounds, uniformly in the selected rows, is
$$
        \sum_{\substack{p\ {\rm split}\\m+d\le(p-1)/3-2\le2m-2}}
               2 L_I\log p
                  =\bigl(\tfrac32+o(1)\bigr)m^2.                    \tag{6}
$$
This is partial summation of the prime number theorem in the fixed class $1\bmod3$: in the variable $h$ the logarithmically weighted density is $3/2$ and $\int_m^{2m}(2m-h)\,dh=m^2/2$. Bounded shifts of the ends and $O(d)$ shifts in $L_I$ give $o(m^2)$. The denominator length bounds the negative valuation of a determinant. A positive integral block may give additional divisibility; (6) measures the change of permissible pole lattice, not an asserted difference between the determinants of two curves.

## Nonzero minors of these very coefficients

For completeness there is a single fixed $d$ such that one can choose a nonsingular $H_I$ as above at **every** $m$, independently of $p$. We extend the [real-jump proof for the first primitive](2026-12-09-nonzero-near-principal-minors-of-the-complete-original-euler-primitive.md) to the six specified Euler steps. On the slit domain $\mathbf C\setminus[1,\infty)$ the periods $A,B$ are nonvanishing and the whole marked $f_2$ is holomorphic. Each inverse of $3\theta+7$ is the specified integral $\int_0^1 s^6F(s^3v)\,ds$, and multiplication by $C=W/(AB)$ is holomorphic there. The boundary values on the open banks are real analytic by ordinary continuation at smooth points and the nonvanishing period-area calculation in the linked proof. All endpoint sectors have power growth bounds, since regular-singular periods and algebraic functions have such bounds and a finite number of integrations and the indicated meromorphic period ratios preserve them.

Near either endpoint start with the differential field of real rational functions of $\log x$ with coefficients in convergent Laurent series in a fixed positive root of the local real parameter $x$. Every nonzero element has constant sign near the endpoint. This remains true after adjoining a real primitive $b$ with derivative in the field. Indeed, for a polynomial in $b$ divide by its leading coefficient and differentiate. The derivative has lower degree in $b$, so by induction it is zero as a germ or has fixed nonzero sign on a terminal interval. Rolle's theorem gives the assertion for the original polynomial, and hence for quotients. The enlarged field is closed under differentiation. On either bank use this construction successively on the real and imaginary primitives in $v^{7/3}(3\theta+7)^{-1}F$, whose derivatives belong to the preceding field. Multiplication by $C$ is allowed already in the starting field. Thus the real jump of $P$ has finitely many sign changes. It cannot vanish identically: gluing and moderate growth would then give a rational function, whereas the logarithmic-degree proof in the Euler-ladder source proves that $P_{6,-}$ is not rational.

For detail put $\ell(x^k)=a_k$. Deforming the coefficient contour gives integration against the jump on $0<x<1$ after the substitution $v=1/x$, on tests divisible by $x^b(1-x)^c$ for sufficiently large fixed $b,c$. The powers suppress both endpoint circles and any polynomial terms at infinity. Multiply this fixed test factor by the real polynomial whose simple roots are the interior sign changes of the jump, and choose its overall sign. Call the resulting polynomial $g$, of fixed degree $d$. Then $\ell(gP_0^2)>0$ for every nonzero real polynomial $P_0$. Indeed the resulting density is nonnegative and positive on some open interval. If the first $m$ columns were dependent in rows $0,\ldots,m+d-1$, their nonzero polynomial relation $P_0$ of degree $<m$ would give $\ell(BP_0)=0$ for all $\deg B\le m+d-1$, including $B=gP_0$. This proves the nonsingular selection. The real polynomial is used only to prove rank; the selected minor itself has the original rational entries. The same fixed-row-excess conformal bound in the linked real-jump proof applies to these minors, since it requires holomorphy on the slit and the fixed row excess.

Equation (6) is therefore realized on a fixed nonzero rational determinant at each size. To deduce infinitely many finite usual primary groups from this local improvement requires a global estimate on the remaining denominator and archimedean terms. In particular the first ordinary period roots and the nonnative Hurwitz coefficient $u_{7p-1}$ have not disappeared from the underlying functions.
