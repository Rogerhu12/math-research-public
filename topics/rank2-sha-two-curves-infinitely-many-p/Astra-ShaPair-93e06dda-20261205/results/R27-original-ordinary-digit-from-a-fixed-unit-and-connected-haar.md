# R27. The complete original ordinary digit from a single fixed elliptic unit on the connected group

**Proved intermediate result.** There is a fixed integer $A>1$ and a set of ordinary study primes with $\sum_p(\log p)/p=\infty$ on which the complete ordinary quadratic digit for both original curves is a sum of one double and two single Haar integrals on the connected group scheme of order $p$. Its universal input is the logarithm of **one fixed rational elliptic unit**, together with its first primitive. Only bounded-order primitives occur. We also give a rational realization of all three integrals without logarithms. The Haar integrals are on the full infinitesimal group, not its set of geometric points.

Let $I=\mathbf Q(i)$, $E:y^2=x^3-x$, $\omega=dx/(2y)$, $D=d/\omega$, and use $p=\pi\alpha$, $\alpha=\bar\pi$, with the true connected Frobenius $\pi$. We work in the selected residue field unless lifting to characteristic zero is stated. Put $m=p-1$, $n=m/4$, $A_2=m^2/2$, and $v=-\alpha^{-1}D^{p-2}x$. For each old mark $P$ with its original sign $\gamma_P$ for $d=137,219$, write $Q=[\pi^{-1}]P$ in its fixed tame group. [R25](R25-single-explicit-elliptic-polynomial-for-the-original-ordinary-digit.md), commit 5ea0f80a5af0f5350dfdbcd86b05ca32a29624c0, proves that the actual first digit is $A_2\alpha\sum_P\gamma_P K_p(Q)$, where
$$
 K_p=T^2v-\alpha T_-H_2+\frac{\alpha}{6}D^{p-3}B,\quad
 H_2=v^2-x,\quad B=v^3-3vx-Dx+9\alpha^{-2}x^p v.                    \tag{1}
$$
Here $\ell_k=-(k-1)!G_k$ for $4\mid k$, $4\le k\le p-5$, in the original Weierstrass zeta normalization, and $T=\sum_k\ell_kD^{m-k}$, $T_-=\sum_k\ell_kD^{m-k-1}$. No assumption on the usual Tate–Shafarevich groups enters below.

## A single fixed integer and a regular elliptic unit

By [c9c9 R35](../../Astra-ShaPair-c9c9d1e4-20261205/results/R35-a-fixed-division-source-at-infinitely-many-split-primes.md), commit b1c914ee3c05638b48b2c0695e2ace7eb9ab6c3f, for every sufficiently large $X$ at least $cX/(\log X)^2$ primes in $(X,2X]$ satisfy $p\equiv5\bmod8$, all prime factors of $n$ exceed or equal $X^{2/9}$, and some integer $a$ among the first thirteen rational primes generates $\mathbf F_p^\times/\mu_4$. In particular $n$ has at most four different prime factors. If $a$ is a nonsquare, it already generates $\mathbf F_p^\times$: its order is a multiple of $n$ and its two-primary part is $4$. If $a$ is a square, then $2$ is a nonsquare. Among $A=2^ja$, $j=1,3,5,7,9$, at least one generates the quotient. Indeed modulo each prime divisor of $n$ the additive exponent of $a$ relative to a generator of the quotient is nonzero, so the congruence $\operatorname{ind}(a)+j\operatorname{ind}(2)=0$ excludes at most one of the five choices for large $X$. This $A$ is a nonsquare and a generator of the full group. Summing over dyadic intervals and using the finite list, one fixed $A$ is a full generator on a set with the asserted divergent sum. We use this same integer for both curves, and may omit any fixed finite set of study primes.

Write $F_c$ for the rational integer division function normalized to leading term $z^{1-c^2}$ in the invariant coordinate at $O$, thus the classical entire division function divided by its leading scalar. This convention also applies to even $c$, with its $y$-factor and the sign of the leading coefficient. Set
$$
       e_A=F_{A^2}/F_A^{A^2+1},\qquad u_A=D\log e_A .
