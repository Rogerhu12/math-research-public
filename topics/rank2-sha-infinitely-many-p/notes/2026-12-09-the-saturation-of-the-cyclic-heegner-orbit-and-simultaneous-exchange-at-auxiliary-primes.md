# The saturation of the cyclic Heegner orbit and simultaneous exchange at auxiliary primes

Fix one of $E:y^2=x^3+225$ and $E:y^2+y=x^3+x^2-2x$, of conductor $N$. These curves have rational and analytic rank two and root number $+1$. Fix one imaginary quadratic field $F$ from [the fixed-field construction](2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md). It has odd discriminant prime to $N$, units $\{\pm1\}$, all primes dividing $N$ split, and the quadratic twist $E^F$ has analytic rank one. In particular $E(F)^-$ has rank one and its usual primary Selmer corank is one at every odd prime by Gross–Zagier and Kolyvagin. Both the curve and the field below stay fixed while the two kinds of primes vary.

For every rational prime $q$ inert in $F$ and prime to $N$ define one positive integer $L_q$ from actual points on $E$. We prove that, outside a fixed finite set of the ordinary primes $p$ split in $F$, the prime divisors of the $L_q$ are precisely the study primes with finite usual primary group. For the first curve one can restrict $q$ to primes also inert in its CM field. In addition, any finite collection of already occurring study primes recurs simultaneously with arbitrarily prescribed lower bounds for the exponents of these same integers, on a positive-density set of auxiliary primes.

## The integral orbit

Use the modular parametrization $X_0(N)\to E$ normalized at infinity, and the corresponding Heegner points $P[1]$ and $P[q]$ in the ring class fields $H=F[1]$ and $H_q=F[q]$. The extension $H_q/H$ is cyclic of order $m=q+1$; choose its generator $\sigma$. For $\delta\in\operatorname{Gal}(H/F)$ choose lifts $\widetilde\delta\in\operatorname{Gal}(H_q/F)$. In the free abelian group $M=E(H_q)/E(H_q)_{\rm tors}$ put
$$
 y=\sum_\delta\widetilde\delta P[q],\qquad
 D=\sum_{a=0}^{m-1}a\sigma^a,\qquad t=\sigma-1,\qquad
 d_q=\gcd(m,a_q(E)).
$$
Define $L_q$ as the order of $Dy$ in $M/d_qM$, with the zero class of order one. This definition includes $a_q=0$, when $d_q=m$.

The relation $tD=m-N_G$, $N_G=\sum_{a<m}\sigma^a$, and the norm relation $N_GP[q]=a_qP[1]$ show that changing the lifts leaves $Dy$ unchanged modulo $d_qM$. Changing the generator to $\sigma^u$ for $u$ invertible modulo $m$ multiplies $D\bmod m$ by $u^{-1}$. The order is independent of both choices. Since $L'(E/F,1)=0$, the trace of $P[1]$ to $F$ is torsion. In particular $N_Gy=0$ in $M$.

Set $B=\mathbf Z[\sigma]y$, $\overline B=(\mathbf Q B)\cap M$ and $C_q=\overline B/B$. Write $f_q$ for the minimal monic annihilator of $y$ under $\sigma$, with $f_q=1$ for $y=0$. It is a product of distinct $\Phi_d$ for $d\mid m$, $d>1$. Since $f_q$ is monic, polynomial division identifies $B$ integrally with $\mathbf Z[X]/(f_q)$. Thus $B/tB$ is cyclic of order $f_q(1)$ with generator the image of $y$. Acting by $t$ on the saturation sequence gives
$$
 0\longrightarrow C_q[t]\longrightarrow B/tB
   \longrightarrow \overline B/t\overline B
   \longrightarrow C_q/tC_q\longrightarrow0.
