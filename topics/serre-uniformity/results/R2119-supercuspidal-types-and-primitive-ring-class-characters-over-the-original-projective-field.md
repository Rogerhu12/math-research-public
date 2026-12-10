# Supercuspidal types and primitive ring-class characters over the original projective field

Let $E/\mathbb Q$ be non-CM and let $p>37$ be an actual exceptional prime in the nonsplit Cartan-normalizer case. By the theorem of Furio and Lombardo, the projective $p$-division field $L$ has group $T\rtimes\langle c\rangle$, where $T$ is the nonsplit projective Cartan of order $n=p+1$, and $c$ acts by inversion. The fixed field $K=L^T$ is imaginary quadratic, since complex conjugation on $E[p]$ has two different rational eigenlines and is outside the Cartan. Use an actual marking to identify $T$ with $\mathbb F_{p^2}^\times/\mathbb F_p^\times$. Fix a generator $r$ of $T$.

**Theorem (proved).** Let $\theta\in\widehat T$ have order $m>4$ and let $S$ be a subset of the prime divisors of $n$. Suppose that

$$
 m>\frac{9600}{7}\,2^{\omega(m)+|S|},
 \qquad
 n\prod_{\ell\in S}(1-1/\ell)>2 .
$$

There exist a normalized weight-two newform $f/\mathbb Q$ of trivial nebentype and exact conductor $p^2$, with tame supercuspidal inertial label $\{\theta,\theta^{-1}\}$, and an actual ring-class character $\nu$ factoring through $\operatorname{Gal}(L/K)$, such that

$$
 v_\ell(\operatorname{ord}\nu)=v_\ell(n)\quad(\ell\in S),\qquad
 \nu\ne\theta^{\pm1},\qquad
 \bigl(A_f(L)\otimes_{\mathcal O_f,\iota}\mathbb C\bigr)^\nu\ne0,\qquad
 L(f_K,\nu,1)=0 .
$$

Here $\iota$ is the coefficient embedding for the stated tame label. The same character occurs in the point and in the Rankin–Selberg value.

* For every sufficiently large $m$, with an absolute threshold, one can take $S$ to consist of the prime supporting the largest prime power $\ell^a\parallel n$. Then $\operatorname{ord}\nu\ge \ell^a\gg\log n$, since $n\mid\mathrm{lcm}(1,\dots,\ell^a)$ and $\psi(x)\ll x$.
* For every fixed $\delta>0$, if $m\ge n^\delta$, take $S$ to be all prime divisors of $n$ for all sufficiently large $p$. This gives a primitive character $\nu$ of $T$.
* If one such character has order $h$, automorphisms fixing $\theta$ give at least $\varphi(h)/\varphi(\gcd(h,m))$ different characters for the specified $\theta$. Indeed the degree of $\mathbb Q(\zeta_m,\zeta_h)$ over $\mathbb Q(\zeta_m)$ is this ratio. All arise from the same rational isogeny class $A_f$, possibly at different coefficient embeddings. In particular, for $n^\delta\le m\le n^{1-\epsilon}$ there are at least $n^{\epsilon-o(1)}$ individual primitive characters for the given $\theta$.
* For $m=n$, §5 below gives $\gg\log n$ distinct primitive inverse pairs for each fixed primitive $\theta$, as well as a more precise congruence statement. For every $f$ with a primitive $\nu$, §6 gives primitive rank at least $\varphi(n)/2$ over a single degree-$n$ projective neighbour field.

These statements apply to integral and nonintegral $j(E)$. The bounded solvable attachment theorem in this topic works with each prescribed $f$ over a field with additional marking. Here the field is the original $L$, the tame inertial label is prescribed, and the form realizing the character is allowed to vary. The result is a necessary condition for an exceptional prime. The absolute bound on $p$ remains open.

## 1. A small rational central operator