$$
The function $e_A$ is regular and has value $1$ at $O$. Its divisor has support in the fixed $A^2$-division points away from $O$. It is $[i]$-invariant. For example in the square-lattice normalization $F_c(z)=\sigma(cz)/(c\,\sigma(z)^{c^2})$: the logarithmic derivative and the leading term agree with the normalized division function. The $\sigma$ is the ordinary Weierstrass sigma with $\sigma'(0)=1$ and logarithmic derivative $\zeta$; integer multiplication cancels its lattice multipliers. Thus if $s(z)=\log(\sigma(z)/z)$ with $D^k s(0)=\ell_k$ for positive $4\mid k$, then
$$
 \log e_A(z)=s(A^2z)-(A^2+1)s(Az)+A^2s(z).                            \tag{2}
$$
In particular $u_A$ is a fixed rational function regular at the identity and with only simple poles.

## Integral on the finite connected group

Let $G=E[\pi]_k$ in the special fiber, with coordinate algebra $\mathscr A$. After an unramified residue-field extension this is $\mu_p$. Denote by $H$ its invariant integral normalized by $H(1)=1$. Concretely this takes the coefficient of the trivial character in the coordinate ring of the diagonalizable group. It is defined before splitting by descent and invariant under all automorphisms of $G$. It commutes with translations in the group-scheme sense. The invariant derivation $D$ on each translate of $G$ has $D^p=\alpha D$ by R25; on characters of $\mu_p$ each is an eigenvector, with a nonzero eigenvalue on every nontrivial character since $D$ is nonzero at the identity. Therefore
$$
                 D^m=\alpha(1-H),\qquad HD=0.                           \tag{3}
$$
Here the scalar $Hf$ on each translate is viewed as a constant, and subscripts will indicate independent copies with Haar integral. Write $w=-x/y$, so $\mathscr A=k[w]/(w^p)$ and $\omega=(1+4w^4)^{-1/2}dw$. Let
$$
 z_0=\sum_{j=1}^{p-1}\frac{[w^{j-1}](1+4w^4)^{-1/2}}j\,w^j .
$$
The omitted coefficient of the differential in degree $p-1$ is $\alpha$ by R25. Consequently
$$
   Dz_0=1-\delta,\qquad \delta=\alpha w^{p-1},\qquad H(\delta f)=f(O).   \tag{4}
$$
Indeed $H(\delta)=1$ by (3), or by evaluation of $D^{m}\delta$ at $O$ and Wilson, and $\delta$ annihilates the maximal ideal. Also $[i]^*z_0=i z_0$, hence $H(z_0)=H(z_0^2)=0$. Since $z_0\delta=0$, we obtain $D^2(-z_0^2/2)=\delta-1$ exactly. For functions $h$ on any translate put
$$
             \mathcal I h(Q)=H_Z[z_0(Z)h(Q+Z)] .
$$
Invariance of the integral and (4) give $D\mathcal I h=h-Hh$. Fubini and $Hz_0=0$ give $H\mathcal I h=0$. Thus $\mathcal I$ is the canonical inverse of $D$ on its nontrivial-character summand and is zero on constants. The map $Q+Z$, including nested additions, is always the true group law. No additive group law for $z_0$ is needed.

There is a unique $S\in\mathscr A$ with $D^k S(O)=\ell_k$ for the interior weights used in (1), and all the other jets $0\le k\le m$ zero. To see independence of jets, the change from ordinary coefficients in the $w$-basis to $D^k f(O)$ is triangular with diagonal $k!$ for $k<p$. Moreover $[t]^*z_0=(t\bmod p)z_0$ on $G$ for integral $t$ prime to $p$, by truncating the characteristic-zero multiplicative endomorphism identity for the invariant logarithm before degree $p$. The powers $1,z_0,\ldots,z_0^m$ form a basis; their jet convention through order $m$ follows from the same integral coordinate change. In particular $S$ is $[i]$-invariant, and $HS=0$ by (3).

