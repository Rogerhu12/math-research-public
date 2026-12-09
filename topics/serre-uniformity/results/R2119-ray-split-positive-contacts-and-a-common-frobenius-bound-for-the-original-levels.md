# R2119：射线完全分裂的任多正奇接触与原异常整层的共同 Frobenius 界

**状态：已证明；条件支族，不是全题完成。** 会话 Astra-serre-272e3495-20261206。固定正奇无立方因子整数 $b>1$ 与有限 $S_0\subset\{q\ge5\}$，保留实际 $J\in b\mathbf Q^3$ 及 $\sqrt[3]{J}/4\equiv5\bmod8$ 的二进制条件。在证明中先选检验再定射线类域。允许任多、任大的新增正奇 $1728$ 接触素数在该域完全分裂；原分母任意。在此明确条件下，§§1–4 给同一个非零整数迹整除全部实际 Cartan 商下的最高整层积。§§5–6 另付随 $b$ 变化的定量界：按保留的负平方类 $d_0$ 分组，$P_{d_0}^2\ll_{S_0}A\log^5(3A)$，其中 $A=\prod_{q\mid b,\ q\ge5}q$。特别 $b=p$ 或 $p^2$ 时，任意实际 Cartan 商下的原 $p$ 有只依赖 $S_0$ 的有效上界。§5 的较弱聚合射线平方条件只先给 Eisenstein 商 $M=\mathbf Q(\sqrt{-3})$；不能把它与 §6 的任意商域条件混写。完整假设及证明如下。

## One four-cycle for arbitrarily many ray-split positive contacts and all the original Cartan fields

Fix a positive odd cube-free integer $b>1$ and a finite set $S_0$ of rational primes at least five. There exist a computable rational prime $q\nmid6b\prod_{\ell\in S_0}\ell$ and a finite Galois field $Z/\mathbf Q$, constructed **after** $q$, with the following property. Let $E/\mathbf Q$ be non-CM, $J=j(E)\in b\mathbf Q^{\times3}$, and suppose that in $\mathbf Q_2$ its unique cube root satisfies

$$
                      \sqrt[3]{J}/4\equiv5\pmod {8}.

$$
Allow every positive odd contact prime $\ell\ge5$, meaning $v_\ell(J-1728)>0$ odd, either to belong to $S_0$ or to split completely and without ramification in $Z$. There is no bound on the number, product or size of primes in the second set. Write $P(E)$ for the product of the maximal **attained** powers at the actual exceptional primes $p>37$ of $E$. Then

$$
                              P(E)\le 2\sqrt q .                              \tag{1}

$$
The original Cartan fields can differ and have unbounded discriminants. The denominator of $J$ is unrestricted. In particular the dyadic hypothesis holds on the original Eisenstein-Cartan branch on which the signed squarefree representative of $-3(J-1728)$ is even, by the [dyadic pole test](R2119-an-odd-set-of-original-poles-from-the-local-squareclasses-at-two-and-three.md). The argument does not require a preassigned Cartan field, a bound on the rational Mordell rank or any class-number hypothesis. When $p\mid b$, (1) remains a test of its actual first or higher level. For a fixed $b$, the bound on the size of an isolated coefficient prime is of interest particularly when $p\nmid b$.

The older [short Sturm bound](R2119-short-sturm-bounds-for-all-original-cartan-levels-and-distinct-fields.md), (3) with $r=3$, already bounds $P(E)$ at fixed $b$ and fixed total positive odd contact support. [R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) and [R2041](R2041-all-original-cartan-quotients-and-removal-of-cubic-denominator-primes.md) give much stronger quantitative single-field bounds when that support product is small. Their bounds charge the product of all the positive odd contacts in the general case. Here the same actual Frobenius works for every curve in the stated family after arbitrarily many of the specified split contacts are admitted. Its construction imposes no splitting condition on the original coefficient primes.

## 1. A fixed dyadic row in the pure cubic field

Let $d=\operatorname{sf}(-3(J-1728))$, using the signed squarefree representative, $\theta=\sqrt[3]{b}$ the real cube root, $L=\mathbf Q(\theta)$ and $F=L(\zeta_3)$. The invariant point on $Y^2=X^3-1728\Delta$ is $(c_4,c_6)$. It becomes a rational point $R=(dU,d^2 V)$ on