Write $G=\mathrm{PGL}_2(\mathbb F_p)$ and let $\pi_\theta$ be the finite cuspidal representation with label $\{\theta,\theta^{-1}\}$. Its character $\chi_\theta$ equals $p-1$ at the identity, $-1$ on nonidentity unipotents, zero on split regular elements, and $-\theta(t)-\theta(t)^{-1}$ on elliptic elements conjugate to $t\in T\setminus\{1\}$. This is the finite $\mathrm{GL}_2$ character formula with trivial central character. The unipotent value also follows from cuspidality: the unipotent invariants have dimension zero and all nonidentity elements of a maximal unipotent subgroup are conjugate in $G$. In particular,
$$
 \left.\pi_\theta\right|_T\ \simeq\ 
 \bigoplus_{\xi\in\widehat T,\ \xi\ne\theta^{\pm1}}\xi .
$$

Fix a primitive $m$-th root $\zeta$. In $\mathbb Z[C_m]$ form
$$
 b=\prod_{\ell\mid m}(1-u^{m/\ell}) .
$$
Its $2^{\omega(m)}$ signed terms have distinct exponents. Subsets differing at $\ell$ have exponents differing by $\pm m/\ell\bmod\ell^{v_\ell(m)}$. The Fourier transform of $b$ vanishes exactly off the primitive characters. Write $s$ for the coefficient sequence of a translate with $s(0)=0$ and $s(k)+s(-k)\ne0$ at some $k$. Indeed, there is $k$ with both $-k$ and $-2k$ outside the support once $m>3\cdot2^{\omega(m)}$. Translating by $k$ gives $s(k)=1$ and $s(-k)=0$. There is a rational functional $\lambda:\mathbb Q(\zeta)\to\mathbb Q$ satisfying $\lambda(\zeta^a)=s(a)$, integral on $\mathbb Z[\zeta]$. The map $u\mapsto\zeta$ kills exactly the rational summands of $\mathbb Q[C_m]$ for proper divisors of $m$; the Fourier support shows that the functional $u^a\mapsto s(a)$ vanishes on this kernel.

Set
$$
 z=\sum_{g\in G}\lambda\!\left(\chi_\theta(g^{-1})\right)g\ \in\mathbb Z[G].
$$
It is central and nonzero. Expressing $\lambda$ over $\mathbb C$ as a linear combination of embeddings and using character orthogonality shows that only the Galois conjugates of $\pi_\theta$ occur. Since $z$ is rational it acts nontrivially on every conjugate in this block. The equality $\lambda(1)=0$ eliminates the identity and unipotent coefficients. There are $|G|/(2n)$ nonsplit tori, and on each the sum of the absolute coefficients is at most $2(n/m)2^{\omega(m)}$. Consequently
$$
 \|z\|_1\le |G|\,2^{\omega(m)}/m .
$$
Character orthogonality to $1$ and to the determinant-square character implies that the coefficient sum on each determinant-square class separately vanishes.

## 2. The marked divisor

Let $Y/\mathbb Q$ be the compactified full-basis modular curve modulo all simultaneous scalars. A Weil pairing modulo squares labels its two geometric components. After a full pairing is fixed, the residual scalars are $\pm1$, so each geometric component is $X(p)$. The deck group on the whole $\mathbb Q$-curve is $G$. Since $\operatorname{Aut}(E)=\{\pm1\}$, the full geometric fibre above $j(E)$ is simply transitive under $G$. A choice of projective basis gives $x\in Y(L)$. On the corresponding copy of the regular bimodule the deck action and the actual Galois action commute; the latter acts from the opposite side through $T\rtimes\langle c\rangle$.

Use the integral operator
$$
 w=\prod_{\ell\in S}(1-r^{n/\ell})