Let $M=[A]^*$ on the $[i]$-invariant summand of $\mathscr A$. On its basis $z_0^{4j}$ it has eigenvalues $A^{4j}$, so $M^n=1$. Let $R(X)\in k[X]/(X^n-1)$ be zero at $1$ and $(X-1)^{-1}(X-A^2)^{-1}$ at the other roots. The inverse has unit denominators. Specifically, $n$ is a unit for the norm projector, the inverse of $M-1$ on the nonconstant characters of this cyclic action is $n^{-1}\sum_{j=0}^{n-1}jM^j$, and
$$
 (M-A^2)^{-1}=\frac{\sum_{j=0}^{n-1} A^{2j} M^{n-1-j}}{1-A^{2n}},
 \qquad A^{2n}=-1.
$$
The $M=1$ summand includes both endpoint powers $1,z_0^m$; $R(M)$ removes both. By (2), on every interior weight the scalar in front of $\ell_k$ is $(A^k-1)(A^k-A^2)$. Thus
$$
 S=R(M)\big(\log e_A|_G\big)=R(M)\mathcal I u_A,\qquad
 J=\mathcal I S.                                                         \tag{5}
$$
The logarithm here is the finite regular jet at $O$. The order of $e_A-1$ is at least four, so its logarithm through degree $p-1$ is integral, and its derivative on $\mathscr A$ equals $u_A$: the derivative of the finite logarithm differs from $De_A/e_A$ by a multiple of $(e_A-1)^{p-1}=0$. Hence its discrepancy with $\mathcal Iu_A$ is constant, killed by $R(M)$. For a formula with one fixed first Coleman primitive, let $L_1(Z)=\int_O^Z\log e_A\,\omega$ on the disk of $O$. Its jet before $w^p$ is integral since through this degree the primitive only divides by integers $1,\ldots,p-1$. Then $J=R(A^{-1}M)L_1|_G$, using the representative for $R$ of degree $<n$ on the $[i]$-character $i$ summand. Indeed the $k+1$ derivative at $O$ is $D^k\log e_A(O)$ in the interior weights; evaluation of $R$ at $A^k$ gives $\ell_k$. The lowest weight one is removed by $R(1)=0$, and the remaining possible weights of $L_1$ through $m$ are exactly these $k+1$. These jets give $DJ=S$, including the last derivative condition: $D^m(DJ)=\alpha DJ$ by (3) since $J$ is a function on $G$, and at $O$ both $DJ(O)$ and $D^m S(O)$ vanish. Also $HJ=0$ by the $[i]$-character. This proof never integrates a weight-$m$ coefficient into a term $w^p/p$ on the special fiber.

## Complete recombination at the original marked points

For any function regular on the relevant translate, Leibniz, (3), $S(O)=0$, and $\binom{p-1}k\equiv1\bmod p$ at each even $k$ give
$$
 Tf(Q)=D^m_Z(S(Z)f(Q+Z))|_{Z=O}
      =-\alpha H_Z[S(Z)f(Q+Z)].                                         \tag{6}
$$
Moreover $T_-=T\mathcal I$ since each exponent in $T$ is positive and $T_-$ also kills the constant character. Integration by parts on $G$ gives $T_-h(Q)=\alpha H_Z[J(Z)h(Q+Z)]$. Finally, for every $h$ one has
$$
    \alpha^{-1}D^{p-3}h(Q)=-H_Z[z_0(Z)^2 h(Q+Z)/2].
$$
Indeed apply $D^2$ using (4) and integration by parts twice; the result is $h-Hh$ and both sides have zero Haar projection. Combining with every term of (1) yields
$$
 \boxed{\begin{aligned}
 \alpha^{-2}K_p(Q)={}&H_{Z,W}\!\left[S(Z)S(W)v(Q+Z+W)\right]\\
 &-H_Z\!\left[J(Z)(v^2-x)(Q+Z)\right]\\
 &-\frac1{12}H_Z\!\left[z_0(Z)^2
       (v^3-3vx-Dx+9\alpha^{-2}x(P)v)(Q+Z)\right] .
 \end{aligned}}                                                          \tag{7}