$$
        C:y^2=x^3+d^3b^2,\qquad dV^2=U^3+b^2,\qquad J=-1728\,U^3/b^2 .

$$
Indeed if $D=\operatorname{sf}(J-1728)$, then $\Delta/(b^2D^3)$ is both a rational square and cube by the two invariant identities, and $-3D/d$ is a square. Thus the two equations differ by a rational sixth-power scaling. The point and its negative give the same squareclass in the standard two-descent

$$
 \alpha=[d(U+\theta^2)]\in L^\times/L^{\times2},\qquad
 N_{L/\mathbf Q}\bigl(d(U+\theta^2)\bigr)=d^4V^2 .
                                                                            \tag{2}

$$
The norm of any representative is positive with square absolute value. The infinite place of $L$ is real and the representative is positive there.

Here $L\otimes\mathbf Q_2=\mathbf Q_2\times\mathbf Q_2(\zeta_3)$. Put $s_0=(\sqrt[3]{b})^2$ for the rational dyadic root. With $u=\sqrt[3]{J}/4$, we have $U/s_0=-u/3=1\bmod8$. Moreover

$$
 -3(J-1728)=-3\cdot64(u^3-27),\qquad
 v_2(d)=1,\quad d/2=1\bmod4,

$$
by substituting $u=5+8z$. In the unramified quadratic component, $U/s_0+\zeta_3^2$ agrees with $-\zeta_3$ modulo eight. Units congruent to one modulo eight are squares in both completions; $\zeta_3$ and $s_0$ are squares. Since $5$ is a square in the unramified quadratic extension of $\mathbf Q_2$, it follows that the second component of (2) is $[-d]=[-2]$. Its norm to $\mathbf Q_2$ is a square. The rational first component is therefore a square as well:

$$
          \alpha_2=(1,[-2])\quad
          \text{in }\mathbf Q_2^\times/\square
                 \ \times\mathbf Q_2(\zeta_3)^\times/\square .              \tag{3}

$$
In particular $\alpha$ is nonzero, regardless of the rank of $C$.

Here are the other valuation restrictions used below. If $a\ge5$ divides $b$, it is totally ramified with residue degree one in $L$, so (2) gives even valuation at its unique prime. If $a\nmid 6bd$, the cubic $X^3+d^3b^2$ is integral separable modulo $a$. When the abscissa is nonintegral, all $x+d\theta_i^2$ have the same even valuation by the curve equation. At an integral abscissa a prime with positive valuation must be the unique linear place matching the residue $x$; its valuation is even by the norm. These facts also follow from the usual unramified good-reduction Kummer condition.

If $a\ge5$ divides $d$, is prime to $b$, and is a pole, then (2) is locally square at every place above $a$. Over $\mathbf Q_a(\sqrt d)$ the original point maps to $(U,\sqrt d V)$ on the good curve $y^2=x^3+b^2$, with $v_aU=v_aJ/3<0$. Multiplication by two on its formal group is bijective. The unique formal half is anti-invariant because the point is anti-invariant; it thus descends to a rational local half on $C$. More generally at any genuine pole the original local Tate curve, including its possible quadratic twist, has a Galois-stable order-three line. The halving identification in §3 below then also shows local divisibility by two without any condition on $a\mid b d$.

At a positive odd contact $a\ge5$ we have $a\mid d,\ a\nmid b$, and $U$ is a unit. Exactly one of the distinct roots modulo $a$ of the cubic of $-\theta^2$ equals $U$. It is a linear root. At all other places of $L$ above $a$ the valuation of (2) is odd. At the matching place it is even, since the other factors in $U^3+b^2$ are units, while $v_a(U^3+b^2)=1+2v_aV$. This calculation includes the case of a single rational root and an irreducible quadratic. In particular at a completely split $a$ the odd pattern has precisely two entries.

## 2. Choosing the one Frobenius before the split places are allowed