$$
Here $t$ is injective on $\overline B$, by the norm-zero condition. More precisely, for an integer $k$, $kDy=mz$, $z\in M$, implies $N_Gz=0$ and $tz=ky$. On the rational norm-zero part $t$ is invertible, and its inverse preserves $\mathbf QB$, so $z\in\overline B$. Conversely $tz=ky$ for $z\in\overline B$ gives $mz=kDy$ by applying $D$. Consequently
$$
 b_q:=\frac{f_q(1)}{\#C_q[t]}=\operatorname{ord}_{M/mM}(Dy),
 \qquad
 L_q=\frac{b_q}{\gcd(b_q,m/d_q)}.                                      \tag{1}
$$
For the second equality, reduce a vector of a free abelian group from modulus $m$ to its divisor $d_q$, or take its primitive coordinates. The numerator $f_q(1)$ counts one factor $r$ for each active order $r^j$, with $r$ prime, $j\ge1$. The factor $C_q[t]$ measures the precise loss from saturation inside the Mordell–Weil group. The possibly choice-dependent $f_q,b_q$ in (1) give the same $L_q$.

## Comparison with the original Kolyvagin class

Take $p>3$ of good ordinary reduction split in $F$. Exclude finitely many primes dividing the fixed discriminants, isogeny and Tamagawa factors, the index of a chosen nontorsion $S\in E(F)^-$ in its free rank-one lattice, and the exceptional primes in the adelic images of these fixed curves. In the CM case the image over the CM field is open in the full adelic Cartan, and complex conjugation exchanges its two characters; in the other case use Serre's open image theorem. After these exclusions $E[p]$ is irreducible over $G_{\mathbf Q}$ and $G_F$. Indeed, a ramified prime of $F$ away from $Np$ gives disjointness of $F$ and the torsion field. The same argument applies to any finite set of retained study primes and their simultaneous torsion field. The commutator in the residual image has no nonzero fixed vector: it contains $\mathrm{SL}_2(\mathbf F_p)$ in the non-CM case, and in the CM case it contains the norm-one Cartan (in particular $-1$). Hence $E(H_q)[p]=0$ for all $q$, as $H_q/F$ is abelian.

Let $e=v_p(d_q)>0$. The construction of the original class $\kappa_{q,e}\in H^1(F,E[p^e])$ restricts to the Kummer image of $Dy$ over $H_q$. This is the raw derivative of [Burungale–Castella–Grossi–Skinner, (1.3)–(1.4) and immediately following](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf). The restriction is injective since $E(H_q)[p]=0$, and the unrestricted point group modulo $p^e$ agrees with $M/p^eM$. Its order is therefore $p^{v_pL_q}$. The maximum allowed coefficient exponent in that construction is exactly $e$.

Theorem A and Corollary A of the same paper apply, including their $p>3$ irreducible case. The hypotheses on $F$, the ordinary and split hypotheses, and residual irreducibility have just been fixed; the torsion condition follows from $E(F)[p]=0$. The two usual coranks over $F$ are $2+s_p$ and $1$, where $s_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. The minimal number of auxiliary prime factors at which a nonzero original class occurs is thus $1+s_p$. We have proved
$$
 \Sha(E/\mathbf Q)[p^\infty]\text{ finite}
       \quad\Longleftrightarrow\quad p\mid L_q\text{ for some }q.       \tag{2}
$$
Neither primitivity modulo $p$ nor triviality of the primary group is required. The term $q=p$ cannot occur because $p$ splits in $F$.

## Exchanging several study primes with their full depths

Let $\mathcal P$ be any finite set of eligible study primes for which (2) holds. For each $p\in\mathcal P$ take any witness $q_p$ and write
$$
 e_p=v_p d_{q_p},\qquad r_p=v_pL_{q_p}>0,\qquad h_p=e_p-r_p .
$$
For any prescribed $k_p\ge e_p$ there is a positive-density Chebotarev set of primes $\ell$, outside all the fixed and chosen primes, such that, simultaneously,
$$
 e_{\ell,p}:=v_p(d_\ell)\ge k_p,\qquad
 v_p(L_\ell)\ge e_{\ell,p}-h_p.                                       \tag{3}
$$
For $E:y^2=x^3+225$ these $\ell$ are inert in both quadratic fields, so $a_\ell=0$ and $d_\ell=\ell+1$.

To prove this, set $T_p'=E[p^{e_p}]$, let $B_0=F(E[\prod_{p\in\mathcal P}p^{k_p}])$, and fix complex conjugation $c$. On $G_{B_0}$ evaluate the two global classes $u_p=\kappa_{q_p,e_p}$ and $v_p'=\delta_{p^{e_p}}(S)$. Their restrictions are homomorphisms of exact orders $p^{r_p}$ and $p^{e_p}$. For the injectivity used here the finite torsion image over $F$ has a simultaneous central scalar $-I$ on all the selected torsion factors, by the adelic image assertions above. The first cohomology of that finite image with coefficients $T_p'$ vanishes by the central-element argument. The exact order of $u_p$ was just calculated, and $S$ is primitive at $p$.

Their combined evaluation image in $T_p'\oplus T_p'$ is
$$
                   p^{e_p-r_p}T_p'\ \oplus\ T_p'.                    \tag{4}
$$
Indeed $u_p,v_p'$ have opposite complex-conjugation signs $+,-$. For Heegner classes the sign at an index with $j$ prime factors is $\epsilon(E)(-1)^{j+1}$; see [Wei Zhang, (3.23)–(3.24) and the following paragraph](https://math.mit.edu/~wz2113/math/online/Kconj.pdf). The automorphism of $B_0$ trivial on the torsion field and nontrivial on $F$ separates the two summands of the joint image by the integral idempotents $(1\pm c')/2$. On evaluation it acts by the respective signs since its torsion action is the identity. Each individual image of exact order $p^a$ lies in $p^{e_p-a}T_p'$ and fills its residual quotient by irreducibility, then fills that whole module by Nakayama. The finite abelian joint image over all $p$ contains the direct product in (4), by primary decomposition.