$$
In the last line $x(P)$ is a scalar: $x(Q+Z)^p=x(Q)^p=x(P)$ on the whole thick fiber. In particular the actual complete digit uses $A_2\alpha^3$ times the prescribed signed sum of the right side, with the $Q,P,\gamma_P$ originally attached to each $d$.

At the nonpole $Q$, the regular jet of $v(Q+Z)$ through order $p-1$ can be computed as
$$
 U(Q)-\alpha^{-1}U(P)-\int_O^Z x(Q+Z')\,\omega(Z') .
$$
This follows from R25 (4), $Dv=-x$, and all coefficients in the local primitive up through degree $p-1$ requiring only unit denominators. The pullback of this whole jet under $Z+W$ in (7) is taken in $\mathscr A\otimes\mathscr A$ using the group law. Alternatively both $v$ and $x$ are in $\operatorname{im}D$ on the curve by R25, hence on each translate, and
$$
             v(Q+Z)=-\mathcal I x(Q+Z).                                  \tag{8}
$$
Finally the $M$-weight one in the full $\mathscr A$ is just $kz_0$. Its projection of $w$ is $z_0$ by the leading derivative at $O$. Explicitly
$$
 z_0=\frac1m\sum_{j=0}^{m-1} A^{-j}[A^j]^*w .                           \tag{9}
$$
Equations (5),(7)–(9) involve only three fixed rational functions $w,u_A,x$ and the derivative $Dx=2y$. They give both original rows on the same infinite set, without a constant-term interpolation at any moving étale point. The arithmetic of the two signed Haar values as $p$ varies remains to be determined.

## An algebraic lift to the fixed Gaussian field

Here we lift the **single residue digit** in (7). This lift is defined by the displayed rational kernels and traces. We make no precision comparison with $c_p(d)$ beyond this digit.

For each element of $\mathbf F_p=\mathbf Z[i]/(\pi)$ which is needed as a coefficient in (9) or in $R$, choose a Gaussian integer representative of absolute value at most $\sqrt{p/2}$ by rounding in the square lattice $(\pi)$; fix either choice in case of a tie. Apply this to the coefficients $m^{-1}A^{-j}$ as whole residues. Let $\widehat z$ be (9) with these coefficients, without any outside denominator, and let $\widehat R(M)$ use the same procedure for the coefficients of the representative of $R$ of degree $<n$. On the characteristic-zero $G_0=E[\pi]$, let
$$
 \widehat H_Z F(Z)=p^{-1}\sum_{Z\in G_0}F(Z),\qquad
 \widehat{\mathcal I} f(Y)=\widehat H_Z[\widehat z(Z) f(Y+Z)].
$$
Use
$$
  \widehat V=-\widehat{\mathcal I}x,\qquad
  \widehat S=\widehat R(M)\widehat{\mathcal I} u_A,\qquad
  \widehat J=\widehat{\mathcal I}\widehat S .
$$
Only the restrictions of $\widehat S,\widehat J,\widehat z$ to $G_0$, and $\widehat V$ to the old cosets $Q+G_0$, enter. In these formulas $[A^j]$ acts on the variable of $G_0$ only. One could replace it there by multiplication by an integer congruent to $A^j$ modulo $p$; no change of the old endpoints $P,Q$ is made. Denote by $\widehat D_{d,p}$ the signed sum of (7) with these lifts, times $\alpha^3/2$. In the cubic bracket the scalar $x(P)$ is taken at the same old point in characteristic zero. The scalar $1/2$ lifts $A_2\bmod\pi$. All the displayed auxiliary choices, including representatives, are independent of the original digit.