Let $\mathcal A$ consist of all positive squareclasses $\xi\in L^\times/L^{\times2}$ of square norm with (3), with even valuations outside the primes above $2,3,S_0$. This is a finite computable set depending only on $b,S_0$. For example enumerate the finitely many permitted patterns of valuation parities, test that their ideal class is a square in $\operatorname{Cl}(L)$, and supply the finite ambiguity from $\operatorname{Cl}(L)[2]$ and the units modulo squares. The conditions on norms and at two are ordinary finite arithmetic tests on these candidates. The parity above each factor of $b$ away from six was already accounted for in §1.

For each class choose a representative $\xi_i$. Form over $F$ the compositum $X$ of the square roots of its three conjugates, for all $i$. The product of the three roots can be chosen rational since its square is a rational square. Thus $X/\mathbf Q$ is Galois and $W=\operatorname{Gal}(X/F)$ embeds, with its natural $S_3=\operatorname{Gal}(F/\mathbf Q)$ action, in $V_4^{|\mathcal A|}$, where $V_4$ consists of the even sign changes on three entries. The three embeddings of this **same** $L$ identify the coordinates uniformly. The $S_3$-module $V_4$ over $\mathbf F_2$ is simple and nontrivial; a 3-cycle permutes its three nonzero elements transitively. A submodule of the semisimple module $V_4^{|\mathcal A|}$ is again a direct sum of this simple module. Thus $W$ has zero coinvariants and is contained in the derived group of $\operatorname{Gal}(X/\mathbf Q)$. In particular the maximal abelian subextension of $X/\mathbf Q$ is exactly $M=\mathbf Q(\sqrt{-3})$. The same statement holds for $X=F$ if there are no candidates.

Choose an embedding into $\overline{\mathbf Q}_2$, indexing the three roots with the rational local root first. The completion of $F$ here is the unramified quadratic field. By (3) the three conjugates of each $\xi_i$ have local squareclasses $1,-2,-2$. Choose a dyadic inertia element $\tau$ changing the sign of $\sqrt{-2}$; it fixes $F$ in this completion and acts as the same pattern $(0,1,1)$ on the three square roots for every $i$. Choose a complex conjugation $c$ whose real embedding of $L$ corresponds to that same first root (conjugate a chosen complex conjugation if necessary). It acts on the cubic roots as $(23)$ and has square one. Conjugate $\tau$ by an element inducing a suitable 3-cycle on $F$, producing $\tau'$ acting as $(1,1,0)$ for every $i$. Then

$$
                         g=c\tau'\in\operatorname{Gal}(X/\mathbf Q)

$$
has fourth-power one on each field of the three roots, and $g^2$ changes the signs of the second and third square roots there. Indeed conjugation by $c$ interchanges their coordinates, so the two patterns in $g^2$ add to $(0,1,1)$. Consequently $g$ acts as a four-cycle on the four sign triples with prescribed product for **each** candidate. This is one element of the full compositum, even if the candidate fields intersect.

Take $E_0$ to be the multiquadratic compositum of all quadratic fields of signed squarefree radicand supported on $2,3,S_0$. Its intersection with $X$ is $M$. The restrictions of $g$ and of complex conjugation on $E_0$ agree on $M$. By Chebotarev choose a prime $q\nmid6b\prod_{\ell\in S_0}\ell$ unramified in their compositum in the resulting common conjugacy class. It is inert in **each negative** radicand field of this support and $q=2\bmod3$. This yields an effective choice by enumerating unramified primes and testing their finite Frobenius actions; no least-prime estimate is required. If $\mathcal A$ is empty only the quadratic conditions need to be matched. Additional finite sets of primes can be avoided when choosing $q$.

Now form the narrow ray class field of $L$ for modulus $8q\mathcal O_L$ and the real place. Let $Z$ be its normal closure over $\mathbf Q$, with $\mathbf Q(\zeta_{8q})$ adjoined. A prime $\ell$ splitting completely unramified in $Z$ is prime to $2q$, is $1\bmod 8q$, and every place over it in $L$ is principal with a generator $\pi$ positive at the real place and congruent to one modulo $8q\mathcal O_L$. It splits into three linear places. The permissible additional primes can be restricted to avoid $3b$ without affecting the statement, since positive odd contacts are already prime to $b$ and at least five.