Choose $g\in G_{B_0}$ whose first evaluation is a generator of the order $p^{r_p}$ submodule of the $c$-positive line and whose second is a generator of the full $c$-negative line, for every $p$. On a finite Galois extension splitting all these homomorphisms impose Frobenius $cg$ up to conjugacy. The resulting primes $\ell$ are inert in $F$. Their action on all $p^{k_p}$-torsion is conjugate to $c$, giving $e_{\ell,p}\ge k_p$. In the CM case conjugation is nontrivial on the CM field, which the division field at a sufficiently large chosen $p$ contains. Over $F$ the local Frobenius is $(cg)^2$. In evaluating the sign-$\epsilon$ homomorphism it gives $(1+\epsilon c)$ times its value on $g$. The two unramified localizations at $\ell$ consequently have exact orders $p^{r_p}$ and $p^{e_p}$.

Fix one selected $p$ and work at coefficient exponent $e_p$. The class $w=\kappa_{q_p\ell,e_p}$ has negative sign. Its singular evaluation at $\ell$ has the same order $p^{r_p}$ as the finite evaluation of $u_p$ there. This is the raw point finite–singular relation [Howard, Proposition 1.7.4](https://doi.org/10.1112/S0010437X04000569). The intervening automorphism, given using the two Frobenius lines of the reduced elliptic curve, preserves orders even if the local group orders exceed the coefficient exponent. The proof of this local statement uses the original norm and reduction formulas. Its use here requires no surjectivity of the residual representation. At either auxiliary prime the finite and transverse groups are exact duals, and each sign eigenspace on each side is free of rank one. Indeed the finite group is the two-dimensional torsion evaluated at the square of Frobenius, and singular evaluation at a norm-one tame generator changes the conjugation sign. The Weil–Tate invariant is conjugation invariant, so these two groups pair perfectly on matching signs. These statements also follow from Howard, Propositions 1.1.7 and 1.1.9.

Thus the local pairing of $w$ and $v_p'$ at $\ell$ has exact order $p^{r_p}$ because the negative finite localization of $S$ is primitive. Outside $q_p,\ell$ both satisfy the usual self-dual local conditions, including at $p$; fixed bad primes with Tamagawa divisibility have been excluded. Global reciprocity makes their pairing at $q_p$ the negative of the one at $\ell$. In particular the singular localization of $w$ at $q_p$ has order at least $p^{r_p}$. Apply the same original finite–singular relation there, now to $\kappa_{\ell,e_p}$: its finite localization at $q_p$ has order at least $p^{r_p}$. This gives the same lower bound for its global order.

The reduction of $\kappa_{\ell,e_{\ell,p}}$ to exponent $e_p$ is $\kappa_{\ell,e_p}$ by the definition with the same raw point. The natural inclusion from exponent $e_p$ to exponent $e_{\ell,p}$ is injective on $H^1(F,-)$ since $E(F)[p]=0$. Its composite with reduction multiplies the full class by $p^{e_{\ell,p}-e_p}$. The bound at exponent $e_p$ therefore proves (3).

It follows that any finite set of already occurring prime powers can divide a single $L_\ell$. For the CM curve (2) holds with the search restricted to primes inert in both fields. The cross-prime question remaining after (1)–(3) is whether infinitely many *distinct* eligible primes occur in these saturated cyclic-orbit indices. Increasing the power of one already occurring prime in (3) imposes no lower bound on the number of distinct primes.