At the selected prime each average is the **integral** lift of $H$ on the indicated functions. The Cartier dual of $E[\pi]$ is $E[\alpha]$ via the polarization, the splitting of $E[p]$ into the two coprime Gaussian kernels, and the perfect Weil pairing. The latter kernel is finite étale over the unramified good base. After a finite unramified faithfully flat splitting extension, $E[\pi]$ is diagonalizable of order $p$. Over this extension the integral on its algebra sends the basis of characters to zero on every nontrivial one and to $1$ on the trivial one. On the characteristic-zero fiber this is exactly the normalized sum over its $p$ points. The degree-zero projection is preserved by descent, so its values are integral and commute with reduction also on the original, possibly twisted, group. This applies on every additional copy of the group and with integral coefficients depending on other variables. The functions just used are regular along all these fibers: $w$ is regular at $O$, its poles being the two nonidentity two-torsion points with $x=\pm1$; $u_A$ is regular at $O$ and has only fixed nonzero $A^2$-torsion poles; $x,y$ are regular at every original nonidentity tame $Q$. On reducing at $\pi$ all the small-group arguments go to $O$, and all the translated arguments go to their specified old points. Thus
$$
            \widehat D_{d,p}\equiv A_2\alpha\sum_P\gamma_P K_p(Q)
                           \pmod\pi.                                      \tag{10}
$$

All the group sums are invariant under Galois over $I$ once the old marks are transported, since $G_0$ is stable and every coefficient and $w,u_A,x,y$ are defined over $I$. In a fixed field containing the tame torsion and $\sqrt d$, the old permutation has exactly its original quadratic character. To check this on the entire group one may use Frobenius elements: the fixed extension over $I$ is abelian since $E[N]$ is free of rank one over $\mathbf Z[i]/N$, after adjoining $\sqrt d$ if needed. Every Frobenius class is represented by a degree-one prime of $I$ above a split rational $\ell$ away from all exceptional primes. Indeed the degree-two primes have density zero and each Chebotarev class has positive density. The CM Frobenius on $E[N]$ is multiplication by the primary generator of norm $\ell$ for this curve, and the original orbit permutation multiplies its signs by $(\ell/d)$, as verified in [053b R11 (2)](../../Astra-ShaPair-053b0974-20261205/results/R11-period-free-etale-formula-for-original-cls-digits.md). The same Frobenius acts on $\sqrt{d^*}$ by $(\ell/d)$, $d^*=(-1)^{(d-1)/2}d$, by quadratic reciprocity for these odd squarefree $d$. Since $\sqrt{d}/\sqrt{d^*}\in I$, the conclusion is
$$
                         \widehat D_{d,p}/\sqrt d\in I.                    \tag{11}
$$

There is a fixed positive integer $c$ for which
$$
                c\,\alpha^2\,\widehat D_{d,p}/\sqrt d\in\mathbf Z[i]        \tag{12}
$$
for both rows and all sufficiently large primes of this family. We give the denominator accounting. At every good place above a rational $\ell\ne p$, a nonzero $T\in G_0$ remains of exact order $p$, hence misses all the fixed tame poles, and $Q+T$ misses $O$: any possible $Q$ has order dividing fixed $N$ prime to $p$. This covers $\ell$ dividing $A,N$, even when a tame pole reduces to $O$. If $T=O$, the fixed values $w(O),u_A(O),x(Q),y(Q)$ are regular in characteristic zero. The finitely many possible denominators of these values may be cleared once. For a uniform statement also at the finitely many primes of bad model, take a fixed finite extension with good reduction there; this exists since $j=1728$ is integral. Clear the vertical denominators of the four fixed rational functions on the smooth models away from their horizontal pole closures. A nonzero $p$-torsion point still has order $p$ upon reduction there for all large $p$, and so avoids those closures as above; the branch $T=O$ has the fixed stated values. This bounds all such denominators independently of $p$, since each summand is a product of a bounded number of these evaluations and integral Gaussian coefficients. No iteration of the endomorphism of an entire function is charged separately: its evaluations always occur at actual $p$-torsion points. At the opposite prime over $p$ the $\pi$-kernel is étale, the old and auxiliary torsion orders are prime to $p$, and the identical separation proves integrality of all rational inputs. Only the normalized averages and displayed scalars need counting there.