Take the actual point (2) on any input as above. For every additional positive odd contact outside $S_0$ remove from its representative the product of the positive ray generators at its **two** places of odd valuation, one generator per place. This leaves even valuations there and changes no other valuation parity. Each generator has norm $+\ell$, so the product has square norm. Each product is a square in all completions over both two and $q$, by its congruence modulo eight at two and modulo $q$ at an odd prime. Thus the altered class is some $\xi_i\in\mathcal A$, and the three conjugates of the original (2) have precisely the same local squareclasses at $q$ as those of $\xi_i$. When $\mathcal A$ is empty this proves nonexistence directly.

## 3. Recovering the actual four lines and all the Cartan signs

For clarity, the local squareclasses here determine the actual four-element Galois set, including its order-four behavior. Write the three roots of the cubic of $C$ as $e_i=-d\theta_i^2$, and $R=(x,y)$. For the four triples

$$
             r_i^2=x-e_i,\qquad r_1r_2r_3=-y

$$
the halves of $R$ have abscissa $x+r_1r_2+r_2r_3+r_3r_1$ and ordinate $-y-(r_1+r_2+r_3)(r_1r_2+r_2r_3+r_3r_1)$. This follows by inserting the line through $-R$ of slope $-(r_1+r_2+r_3)$; it is tangent at the displayed point. These are four distinct halves: the sums $r_1+r_2+r_3$ for the four allowed sign choices are distinct since the $e_i$ are distinct and $y\ne0$. Permuting the three indices or changing an even number of signs gives the usual affine action on this four-element set.

The actual and candidate radicals at $q$ differ by square roots of elements of $(L\otimes\mathbf Q_q)^{\times2}$. One can choose their three square roots compatibly under the local Galois group by taking an element of $L\otimes\mathbf Q_q$ whose square is the ratio. Its norm is rational locally; negating it if necessary arranges the required sign of the product. This gives an equivariant bijection of the two four-element local sets. Hence the actual four halves are unramified at $q$, with Frobenius a four-cycle.

On the rationally isomorphic invariant model, the slopes of the four tangents through $-(c_4,c_6)$ are the roots of

$$
                    T^4-6c_4T^2-8c_6T-3c_4^2.

$$
Indeed the other intersection polynomial is $X^2+(c_4-T^2)X+(c_4^2+c_4T^2+2Tc_6)$, whose discriminant vanishes. These are the three-line abscissas of the rational short Weierstrass model of $E$, with abscissas scaled by $12$, as follows either from the three-division polynomial or by substitution. Consequently the actual projective $E[3]$ is unramified at $q$ and its Frobenius is this four-cycle. A true pole would supply a Galois-stable three-line on the Tate curve, also after quadratic twist, and is impossible. For potential good reduction the inertia is finite and its action on $E[3]$ is scalar. Reduction of the prime-to-$q$ 3-adic representation injects its finite inertia subgroup into $\mathrm{GL}_2(\mathbf F_3)$, since the principal 3-adic congruence kernel is torsion free. Inertia thus has order at most two, ruling out inertia of orders three, four and six. An element of order two reducing to the scalar $-I$ is itself $-I$, as its two possible eigenvalues remain distinct modulo three. A quadratic twist gives good reduction over $\mathbf Q_q$: in the nontrivial case the inertia sign is the unique tame quadratic sign and extends by a ramified quadratic character of $\mathbf Q_q^\times$. Néron--Ogg--Shafarevich now applies. On this good model the integer trace $a_q$ is nonzero modulo three, since a matrix of trace zero has square scalar by Cayley--Hamilton and cannot induce a four-cycle. An original coefficient equal to $q$ is impossible: the actual potentially good supersingular reduction at its own coefficient prime would then have zero trace over $\mathbf F_q$.

Finally, every actual Cartan quotient is an imaginary quadratic field, unramified away from $2,3$ and the positive odd contacts, by the original inertia calculation in [R2041, §1](R2041-all-original-cartan-quotients-and-removal-of-cubic-denominator-primes.md). Recall the reason for the last assertion. At a pole the quadratic Tate twist is scalar and the remaining unipotent inertia is trivial in the residual normalizer; at a potentially good place different from the coefficient, an inertia element of determinant one outside the Cartan has square $-I$, which requires inertia of order four and an odd positive $1728$-contact. The quadratic quotient is unramified at its own coefficient prime as well. Every actual radicand therefore has the form $d_0\prod\ell$ with $d_0<0$ supported on $2,3,S_0$, and all displayed $\ell$ among the additional split contacts. Since each $\ell=1\bmod q$, its value in the quadratic character at $q$ is trivial. The prime $q$ is inert in $\mathbf Q(\sqrt{d_0})$, hence in every actual Cartan quotient. On the same good quadratic twist the Frobenius lies outside each actual Cartan at its entire attained layer and has trace zero modulo that layer. Multiplication of the coprime prime powers gives

