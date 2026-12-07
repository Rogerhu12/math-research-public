# R1286. The complete norm tower at every primitive division point, both native angles and its elliptic-logarithm limit

**Proved.** For every sufficiently large inert study prime, the exact norm defect from R1281 has the same explicit nonzero valuation at all primitive points of any given division level. Every odd tame projection, including both native angles, has nonzero reduction after the proved normalization and is nonzero at all sufficiently deep levels. Its genuine norm-compatible limit has an exact mixed elliptic and algebraic logarithmic first variation.

Let $E=E_1$ over $K=\mathbf Q(\sqrt{-7})$, use the full original $\Phi_\pm$ for $E_{\pm506}$, and retain the normalized $r$, its divisor $\sum m_T[T]$, and $\mathcal J=\prod_T\Phi_\pm(Y+T)^{m_T}$ of [R1281](R1281-the-original-jacobi-quotient-its-ordered-tame-boundaries-and-the-exact-norm-defect.md). Write $N$ for the rational function norm along $[-p]$. Throughout $p$ is sufficiently large and inert, with a fixed embedding of all algebraic data. The valuation has $v_p(p)=1$. The completed algebraic coefficient field of the fixed marks is unramified outside the fixed excluded primes.

## Every primitive point, including the first division level

Put $e=\min_{T\ {\rm nontorsion}}v_p(\log_E T)$ and $H=(N\mathcal J)/\mathcal J$. R1281 shows that $F=(H-1)/p^e$ has nonzero reduction at the generic point of the special fiber. It is also regular with integral coefficients on the formal neighborhood of the origin: the translations in the norm-defect formula are at nontorsion points disjoint modulo $p$ from every old mark, and the original two-torsion translates have canceled. We have $H(0)=1$ exactly and $e\ge1$. Therefore $L=p^{-e}\log H$ on this formal disk is bounded with the same reduction $f=\bar F$. The terms of higher log degree have valuation at least $e(n-1)-v_p(n)>0$, for $n\ge2$ and odd $p$.

The rational function $f$ has at most $248\cdot4646400$ simple poles: there are 992 geometric nontorsion points in the zeros and poles of $R$ before any identifications on $E_1$, grouped into 248 four-point orbits, and one copy of the original signed divisor in the residual coefficient for each orbit. Thus the zero order of $f$ at $O$ is some positive integer $k_p$. The translations by the full two-torsion preserve $f$ up to sign. All four two-torsion points therefore have the same zero order, and inversion changes the sign of $f$. In an odd local parameter this proves
$$
       k_p \text{ odd},\qquad 1\le k_p\le288076800.
$$
For the relative Lubin–Tate parameter $z$ of the CM elliptic formal group, every primitive $Y_m\in E[p^m]$ satisfies
$$
 v_p(z(Y_m))=\frac{1}{(p^2-1)p^{2m-2}} .
$$
Indeed at height two the $[-p]$ series is Lubin–Tate for the unramified quadratic field with uniformizer $-p$ and residual $z^{p^2}$; any strict integral frame gives the same valuation. The integral coefficients of $L(z)$ before $k_p$ have valuations at least one, its coefficient at $k_p$ is a unit, and all subsequent coefficients are integral. If $p^2-1>288076800$, the unique lowest term at $Y_m$ has index $k_p$, for every $m\ge1$. Hence
$$
 v_p(\log H(Y_m))=e+\frac{k_p}{(p^2-1)p^{2m-2}}
$$
for every primitive point of every positive depth. This is a value statement on the actual division points of the study prime.

## All odd tame angles survive after exact normalization

In the integral Lubin–Tate parameter with diagonal Teichmüller action write $q=p^2$, $M=q-1$ and
$$
 e_j L(z)=M^{-1}\sum_{\zeta\in\mu_M}\zeta^{-j} L([\zeta]z).
$$
Such a parameter exists directly by averaging any integral strict parameter as $M^{-1}\sum\zeta^{-1}z([\zeta]P)$, whose derivative is one. For every odd residue $j$ modulo $M$, $e_jL$ has nonzero reduction. The proof applies to the actual rational odd function $f$ in the preceding section, with its unchanged markings.

Over $\bar{\mathbf F}_p$, choose representatives $\zeta_1,\ldots,\zeta_{M/2}$ up to sign. Let $A$ be the Zariski closure of the formal subgroup parametrized in $E^{M/2}$ by $z\mapsto([\zeta_i]z)_i$. It is a connected abelian subvariety. Indeed the kernel of formal substitution in the local coordinate ring is prime. The group law and inversion preserve the closure: separate formal substitutions in $z,w$ have dense image on the product of the two closures, because a finite family of independent power series in $z$ stays independent over the coefficient field of Laurent series in $w$. The formal subgroup identity therefore gives closure under addition and inversion. The reduced connected closed subgroup of the proper group is an abelian variety.