$$
on the **arithmetic** side. On a $T$-character it is nonzero exactly when the character has full $\ell$-primary order for all $\ell\in S$. The signed divisor $D=w_{\rm arith}z_{\rm deck}x$ is $L$-rational and has degree zero on each component. It is nonzero as a formal divisor. On the $\pi_\theta$ block of the regular bimodule, $z$ acts as a nonzero scalar, while $w$ acts nontrivially because the number $n\prod_{\ell\in S}(1-1/\ell)$ of allowable characters is greater than the two excluded weights. Its total absolute mass satisfies
$$
 \|D\|_1\le |G|\,2^{\omega(m)+|S|}/m .
$$

## 3. Detection modulo torsion at 5

Use $q=5$. The curve $Y$ has good reduction at $q$, and its Picard variety $J=\mathrm{Pic}^0_{Y/\mathbb Q}$ is geometrically the product of the Jacobians of the two components, with their natural descent. The quadratic field of definition of the geometric components, cut out by the cyclotomic determinant modulo squares, lies in $L$.

The absolute ramification index of any completion of $L$ at $5$ is at most $3$. In the potentially good case inertia acts on $E[p]$ through automorphisms of the good special fibre. In characteristic $5$ these automorphism groups are cyclic of order $2,4$, or $6$, and $[-1]$ vanishes in the projective action. In the potentially multiplicative case the Tate representation is unipotent on inertia up to scalar quadratic twist. The residual normalizer has order prime to $p$, so the unipotent part is trivial. Thus $e<q-1$. Reduction on $J(L)_{\mathrm{tors}}$ is injective. Indeed prime-to-$q$ torsion injects at good reduction, and the formal group logarithm is injective on maximal-ideal points when all coordinates have valuation greater than $1/(q-1)$, with $v_q(q)=1$.

Fix a prime above $q$ and an arithmetic Frobenius lift $\sigma$ in its decomposition group. On the full projective modular curve the Eichler–Shimura congruence gives
$$
 T_q={\rm Frob}_q+q\,{\rm Frob}_q^{-1}
$$
on the geometric points of the reduced Picard variety. The diamond in the second term is a scalar and acts trivially. This equality is on the entire two-component model; both terms interchange the components when $q$ is nonsquare modulo $p$. The action of $\sigma$ on reductions of $L$-points is arithmetic Frobenius. It follows by injectivity of reduction on torsion that $T_q-\sigma-q\sigma^{-1}$ annihilates $J(L)_{\mathrm{tors}}$.

On the formal divisor $D$, the $T_q$ part is supported on $q$-isogenous neighbours. These have $j$-invariants different from $j(E)$, since a prime-degree self-isogeny contradicts $\mathrm{End}(E)=\mathbb Z$. On the original fibre the image is $-(\sigma+q\sigma^{-1})D\ne0$, since $\sigma$ has finite order and $\sigma^2+q$ is invertible on its permutation representation in characteristic zero. Thus $U=(T_q-\sigma-q\sigma^{-1})D$ is a nonzero formal divisor. Each summand takes componentwise degree-zero divisors to componentwise degree-zero divisors, even when components are interchanged. Its positive part satisfies
$$
 \deg U_+\ \le (q+1)\|D\|_1\ <\ \frac{7|G|}{1600}.
$$
Here $T_q$ has degree $q+1$, and positive mass is half the total absolute mass for a degree-zero divisor. Each component has geometric gonality at least $(7/800)[\mathrm{PSL}_2(\mathbb Z):\overline{\Gamma(p)}]=7|G|/1600$ by Abramovich. A nonzero principal divisor on a component has positive degree at least this gonality. Hence $U$ is nonprincipal on at least one component and $[D]\in J(L)$ has infinite order.

## 4. Identification of the automorphic and arithmetic factors