$$
                           P(E)\mid a_q,\qquad 0<|a_q|\le2\sqrt q .

$$
All products can equivalently be taken over finite selections before applying the bound.

## 4. Scope at the coefficient and the added contact primes

For $p=11\bmod12$ prime to $b$, there is no local cube-class requirement at the coefficient forcing $p\mid b$. At $p$ consider a good lift $y^2=x^3+pA x+B$ with $A,B$ units. Its reduction has $j=0$ and is supersingular; its $J$ has valuation three. Since $p=2\bmod3$, every $p$-adic unit is a cube, so this local marking has $J\in b\mathbf Q_p^{\times3}$. Good supersingular inertia here is the full nonsplit Cartan at the residual level, and the unramified quadratic sign is the local sign of $M$. This also distinguishes the common-cubic hypothesis of [R2054](R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md): its rotation cubic is ramified at $p$ with full inertia, whereas $M(\sqrt[3]b)/M$ is unramified there. These are local compatibility checks; they do not assert an exceptional global curve.

At an allowed additional $\ell$ split completely in $Z$, $b$ is a cube locally and $\ell=1\bmod 4$. One can prescribe $v_\ell(J-1728)=1$ while keeping $J\in b\mathbf Q_\ell^{\times3}$, by lifting a simple cube root of $1728/b\bmod\ell$ one step. The local geometric inertia then has order four up to choice of quadratic twist of a minimal model (the discriminant valuation is 3 or 9 modulo 12). For $p=3\bmod4,\ p\ne\ell$, its generator has irreducible polynomial $X^2+1$ modulo $p$; $\ell=1\bmod4$ makes residual Frobenius centralize it, so the whole local image lies in its nonsplit Cartan. The local quotient sign is positive there as it is for $M$ at these completely split primes. The allowed extra set consists of infinitely many primes by Chebotarev; finite lists of these cubic-class contacts and the displayed coefficient and dyadic invariant conditions can be imposed simultaneously on $J=b t^3$ by weak approximation. This controls the stated local data and leaves the common positive-contact support condition in (1) as a hypothesis on the actual global curve. Neither the unrelated cube case nor unprescribed positive contacts are bounded by (1).

## 5. Small witnesses for the Eisenstein field when the cube class itself varies

One can choose the additional split primes to retain a quantitative bound even when $b$ contains the original coefficient prime. Put $A=\prod_{r\mid b,\ r\ge5}r$ and fix $S_0$. There is a computable refinement $Z^+(b,S_0)\supset Z(b,S_0)$ of the preceding finite field such that, if all additional positive odd contacts split completely and unramified in $Z^+$, then

$$
                    P_M^2\ll_{S_0}A\log^5(3A).                               \tag{5}

$$
Here $P_M$ is the product of all attained maximal layers with field $M=\mathbf Q(\sqrt{-3})$, on the same original curve. The implied constant is effective and independent of $b$, the number of auxiliary witnesses used to construct $Z^+$, $d$, the rank and the added contacts. The conclusion (1) with its common $q$ still applies to *all* the original fields. In particular for $b=p$ or $p^2$, (5) bounds the original isolated $M$-prime effectively in terms of $S_0$ alone. More generally if $p\mid b$ and $A/p\le p^{1-\epsilon}$, sufficiently large $p$ is excluded with threshold depending only on $\epsilon,S_0$. The field defining permitted new contacts may depend on $b$, including on $p$ in the two indicated rows. The bound for $p$ does not.