Every pair projection of $A$ is onto $E^2$. If its image had dimension one, both projections from that elliptic image to $E$ would be isogenies, hence there would be a relation $a[\zeta_i]+b[\zeta_j]=0$ on the formal group with $a,b\in\operatorname{End}^0(E_{\bar{\mathbf F}_p})$ nonzero. The endomorphism algebra is the supersingular quaternion algebra $B_{p,\infty}$. Its homomorphism to the rational endomorphism algebra of the formal group is injective: a nonzero isogeny does not vanish identically on a positive-dimensional formal subgroup. The fixed CM field $K$ specializes injectively and the $p$-adic closure of its integral action contains the displayed $K_p$-Teichmüller units. It follows that the global quaternion element $-b^{-1}a$ is a $K_p$-unit of ratio $\zeta_j/\zeta_i$ in the formal algebra. This ratio commutes with $K$, thus $-b^{-1}a$ lies in the centralizer of $K$ inside $B_{p,\infty}$, which is $K$. The only roots of unity of $K$ are $\pm1$. This contradicts the choice of representatives.

The coordinate pullbacks of any nonconstant rational function on $E$ consequently have independent pole divisors in the following precise sense. Above a pole in one coordinate, each irreducible component of the fiber maps onto the other elliptic coordinate. This follows from pairwise surjectivity and the fact that the connected components of a fiber are translates of the kernel's identity component. The generic point of that component avoids the finitely many other polar fibers. A linear relation of the coordinate functions can therefore contain no nonzero coefficient. Applied to $f$, the two terms at $\zeta,-\zeta$ with odd weight add with the nonzero factor two. No other cancellation is possible by this independence. This proves the claimed reduction of $e_j L$.

Let $n_{p,j}$ be its first index with unit coefficient. It satisfies $n_{p,j}\equiv j\bmod M$ and is finite. Once $Mp^{2m-2}>n_{p,j}$ the earlier valuation comparison applies to the projection itself and gives
$$
 v_p\bigl(e_j\log H(Y_m)\bigr)
   = e+\frac{n_{p,j}}{Mp^{2m-2}}
$$
for every primitive $Y_m$ at that depth. In particular this holds on both odd native Teichmüller angles $1,p$. The bound for the unprojected order $k_p$ does not bound the separate $n_{p,1},n_{p,p}$.

## The genuinely norm-compatible tame companion and the full first variation

Every fixed marked $T$ has a unique prime-to-$p$ torsion point $T^\circ$ with the same reduction. In fact the supersingular elliptic curve has no nonidentity geometric $p$-torsion, so $\bar T$ has order prime to $p$, and prime-to-$p$ division lifts uniquely étale over the local unramified coefficient ring. In particular $T^\circ$ is globally an algebraic torsion point although its order may vary with $p$. Put $\eta_T=T-T^\circ$, and choose $h$ divisible by the order of $\sigma^2$ on the finite set of reductions, with $\sigma$ arithmetic Frobenius. The identity $\sigma^2=[-p]$ on the special fiber gives $[-p]T^\circ=(\sigma^2T)^\circ$. Define
$$
 \mathcal J^\circ(Y)=\prod_T\Phi_\pm(Y+T^\circ)^{m_T}.
$$
The true norm identity of the complete old unit and this permutation imply $N\mathcal J^\circ=\mathcal J^\circ$. It is a global algebraic function with actual prime-to-$p$ torsion translates and a bounded local norm-compatible Coleman unit near the origin. Its value at the origin is one by inverse pairing. For each $j\ge1$ one has $[-p]^{jh}T=T^\circ+[-p]^{jh}\eta_T$. Consequently $N^{jh}\mathcal J\to\mathcal J^\circ$ on the formal neighborhood, with convergence uniform for the bounded coefficient norm. More precisely
$$
 \lim_{j\to\infty}(-p)^{-jh}\log\!\left(\frac{N^{jh}\mathcal J(Y)}
                                         {\mathcal J^\circ(Y)}\right)
 =
 V_p(Y):=\sum_{T\ {\rm nontorsion}}m_T\log_E(T)\,
                          (D\log\Phi_\pm)(Y+T^\circ).
$$
Indeed each $\eta_T\in E(p\mathcal O)$ is in the isometric logarithm disk. Translating a local unit by $[-p]^{jh}\eta_T$ changes it to first order by the displayed derivative multiplied by $(-p)^{jh}\log_E(T)$. In an integral parameter the terms of degree at least two have bounded coefficients for the original rational unit, and taking the ordinary logarithm on $1+p^{jh+e}\mathcal O[[z]]$ leaves a remainder of valuation at least $2(jh+e)$ at odd $p$. Replacing the formal parameter of $[-p]^{jh}\eta_T$ by its elliptic logarithm has the same first-order accuracy (or use any strict parameter and take the limit). This proves the limit without replacing any old translate.

In particular a Coleman primitive of $V_p\omega$ between two regular points $A,B$ is exactly
$$
 \sum_{T\ {\rm nontorsion}}m_T\log_E(T)
 \log_p\!\left(\frac{\Phi_\pm(B+T^\circ)}{\Phi_\pm(A+T^\circ)}\right).
$$
The first factor comes from each actual algebraic nontorsion point, and the second uses the full original elliptic unit at actual algebraic tame translates. The function $V_p$ is odd. Its reduction after division by $p^e$ is $-f$: R1281 has coefficients $p^{-e}\log_E([-p]T-\sigma^2T)$, whose first digit is $-p^{-e}\log_E(\sigma^2T)$, and one reindexes $T$ by $\sigma^2$. Thus all the exact primitive-division valuations and odd-angle first-unit indices above hold for $V_p$ as well. Both the norm defect and this mixed period have the actual old full signed divisor in their kernel. Their values do not identify them with one of the finite derivatives of the original Honda family at weight zero.