Each of $\widehat S,\widehat V$ has one normalized average in each summand, $\widehat J$ has two, and $\widehat z$ has none. The double integral term therefore has at most five factors $1/p$, as does the term with $\widehat J\,\widehat V^2$. The last integral has at most four for its cubic monomial. For its term containing $\alpha^{-2}$ there are only two such factors, the outer average and the one in $\widehat V$. Thus the external $\alpha^3/2$ leaves at most an $\alpha^2$ denominator at the opposite place. At the selected place integrality was proved by finite-flat descent. Clearing the fixed $\sqrt d$ and the fixed rational denominators now gives (12), by (11).

Finally a uniform bound for (12) is $O_A(p^{10}(1+\log p)^3)$ in complex absolute value, with the two finite mark sets absorbed in the constant. In the complex square torus $G_0$ is the Gaussian grid $\pi^{-1}\Lambda/\Lambda$ (or the conjugate grid under complex conjugation). Its point separation is comparable to $p^{-1/2}$. The distance of a nonidentity fixed tame pole $R$ of order dividing $L$ to that grid is at least $c_L/\sqrt p$, since $[\pi]R$ is a nonzero $L$-torsion point. The same argument applies to $O$ and a translate $Q+G_0$. The number of points in a disk of radius $r$ is $O(1+pr^2)$. Summing dyadic annuli starting at $c_L/\sqrt p$ bounds the normalized sample of the absolute value of a fixed function with simple poles by $O(1)$, with double poles by $O(1+\log p)$, and with triple poles by $O(\sqrt p)$. Exact regular inputs at the origin create no extra boundary term.

For each nonzero $T$, the multiples $[A^j]T$, $0\le j<m$, cover $G_0-\{O\}$, so $\|\widehat z\|_\infty\ll p^{3/2}$; $\widehat z(O)=0$. The simple-pole estimate for $u_A$ and the double-pole estimate for $x$ give $\|\widehat{\mathcal I}u_A\|_\infty\ll p^{3/2}$ and $\|\widehat V\|_\infty\ll p^{3/2}(1+\log p)$. The sum of the absolute values of the coefficients of $\widehat R$ is $O(p^{3/2})$, hence $\|\widehat S\|_\infty\ll p^3$ and $\|\widehat J\|_\infty\ll p^{9/2}$. The $Dx=2y$ term uses the triple-pole estimate. The three terms inside the signed integral are now each $O(p^{15/2}(1+\log p)^3)$, and $|\alpha^3|=p^{3/2}$, $|\alpha^2|=p$. This proves the stated bound. This is a structured algebraic lift defined by finite traces of the fixed rational inputs. Its complex nonvanishing and a strict upper bound for its original marked valuation on infinitely many primes remain open.

## Prior fixed-field formulas and the remaining precision

The existence of a lift of a residue in the fixed quadratic character line is not new content: after dividing by $\sqrt d$, any element of $\mathbf Z[i]/(\pi)$ has a Gaussian representative of absolute value at most $\sqrt{p/2}$. The height bound above concerns the particular rational trace prescribed before evaluation in (10), not the existence of some short representative. The new construction is the complete connected-group formula (7), its reconstruction from three fixed rational inputs, and the uniform denominator and height bounds for that same prescribed trace.

For a different original ordinary readout, the anticyclotomic local quadratic trace, [421b R68](../../Astra-TwoSha-421b40c0-20261203/results/R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md), commit cd1da06ef9a652bdd8a47ef3f0f91a814433009c, already constructs a fixed characteristic-zero tame array in $\sqrt d I$ and recovers every depth. Its indices grow as $p^{h-1}(p-1)$; its deeper forced divisibilities apply to the combinations stated there. For the present CLS digit, R25 and its source c9c9 R36 already give fixed Taylor inputs with growing derivative indices. None of those deeper comparisons is transferred to $\widehat D_{d,p}$ here. In particular (10) alone gives only one factor of $\pi$ when this digit vanishes. Even if the Gaussian integer in (12) is nonzero, the bound $p^{10}(1+\log p)^3$ does not exclude that factor. Neither original usual-primary infinitude target has been proved.