Here it suffices to take distinct auxiliary primes as needed for different members of the finite set $\mathcal A$. For each $\xi\in\mathcal A$, its individual field $X_\xi$ over $\mathbf Q$ in §2 has group $S_4$. In fact inertia at two and its three-cycle conjugates generate the whole $V_4$ of even sign changes in the kernel. The action on the four sign triples embeds the full group into $S_4$, and its order is $4\cdot6=24$. Its sign field is $M$: the parity of a permutation of four objects is the parity of its induced permutation on their three pair partitions.

At $r\ge5$ outside $S_0$, all conjugates of $\xi$ have even valuations in the cubic splitting field. Adjoining their square roots there is unramified at such an odd prime; this includes all $r\mid b$ outside $S_0$. Thus all ramification here is cubic inertia at the primes dividing $A$. At $r\in S_0$ all inertia is tame cyclic. It has order three if $r\mid b$: the inertia projects onto the cubic inertia in $F$ and a cyclic subgroup of $S_4$ with order divisible by three has order three. Otherwise $F$ is unramified and inertia is at most a double transposition. The group order bounds the local discriminant and Artin conductor contributions at two and three by absolute constants. In particular the same two four-dimensional Artin representations of the abstract $S_4$ as in [R2040, §§1–2](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) have conductors $\ll_{S_0}A^2$ and $|D_{X_\xi}|\ll_{S_0}(3A)^{16}$.

We spell out why the small-prime step of that proof applies *prior to comparing any elliptic curve*. With $s$ the sign, $\sigma$ the standard representation on four letters and $\rho=\sigma s$, its two representations are $V_+=1\oplus\rho$ and $V_-=s\oplus\sigma$. Their character difference is $4$ exactly on four-cycles and zero elsewhere. In the $S_4$ case the nontrivial factors used there are induced from Hecke characters and their Artin functions are entire. The only pole in the comparison is that of $V_+$, with residue $L(1,\rho)\gg_{S_0}1/\log(3A)$, effectively: the factor has multiplicity three in the normal-field zeta function, and the Stark estimate and the Euler lower bound in R2040 §2 depend only on the preceding discriminant bound and the $S_4$ character table. Delete Euler factors at the fixed set $2,3,S_0$ on both sides. On the residue this loses at most a *fixed* positive factor, since the reciprocal Euler polynomials at 1 have absolute value at least $\prod_{r\mid6\prod S_0}(1-r^{-1})^4$. On the shifted contour $\Re z=-1/(100\log(3A))$ the deleted polynomials are bounded by a constant depending only on $S_0$. The two smooth Dirichlet coefficient sums up to $X$ consequently differ by their pole main term $\gg_{S_0} X/\log(3A)$ with error $O_{S_0}(A\log^4(3A))$, by exactly the degree-four functional equation and Mellin shift of R2040 §2. For $X=C(S_0)A\log^5(3A)$, with an effective sufficiently large constant, some prime at most $X$ outside $2,3,S_0$ has different Euler factors. A cubic inertia place cannot supply it: the normalizer of the inertia three-cycle has no four-cycle, so the character differences vanish even on the cosets of all Frobenius powers after inertia averaging. The prime is therefore unramified and does not divide $b$. At an unramified prime the Euler-factor difference gives a power of Frobenius which is a four-cycle, hence Frobenius itself is a four-cycle. We have proved, separately for each $\xi$, the existence of a prime

$$
       q_\xi\nmid 6b\prod_{r\in S_0}r,\qquad
       q_\xi\ll_{S_0}A\log^5(3A),\qquad
       \mathrm{Frob}_{q_\xi}(X_\xi)\text{ a four-cycle}.                        \tag{6}

$$
The least such prime can be computed from the individual field. In particular $q_\xi=2\bmod3$.

Choose all these witnesses **before** forming the new allowed ray modulus; none is selected after an added contact is known. For $\mathcal A=\varnothing$ there is already no input in (1). Otherwise take $Z^+$ to include the normal closure of the narrow ray class field for modulus $8q\prod_{\xi}q_\xi$ and the real place, and the corresponding rational cyclotomic field. Duplicate factors may be dropped. Removing all split contacts as in §2 produces one and the same candidate $\xi$ for the true (2), with identical local squareclasses at every auxiliary prime in the modulus. In particular $q_\xi$ works on the very curve supplying that class. The local argument of §3 rules out a pole there, gives a good quadratic twist and excludes $q_\xi$ as an original coefficient. Its Frobenius is outside every Cartan with field $M$. Thus $P_M\mid a_{q_\xi}\ne0$, and (5) follows from (6). Importantly, the proof uses a bound for each individual witness rather than the discriminant of their compositum.