The projection from the original degree-zero fibre divisors to $J(L)\otimes\mathbb C$ commutes with deck and Galois actions. In each constituent of deck label $\theta'$, the arithmetic torus labels of the original fibre belong to $\widehat T\setminus\{(\theta')^{\pm1}\}$ by the regular bimodule and §1. This remains true in its image. Select a nonzero simultaneous deck and arithmetic summand of $[D]$; the operator $w$ retains only the required full primary orders. Decompose this summand by the commuting Hecke operators prime to $p$. The resulting point is nonzero for some Hecke eigensystem. Simultaneous coefficient conjugation sends the resulting triple $(f',\theta',\nu')$ to one with the originally specified $\theta$; it transports $\nu'$ by the same automorphism.

For the identification with $A_f$, use the adelic weight-two Eichler–Shimura decomposition for the compact level $U_v=\mathrm{GL}_2(\mathbb Z_v)$ away from $p$, and $U_p=\mathbb Z_p^\times(1+pM_2(\mathbb Z_p))$. For an auxiliary coefficient prime $\lambda\nmid p$, the Tate module of $J$ after extension of coefficients decomposes as the sum of the two-dimensional representations of the $f$'s tensored with the finite-dimensional spaces $\pi_{f,\mathrm{fin}}^U$. In each summand the independent deck action is on the latter space and the arithmetic action on the Tate module of $A_f$. The decomposition, or equivalently Faltings' isogeny theorem and the prime-to-$p$ Hecke projectors, gives this factorization up to isogeny over $\mathbb Q$. In particular a nonzero point summand gives a nonzero $\nu$-component of $A_f(L)$ at the indicated coefficient embedding. Compact invariance away from $p$ makes the form unramified there. Scalar-unit invariance at $p$ gives a central character unramified at every finite place, hence globally trivial in the weight-two normalization over $\mathbb Q$. The inflated regular finite cuspidal representation of $\mathrm{GL}_2(\mathbb F_p)$ is the depth-zero supercuspidal type for the unramified quadratic extension of $\mathbb Q_p$, with conductor exponent exactly two. Its finite inertial character is $\{\theta,\theta^{-1}\}$. Thus $f$ has exact conductor $p^2$.

This $f$ is non-CM. A CM inducing quadratic field would have discriminant dividing $p^2$, and would therefore ramify at $p$. For the given depth-zero parameter the projective rotation subgroup has order $m/\gcd(m,2)>2$. It is the unique cyclic index-two subgroup of this dihedral image, and its preimage cuts out the unramified quadratic extension of $\mathbb Q_p$. A ramified quadratic inducing field would give a second cyclic index-two subgroup or the same quadratic extension; neither is possible.

The character $\nu$ is anticyclotomic. Transfer from the dihedral quotient to $T$ sends a rotation to its product with its inverse and an outside element to its square, hence is trivial. By class field functoriality $\nu$ is trivial on $\mathbb A_\mathbb Q^\times$. A finite-order such character factors through a ring class group of $K$: choose $c_0$ divisible sufficiently deeply by its conductor, so $\widehat{\mathcal O}_{c_0}^\times=\widehat{\mathbb Z}^{\,\times}(1+c_0\widehat{\mathcal O}_K)$ locally at primes dividing $c_0$, and use unramifiedness elsewhere. Nekovář's Theorem A′ applied to $A_f/\mathbb Q$ gives finiteness of the $\nu$- and $\nu^{-1}$-point components if $L(f_K,\nu,1)\ne0$. For non-CM $f$ a positive density of auxiliary coefficient primes admits the element in conditions (A1′)–(A3′); the conductor of $\nu$ may share primes with the level of $f$, as in §0.12 of the paper. Point components can be computed over $L^{\ker\nu}$ by averaging over $\ker\nu$. Thus the nonzero component above forces $L(f_K,\nu,1)=0$. This argument does not determine the root number.

## 5. Primitive phases when $\theta$ is primitive

Let $m=n$ and $\theta(r)=\zeta_n$. For each fixed $c_1<1/\log 4$ and all sufficiently large $p$, more than $\lfloor c_1\log n\rfloor$ distinct inverse pairs of primitive characters occur for this specified $\theta$, allowing the realizing $f$ to vary.

Before rationalization use the cyclotomic central sum $Z_\theta=\sum_g\chi_\theta(g^{-1})g$. To exclude an arbitrary list $B$ of $b$ inverse pairs of exponents, use the commuting arithmetic polynomial
$$
 P_B(r)=\prod_{a\in B}\left(r^2-(\zeta_n^a+\zeta_n^{-a})r+1\right).
$$
Take $w$ for all primes dividing $n$. In the $\pi_\theta$ matrix block the formal vector $W_B=Z_\theta P_B(r)wx$ is nonzero provided $\varphi(n)>2b+2$. Indeed, at least one primitive weight is outside both $B$ and the two weights missing from $\pi_\theta|_T$.

Let $\lambda_j$ range over the rational functionals given by **all** translates of the sequence in §1, now including translates with $\lambda_j(1)\ne0$. They span $\operatorname{Hom}_{\mathbb Q}(\mathbb Q(\zeta_n),\mathbb Q)$ since the Fourier transform of $b$ is nonzero on every primitive character. Therefore some coefficientwise specialization $\lambda_j W_B$ is a nonzero integral divisor. Only the simultaneous conjugates of the original deck and arithmetic labels can occur after specialization. Upon transporting one back to $\theta$, a choice of the conjugation fixing the unordered label can at most replace every exponent by its negative. This preserves the excluded inverse pairs.

For any monomial coefficient $\zeta_n^u$ arising in the polynomial expansion, the elliptic coefficients of $\lambda_j(\zeta_n^u Z_\theta)$ are a sum of two translates of the coefficient sequence. Their total absolute mass is at most $|G|2^{\omega(n)}/n$ as in §1. At the identity and all nonidentity unipotents the contribution is at most $(p-1)+(p^2-1)<2p^2$. On each determinant class the sum is still zero by the character orthogonality for $\zeta_n^u Z_\theta$. There are at most $4^b$ signed monomials in $P_B$, counting multiplicity, and at most $2^{\omega(n)}$ in $w$. Thus
$$
 \|\lambda_j W_B\|_1 \ \le\
 |G|\,4^b2^{\omega(n)}
 \left(\frac{2^{\omega(n)}}{n}+\frac{2p^2}{|G|}\right).
$$
As $2^{\omega(n)}=n^{o(1)}$ and $\varphi(n)=n^{1-o(1)}$, this is $o(|G|)$ for $b\le c_1\log n$, and the required inequality on $\varphi(n)$ holds eventually. Sections 3–4 now force an actual point and central zero outside any proposed list of that size. Taking the list of realized inverse pairs proves the assertion.

There is a complementary congruence statement. For $d\mid n$ and $a\in(\mathbb Z/d)^\times$ use
$$
 H_{a,d}=\sum_{j=0}^{d-1}\zeta_d^{-aj}r^{jn/d},
 \qquad\zeta_d=\theta(r)^{n/d}.
$$
On the $\theta$-block this retains precisely the weights satisfying $\nu(r^{n/d})=\zeta_d^a$. Such weights already have full primary order for primes dividing $d$. Use $w$ only for primes dividing $n$ but not $d$. Each residue class has $\varphi(n)/\varphi(d)$ primitive lifts. If this exceeds $2$, there is one other than $\theta^{\pm1}$. Rationalizing the resulting nonzero vector with a translated functional gives the mass bound
$$
 |G|\,d\,2^{\omega(n)-\omega(d)}
 \left(\frac{2^{\omega(n)}}{n}+\frac{2p^2}{|G|}\right).
$$
If six times the factor after $|G|$ is less than $7/1600$, §§3–4 give an actual point and central zero in every indicated residue class. Simultaneous conjugation back to the unordered $\theta$-label could change $a$ to $-a$; the arithmetic dihedral action exchanges $\nu$ and $\nu^{-1}$ on the same $A_f$ at the same coefficient embedding, giving either orientation. Hence at least $\varphi(d)$ distinct primitive characters occur (at least $\varphi(d)/2$ inverse pairs if $d>2$).

## 6. Rank and analytic order in a single original neighbour field

Let $c$ now be complex conjugation, and let $C$ be either one of the two lines of $E[p]$ fixed by $c$. The rotation group acts simply transitively on all $n$ lines. The stabilizer of $C$ in the dihedral group is $\langle c\rangle$. All $j(E/C')$ are distinct: two equal quotients would give a degree-$p^2$ endomorphism of $E$, necessarily $\pm[p]$; cancelling the quotient isogeny in the associated Hom space then identifies its two kernels. Consequently $F=\mathbb Q(j(E/C))=L^{\langle c\rangle}$ has degree $n$ and has the given real embedding.

Suppose that $A_f$ occurs with any primitive $\nu$ as above, even for a nonprimitive $\theta$. Write $H=\mathbb Q(f)$ and $C_n=\mathbb Q(\zeta_n+\zeta_n^{-1})$. Put $D_n=\mathrm{Gal}(L/\mathbb Q)$, of order $2n$. The rational central projector onto all primitive rotation weights commutes with $D_n$. It annihilates $A_f(F')\otimes\mathbb Q$ for every proper $F'\subsetneq F$, since $\mathrm{Gal}(L/F')$ contains $c$ and a nonidentity rotation and every primitive weight is faithful on $T$. The simultaneous conjugates of a nonzero labelled pair $(\iota,\{\nu,\nu^{-1}\})$ give exactly $[HC_n:\mathbb Q]$ distinct pairs of coefficient embeddings and primitive inverse pairs. Complex conjugation $c$ interchanges the two distinct inverse weights while commuting with $H$. Each pair contributes at least one dimension in the $c$-fixed primitive part. Therefore
$$
 \dim_{\mathbb Q}
 \frac{A_f(F)\otimes\mathbb Q}
 {\displaystyle\sum_{\mathbb Q\subseteq F'\subsetneq F}A_f(F')\otimes\mathbb Q}
 \ \ge\ [HC_n:\mathbb Q]\ \ge\ \varphi(n)/2 .
$$
After clearing a denominator, a nonzero $c$-fixed vector in the primitive part yields a point of infinite order over $F$ whose stabilizer modulo torsion is precisely $\langle c\rangle$.

This also gives a lower bound on the analytic order, independently of BSD. Every primitive inverse pair appears once in the permutation representation $\mathrm{Ind}_{\langle c\rangle}^{D_n}1$, via the two-dimensional summand $\mathrm{Ind}_T^{D_n}\xi$. This follows from Frobenius reciprocity because a reflection has trace zero and fixed dimension one in this summand. Artin formalism therefore identifies the associated primitive factor of the Hasse–Weil $L$-function over $F$ as
$$
 L_{\rm prim}(A_f/F,s)
 =
 \prod_{\iota':H\hookrightarrow\mathbb C}
 \ \prod_{\substack{\{\xi,\xi^{-1}\}\subset\widehat T\\ \operatorname{ord}\xi=n}}
 L\bigl((f^{\iota'})_K,\xi,s\bigr).
$$
Each factor is holomorphic at $s=1$, and §4 gives vanishing for each of the $[HC_n:\mathbb Q]$ conjugate pairs. Hence
$$
 \operatorname{ord}_{s=1} L_{\rm prim}(A_f/F,s)\ \ge\ [HC_n:\mathbb Q].
$$
For a single prescribed coefficient embedding the corresponding bound is $[HC_n:H]$. The primitive factors for different pairs are counted with their natural representation-theoretic multiplicity in the Hasse–Weil product.

Finally suppose $\theta$ is primitive. Form the rational quotient $B$ of $J_0(p^2)^{\mathrm{new}}$ obtained as the product of the rational newform factors of primitive supercuspidal inertial label, once per rational isogeny class. If $b_0$ primitive inverse pairs occur for the fixed $\theta$, they lie in disjoint simultaneous Galois orbits of labelled coefficient embeddings and arithmetic inverse pairs: an automorphism fixing $\{\theta,\theta^{-1}\}$ acts as $\pm1$ on all primitive characters of $T$. Each orbit contains at least $\varphi(n)/2$ pairs. Both the primitive rank of $B(F)$ modulo points from proper subfields and the analytic order of $L_{\rm prim}(B/F,s)$ are therefore at least $b_0\varphi(n)/2$. Section 5 permits $b_0>\lfloor c_1\log n\rfloor$ for any fixed $c_1<1/\log4$ at all sufficiently large $p$, as well as the congruence bounds there.

**Dual consequence.** For any *specified* primitive character $\nu_0$ of $T$, the same $B$ has at least $b_0$ distinct complex newforms of distinct primitive tame inverse labels with a genuine $\nu_0$-point component and $L(f_K,\nu_0,1)=0$. Indeed write the pairs at the fixed $\theta$ as $\{\theta^{a_i},\theta^{-a_i}\}$ with $a_i$ units distinct modulo sign. Send $\theta^{a_i}$ to $\nu_0$ by a coefficient automorphism. The resulting tame labels are $\{\nu_0^{a_i^{-1}},\nu_0^{-a_i^{-1}}\}$, distinct as claimed. Thus the product over the complex newforms of $B$ with this single twist has order at least $b_0$ at one.

## Related results in this topic

* [Nearly linear Hecke rank in every actual quadratic orientation at once](R2119-nearly-linear-hecke-rank-in-every-actual-quadratic-orientation-at-once.md) gives total Hecke-rank bounds for quadratic orientations of the original point. It leaves the individual regular supercuspidal inertial label and the faithful rotation characters unresolved.
* [Every large-order principal type on the original marking](R2119-every-large-order-principal-type-on-the-original-marking.md) handles characters of the split torus. Here the type is induced from the unramified quadratic extension at the exceptional prime, and the restriction of its finite cuspidal representation to the actual nonsplit torus omits exactly two weights.
* [Every specified Hecke system on a bounded solvable attachment of the original marking](R2119-every-specified-hecke-system-on-a-bounded-solvable-attachment-of-the-original-marking.md) accommodates each prescribed newform by adjoining fixed additional marking. The theorem above uses the original projective field and retains the actual rotation character. Its quantifier specifies the inertial type and allows the realizing eigenform to vary.
* [A uniform small-divisor theorem for the original marking by Hecke at five](R2119-a-uniform-small-divisor-theorem-for-the-original-marking-by-hecke-at-five.md) supplies the corresponding geometric detection principle for its marking. Section 3 gives the two-component projective-basis version needed here.

## References

* L. Furio and D. Lombardo, [Serre’s uniformity question and proper subgroups of the nonsplit Cartan normalizer](https://arxiv.org/abs/2305.17780) (2023).
* D. Abramovich, [A linear lower bound on the gonality of modular curves](https://arxiv.org/abs/alg-geom/9609012) (1996).
* J. Rouse, A. Sutherland and D. Zureick-Brown, with an appendix with J. Voight, [$\ell$-adic images of Galois for elliptic curves over $\mathbb Q$](https://jvoight.github.io/articles/RSZB-ellAdicImages-arxiv-7.pdf) (2022), Remark 2.3.4, Example 6.1.3 and Appendix A, in particular Theorem A.7, on determinant components and the corresponding Jacobian decomposition.
* J. Weinstein, [Hilbert modular forms with prescribed ramification](https://arxiv.org/abs/0801.4416) (2009), §2, in particular the proof of Lemma 2.2, on finite types and the conductor-two supercuspidal label.
* J. Nekovář, [Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf) (2012), Theorem A′ and §§0.10–0.12.