There is a version of (5) for contacts which need not split completely. Use the fixed narrow ray modulus just constructed, and suppose that each newly allowed positive odd contact is prime to this modulus. At each such $\ell$ take the product of the primes of $L$ other than the unique matching linear prime selected by the actual $U$ in §1. Its norm is $\ell^2$ both in splitting type $111$ and in type $12$; these are the only possible types for an unramified positive contact. Multiply all these ideals, giving $\mathfrak c$. It suffices that $[\mathfrak c]$ be a square in this narrow ray class group. Indeed one then has $\mathfrak c\,\mathfrak j^{-2}=(\gamma)$ for a fractional ideal prime to the modulus and a totally positive $\gamma\equiv1$ at the ray modulus. Its norm is a positive rational square. Division by $\gamma$ gives the same clean candidate and all the needed local squareclasses, proving (5) without any condition on the number or product of these primes. This is a computable condition on the marked abscissa, the cubic field and the given contacts. In particular one may mix the completely split primes with arbitrarily many primes whose Frobenius in $Z^+$ is complex conjugation. Such a prime has splitting type $12$ in $L$; the degree-two prime, which is exactly the unmatched factor, has trivial Frobenius in the ray extension since the rational Frobenius has square one. It is ray-principal. These primes are $11\bmod12$ and inert in $M$. The new assertion in this mixed or aggregate case is (5) for the Eisenstein field: the proof of (1) for all Cartan signs used that any extra primes ramifying in their quadratic fields were squares at the chosen common witness.

## 6. A uniform quantitative bound for every original Cartan field

The quantitative estimate in §5 extends to groups of different original Cartan fields after enlarging the ray modulus, still using only $b,S_0$. Write $A=\prod_{r\mid b,\ r\ge5}r$. There is an effective $C=C(S_0)$ with the following property. Put $Y=C A\log^5(3A)$ and append **every** prime $5\le q\le Y$ to the rational modulus of §5. Use the normal closure of the resulting narrow ray class field of $L$, together with the cyclotomic field for this modulus. Require each positive odd contact outside $S_0$ to split completely there. Such contacts can be arbitrarily numerous, and their product and the denominator of $J$ do not enter the estimate.

For an actual Cartan field $K_i$, let $d_{0,i}$ be its signed squarefree radicand after deleting all prime factors outside $6S_0$. Here and below support on $6S_0$ means support on the primes dividing $6\prod_{r\in S_0}r$. This deletion keeps the negative sign. Given one value $d_0$ let $P_{d_0}$ be the product of all attained maximal prime powers whose fields yield that value. Then

$$
           P_{d_0}^2\ll_{S_0} A\log^5(3A).
                                                                    \tag{7}

$$
The implied constant is effective. In particular, for $b=p$ or $p^2$ and an actual $p>37$ with **any** Cartan field, $p\ll_{S_0}\log^5(3p)$, hence $p$ is effectively bounded in terms of $S_0$ alone. The allowed ray field is chosen separately for each $b$. The entire product $P(E)$ is bounded by the product of the square roots of (7) over at most $2^{|S_0|+2}$ negative radicands.

To prove the estimate, choose the candidate $\xi$ by removing all the new primes as in §2, just once. The same projective four-point Galois set at every $5\le q\le Y$ results from $\xi$ as from the original $E[3]$. This uses equality of local squareclasses on **every** factor of $L\otimes\mathbf Q_q$, and also holds at a ramified prime dividing $b$. The product of the signs of the square roots can be adjusted simultaneously by changing all three signs. Write $\varepsilon_0$ for the nontrivial quadratic character of $d_0<0$. As shown in §3, every deleted factor of the radicand of $K_i$ is a new positive odd contact. Each is $1\bmod q$ for the odd $q$ in our modulus. Thus the characters of all $K_i$ in this group agree **on $G_{\mathbf Q_q}$** with $\varepsilon_0$ throughout this window, even though they need not agree globally.

Apply the Artin comparison of [R2041](R2041-all-original-cartan-quotients-and-removal-of-cubic-denominator-primes.md) §§1–3 to $X_\xi$ and this fixed $\varepsilon_0$. More precisely put $U_+=1\oplus\rho,\ U_-=\varepsilon_0\oplus\varepsilon_0\rho$, with $\rho$ the sign twist of the standard representation of this $S_4$. The twisted three-dimensional constituent is irreducible and monomial: pulling the inducing line back from the preimage of the square stabilizer and twisting yields a nontrivial inducing character, since a trivial one would give a constant constituent. Thus $L(s,U_-)$ is entire even if the quadratic field is contained in $X_\xi$. Delete the factors at $2,3,S_0$. Each deletion costs at most a constant depending on the fixed set. Elsewhere the only possible inertia is a three-cycle at $q\mid b$, where $\varepsilon_0$ is unramified and the two Artin exponents are both two. The bound for both conductors is $O_{S_0}(A^2)$. The positive residue of $U_+$ comes from $X_\xi$ alone, with its triple copy of $\rho$ as in §5, so it is effectively $\gg_{S_0}1/\log(3A)$. The degree-four shift of R2041 §3 gives, with its fixed nonnegative $w$ supported in $(1/2,1)$ and the effective $C(S_0)$ chosen sufficiently large,

$$
       \sum_n(a_+(n)-a_-(n))w(n/Y)\gg_{S_0}Y/\log(3A).
                                                                    \tag{8}

$$
The error is $O_{S_0}(A\log^4(3A))$. These analytic estimates precede and do not depend on the new ray field, the curve or the number of candidates.

At an undeleted prime $q\le Y$ with different local factors, some Frobenius-power coset $g^k I$ has positive average of $(1-\varepsilon_0)(1+\mathrm{tr}\rho)$. Indeed this character is nonnegative, and the traces of the powers on inertia invariants determine the local factor. Its second factor on the identity, transpositions, double transpositions, three-cycles and four-cycles is respectively $4,0,0,1,2$. Since $\varepsilon_0$ is unramified here, $g$ is negative and $k$ odd. If $g$ has order two in its projective $S_4$ component then $g^k=g$ in the joint group; otherwise $g$ itself works. In both cases there is a representative of the **first** Frobenius coset of negative sign and projective order other than two. At this prime the common local identification and common Cartan signs give one actual arithmetic Frobenius lift with nonzero mod-three trace and exterior action at every coefficient in $P_{d_0}$.

If $E$ is potentially good, R2041 §2 realizes this lift over a totally ramified good-reduction extension, with residue field still $\mathbf F_q$: modulo the kernel of finite inertia on a prime-to-$q$ Tate module, the closure of the chosen lift gives a section of the unramified quotient. This yields a single nonzero trace $a_q$. If $q$ were an original exceptional coefficient, its potential supersingularity would give trace zero over $\mathbf F_q,\ q>3$. Hence all the prime powers in $P_{d_0}$ divide this same trace and $P_{d_0}^2\le 4Y$.

It remains possible that every differing local factor through $Y$ is at a potentially multiplicative prime. Such a prime cannot be an original exceptional coefficient; the actual Tate trace is $\pm(q+1)$ for the same lift. Thus every such prime is $-1\bmod P_{d_0}$. For $P_{d_0}>1$, if a coefficient of the two series differs then its index has one of these prime divisors. Using $|a_\pm(n)|\le d_4(n)$ and $d_4(qm)\le4d_4(m)$, the absolute value on the left of (8) is at most

$$
       O\!\left(Y\log^3(2Y)
            \sum_{\substack{q\le Y\\q\equiv-1\bmod P_{d_0}}}\frac1q\right)
       \ll Y\log^4(2Y)/P_{d_0}.

$$
The last bound simply sums reciprocals of the positive integers $kP_{d_0}-1$. Consequently $P_{d_0}\ll_{S_0}\log^5(3A)$ in this alternative, which gives (7) as well because $\log^5(3A)\ll A$. This excludes the effect of an arbitrary collection of genuine poles in the testing window without assuming that a potentially multiplicative trace satisfies the good-reduction Hasse bound.
