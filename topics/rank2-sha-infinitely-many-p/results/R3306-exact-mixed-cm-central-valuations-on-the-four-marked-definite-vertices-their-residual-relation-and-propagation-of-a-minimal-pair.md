# R3306 — Exact mixed CM central valuations on the four marked definite vertices, their residual relation and propagation of a minimal pair

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-mixed-cm-central-valuations-on-the-four-marked-definite-vertices-their-residual-relation-and-propagation-of-a-minimal-pair.md)。以下保留全部证明正文。

# Exact mixed CM central valuations on the four marked definite vertices, their residual relation and propagation of a minimal pair

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, and let $\psi$ be the Hecke character of infinity type $(1,0)$ of $E$. Use the four inert marks $q_i$ of the [explicit definite order and signed native calculation](../notes/2026-12-13-the-explicit-definite-quaternion-order-all-signed-norm-theta-series-and-a-128-cusp-test-for-the-four-inert-native-central-values.md), and its sufficiently large split study prime $p$. Write $D=\prod_iq_i$, $B=(K,-D)$, $j^2=-D$, $ju=\bar u j$, $R=\mathcal O+90\mathcal O j$, $X=B^\times\backslash\widehat B^\times/\widehat R^\times$ and $x=[1]$. Let $J_i$ be the involution on $X$ given by the local right translate $j_{q_i}$. For each $i$ choose an anticyclotomic ring class character $\xi_i$ of conductor $q_i$ and exact order $p^{b_i}>1$. These exist whenever $p^{b_i}\mid q_i+1$, since $\operatorname{Pic}(\mathcal O)=1$ and $p>3$. Put
$$
 \xi=\prod_i\xi_i,\quad e_i=\phi(p^{b_i}),\quad e=\max_i e_i,\quad
 \lambda_S=\psi\prod_{i\in S}\xi_i^2 .
$$
Choose the ordinary CM period $\Omega_K$ using a fixed CM curve and a differential minimal at the selected $p$-adic place as in Burungale–He–Kobayashi–Ota. Write
$$
       d_S=v_p\big(L(1,\lambda_S)/\Omega_K\big)
                                  -\sum_{i\in S}e_i^{-1}
 \tag{1}
$$
with $v_p(p)=1$ and $d_S=+\infty$ for zero. This is a nonnegative number, by the integral Hecke-value lower bound. The quantities at a complement are evaluated at the same fixed embedding throughout.

**Theorem.** There is a single primitive toric vector $y$ of the genuine CM transfer of $\theta_{\psi\xi}$ on $B^\times$, integral in $\mathbf Z_p[\mu_{p^{\max b_i}}]$, with the following properties. Write $J_S=\prod_{i\in S}J_i$ and $c_S=y(J_S x)$, interpreting the translates with the specified representatives on the finite character cover where $y$ is a function. Then
$$
              2v_p(c_S)=d_S+d_{S^c}
                       \qquad (S\subset\{1,2,3,4\}).
 \tag{2}
$$
The normalization of $y$ is primitivity of its values on the *whole* finite character cover. It makes (2) an equality of actual valuations with the motivic CM period, independent of an undetermined transfer period. A unit multiple of $y$ leaves it unchanged.

The $c_S$ vanish in characteristic zero for $|S|\ne2$. Reducing modulo a uniformizer $\varpi$ at $p$, the remaining six readings satisfy
$$
 \bar c_{12}=\bar c_{34},\quad
 \bar c_{13}=\bar c_{24},\quad
 \bar c_{14}=\bar c_{23},\qquad
 \bar c_{12}+\bar c_{13}+\bar c_{14}=0.
 \tag{3}
$$
Consequently if one complementary pair of the genuine two-mark Hecke values simultaneously attains its two lower bounds, at least one further complementary pair does so and $\Sha(E/\mathbf Q)[p]=0$. Conversely, if $\Sha(E/\mathbf Q)[p]\ne0$, every complementary pair has
$$
             d_S+d_{S^c}\ge 2/e .
 \tag{4}
$$
The argument gives a transfer-period comparison in the algebra ramified at $3q_1q_2q_3q_4$, while the standard CM period theorem of Burungale–He–Kobayashi–Ota uses the algebra of finite discriminant dividing the discriminant of $K$.

## A genuine CM transfer which reduces on the original principal class set

Put $h=\theta_{\psi\xi}$ of weight two, trivial central character and level $24300D^2$. The local data at $2,3,5$ coincide with the original ones. Indeed the new odd-order ring class characters are unramified there; the inert primes above $2,5$ are rational principal, and the square of the prime above 3 is rational principal. At $q_i$ the inducing character has tame unit character $\xi_i$, regular under residue Frobenius since its order is odd and greater than one. The local GL$_2$ representation is depth-zero supercuspidal and transfers to the division algebra. Its two-dimensional transfer is trivial on $1+\mathfrak P_{B,q_i}$, and the maximal units act by the two characters $\xi_i,\xi_i^{-1}$ of $\mathbf F_{q_i^2}^\times$. The uniformizer $j_{q_i}$ exchanges the two lines. This follows from the level-zero correspondence, or from induction on the division side from the index-two subgroup $K_{q_i}^\times(1+\mathfrak P_{B,q_i})$: the unramified rectifier has no effect on these two residue characters. The rational uniformizer acts trivially by the central character. The old transfer at 3 is discrete, so $h$ transfers to this very $B$. [Bushnell–Henniart, Explicit functorial correspondences for level zero representations of $p$-adic linear groups](https://www.sciencedirect.com/science/article/pii/S0022314X10002337)

For example select the unit-character orientation $\xi_i$ in each local transfer and the original trivial toric test lines at $2,3,5$, including the positive $\sqrt{-3}$ involution at 3. At all other finite places take the spherical line. The global pure vector $y$ is unique up to scalar. For the finite character cover use the kernel of the respective unit characters at $q_i$ instead of $R_{q_i}^\times$, leaving the other levels unchanged. The cover is independent of the orientations. At the chosen place the Hecke eigenvalues of $h$ and all selected unit eigencharacters belong to $F=\mathbf Q_p(\mu_{p^{\max b_i}})$ since $p$ splits in $K$. The linear equations for the eigenspace on the cover are defined over $F$, so $y$ can be chosen with values in $F$ and scaled to have integral values with at least one unit. All $J_S y$ on this cover are primitive too. Their squares as operators are central, since the specific idele $j_{q_i}$ has square the rational local scalar $-D$.

Each selected $K_{q_i}^\times$ character equals its unit orientation extended trivially over the rational uniformizer. On the product of local $K_v$ units away from the auxiliary conductors the old vector has trivial unit type. For an orientation and its inverse the appropriate global ring character is therefore $\chi=\prod_i \xi_i^{\pm1}$, with the sign fixed by the inverse convention chosen for the period. The test integrand $y(t)\chi(t)^{-1}$ is invariant under $\widehat{\mathcal O}^\times$ and under $K^\times$. The class number is one, so its normalized toric integral is $y(1)$. After $J_S$, the two factors of the base-change $L$-function are exactly $\lambda_S$ and $\lambda_{S^c}$ (interchanging the two as necessary). Conjugating ideals in the second factor gives this formulation with the same $\psi$ in both. With an additional anticyclotomic character $\nu$ the factors become $\lambda_S\nu$ and $\lambda_{S^c}\nu^{-1}$, up to interchanging $\nu,\nu^{-1}$.

The original root number is positive. For instance the curve is $3$-isogenous over $\mathbf Q$ to the Fermat cubic of parameter $30$ and its local signs at $2,3,5,\infty$ are all negative by the cubic root number formula ($30\equiv3\bmod9$). At a marked inert prime, introducing the tame anticyclotomic character of odd order multiplies the sign of $\psi$ by $-1$. The unramified unitary CM character has value $-1$ on the rational uniformizer and the normalized residue Gauss sum of the nontrivial character is one: summing in $\mathbf F_q^\times$-orbits gives $q$ times its value on a trace-zero element, whose square is rational and whose value is one. The unramified changes at the other old bad places are trivial as above. It follows that $\lambda_S$ and $\lambda_{S^c}$ have the same sign $(-1)^{|S|}$. For $|S|=0,4$ one factor is $L(E,1)=0$ by the two rational points and the rank-zero theorem for modular elliptic curves. These facts will give the asserted characteristic-zero vanishings by Waldspurger. [Birch–Stephens formula as recorded in §1 of On certain root number 1 cases of the cube sum problem](https://www.sciencedirect.com/science/article/pii/S0022404925002841)

The pure vector transforms by $p$-power roots on the four maximal division-unit groups. Its reduction therefore descends, by values on fibers, to the original $X$, with the original $W_{\sqrt{-3}}=+1$ condition at 3. Its eigenvalues away from the levels reduce to those of $E$, since $\xi\equiv1\bmod\varpi$. This is actual descent of a primitive vector, with no division by the degree of the cover.

## Varying an auxiliary different from both sorts of prime

Fix an orientation $v=J_Sy$ and write $\chi$ for its compatible global toric unit character. Take an odd good prime $r\notin pD$ inert in $K$, split in $\mathbf Q(\sqrt{-D})$, with $p\nmid r^2-1$, away from the old conductors. These conditions are compatible by Chebotarev: the two quadratic fields are distinct and the cyclotomic $p$-field contributes independent inertia at $p$. At $r$ the element $j$ has two distinct unit eigenvalues in $\mathbf Q_r$ with difference a unit. The eigenlattices split the original maximal-order lattice. In that basis choose $g_n=\operatorname{diag}(r^n,1)$ at $r$, and the identity elsewhere; $g_0=1$. This sequence lies on the tree ray based at its maximal-order vertex and *commutes* with $j_r$. The unramified quadratic $K_r$ gives the nonsplit Cartan centered at the base vertex.

With probability Haar measure on the global compact torus modulo the center and rational points define, for a ring character $\nu$ of $r$-power conductor dividing $r^n$,
$$
 P_{n,\nu}(v)=\int v(tg_n)\,\chi(t)^{-1}\nu(t)^{-1}\,dt.
 \tag{5}
$$
Here “$r$-power conductor” allows the finite tame part of the ring class group. The integrand factors through $\operatorname{Pic}(\mathcal O_{r^n})$. The orbit has the arithmetic function $t\mapsto v(tg_n)\chi(t)^{-1}$; the twist precisely removes its four unit characters away from $r$. Thus (5) is the finite Fourier average, with group size $1$ at $n=0$ and $(r+1)r^{n-1}/3$ at $n\ge1$, always a $p$-unit. All averages are integral in the relevant local coefficient rings. In particular $P_{0,1}(v)=v(1)$.

Use the actual bilinear dual test vector $v^\vee=J_Q v$. It has the inverse toric unit type. There is a sign $u\in\{\pm1\}$, independent of $n,\nu$, such that
$$
               v^\vee(tg_n)=u\,v(\bar t g_n).
 \tag{6}
$$
In fact the product of the right translates $j_{q_i}$ differs from the full finite adele of the rational element $j$ by its other local translates. At $2,3,5$ these normalize the old orders, the torus, and the trivial toric lines; at 3 conjugation of $\sqrt{-3}$ changes it by a central unit. Their product acts by a sign since each square is central. At the other good primes $j_v$ is a maximal-order unit. Inserting the full finite adele of $j$ on the right and using left rational invariance sends $t$ to $\bar t$ and conjugates $g_n$ to itself. This proves (6), so the dual Fourier integral with inverse characters equals $uP_{n,\nu}(v)$. The invariant bilinear pairing on the two test lines is nonzero: locally opposite torus eigenlines pair perfectly by uniqueness and semisimplicity at these compact places, as do the old one-dimensional test lines and the spherical lines elsewhere. This construction avoids requiring complex conjugation to preserve the chosen $p$-adic embedding of all coefficient fields.

For $\nu$ of exact conductor $r^n$, the global bilinear Waldspurger formula therefore has a constant $K_S$ independent of $n,\nu$ such that whenever the old toric types match,
$$
 v_p\!\left(\frac{L(1,\lambda_S\nu)L(1,\lambda_{S^c}\nu^{-1})}
                       {\Omega_K^2}\right)
                 =v_p(K_S)+2v_p(P_{n,\nu}(v)).
 \tag{7}
$$
We now check the local variation, including where the multiplying constant could matter at $p$. The old $2,5$ and all four new division primes are inert; an unramified anticyclotomic character is trivial locally there. At 3 the unramified character on $K_3^\times$ can be $-1$ on $\sqrt{-3}$ only if its order is even. That choice gives zero toric integral since the old vector has the $+1$ involution there. We will either have a nonzero integral or use odd-order $\nu$, so only the trivial local character arises at 3. At other good places distinct from $r$ the spherical unramified normalized local factors are one, including at split places where the character can be nontrivial. The archimedean factor is fixed. This use of the general Waldspurger formula requires no order of discriminant $q_i^2$ containing $\mathcal O_{K,q_i}$ in the local division algebra. It compares the *same* pure local test vectors on the two sides. [Cai–Shu–Tian, Explicit Gross–Zagier and Waldspurger formulae, §2B, global formula and normalized local integrals](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-s.pdf)

For clarity the local spherical factor at $r$ can be seen directly. The Hecke eigenvalue of $h$ there is zero since $r$ is inert. Its normalized spherical matrix coefficient on vertices at distance $k$ is $\Phi(0)=1,\ \Phi(1)=0,\ r\Phi(k+1)=-\Phi(k-1)$ for $k\ge1$. Thus $\Phi(2k)=(-1/r)^k$. The nonsplit unit torus $T=K_r^\times/\mathbf Q_r^\times$ acts transitively on each sphere. The stabilizer $T_n$ of the chosen vertex has index $(r+1)r^{n-1}$ for $n\ge1$; identify the sphere with the primitive lines modulo $r^n$ and use the simply transitive residue-unit quotient. At conductor $n\ge1$ the raw local toric integral is
$$
            (1-\Phi(2))\operatorname{vol}(T_n)=r^{-n}
$$
when $\operatorname{vol}(T)=1$. Indeed on the shell $T_i\setminus T_{i+1}$ the distance is $2(n-i)$, all earlier shells cancel by the nontrivial character on $T_{n-1}$, and the last nontrivial shell has character integral $-\operatorname{vol}(T_n)$. The raw integral at $n=0$ is one. The base-change Euler factor is $(1+r^{-1})^{-2}$ for the unramified pair, because the two unitary inducing eigenvalues squared are $-1$ over $K_r$, and is one for a ramified $\nu$. Consequently the ratio of normalized local toric integrals is $r^{-n}(1+r^{-1})^{-2}$, a $p$-unit. Using a finite sum instead of a probability average changes only $p$-units. This proves the asserted constancy at the level of valuations in (7). The algebraicity follows from the algebraic Hecke values with the fixed CM period and the finite algebraic sums; at any nonzero member it also identifies $K_S$ up to factors of valuation zero.

## Determining the period by two independent inequalities

First there exists a finite ring character $\nu$ of some exact conductor $r^k$ with $P_{k,\nu}(v)$ a unit. To prove this without any condition on the size of an analytic exceptional set, choose a point where the primitive vector has a unit value. Each class of its finite character cover is represented by an element of $B_r^\times$. Indeed strong approximation for $B^1$ away from the split place $r$ reduces this statement to the reduced norms of the compact groups. The kernel of each selected character of $\mathcal O_{B,q_i}^\times$ has full unit norm: its index is a power of $p$, prime to $q_i-1$, so restricting the surjective finite residue norm leaves its image unchanged (the principal-unit norm is unchanged as well). The old nonsplit Cartan orders at $2,5$ also have full unit norms. At 3 the norm contains the norm units of $\mathcal O_{K,3}$, of index two. Since the rational prime $r$ is inert in $K$, allowing $\mathbf Q_r^\times$ kills the possible remaining norm class: its rational representative $r$ is a nonnorm unit at 3. At the other finite places the unit norms are full and $\mathbf Q$ has class number one. This verifies strong approximation's norm condition.

All local vertices are in the union of the above nonsplit torus orbits. Thus on one of the $r^n$ ring class orbits a value of $v(tg_n)\chi(t)^{-1}$ is a unit. The group has order prime to $p$, so Fourier inversion gives a character of that ring class group with unit Fourier integral. If its exact conductor is $r^k$ with $k<n$, the tree trace relation takes it down to $k$. In probability averages, for $n\ge1$,
$$
 rP_{n+1,\nu}=a_r(h)P_{n,\nu}-P_{n-1,\nu}
$$
when $\nu$ factors at $n-1$; the parent term is zero when $\nu$ first occurs at $n$. At the base $(r+1)P_{1,1}=a_r(h) P_{0,1}$. These formulas follow by removing the single parent from the neighbor sum, also when rational units identify several points in the finite orbit. Since $a_r(h)=0$ and $r$ is a unit at $p$, a unit at a higher level implies a unit at the exact conductor. This proves the assertion. Its character at 3 is necessarily trivial by the preceding test-line argument.

Apply Burungale–He–Kobayashi–Ota, Lemma 6.1, which quotes Finis's integral lower bound, to the two individually self-dual characters $\lambda_S\nu,\lambda_{S^c}\nu^{-1}$. Each old inert place contributes zero to their tame lower bound because the old tame unit character has order three and $p>3$. Each marked place in the particular factor contributes $v_p(\zeta_{p^{b_i}}-1)=1/e_i$. If $r$ divides the conductor, the additional character there has order prime to $p$ and contributes zero. At inert places away from those conductors there is no term. With the unit witness, (7) gives
$$
                      v_p(K_S)\ge\sum_i 1/e_i .
 \tag{8}
$$
This use of the entire ring class group allows its finite tame part; the lower bound applies to the actual resulting characters themselves.

In the reverse direction take pure $r$-power order characters in the anticyclotomic $\mathbf Z_r$-extension of increasing conductor and of simultaneous positive sign for the two factors. Such a sequence exists: $\lambda_S,\lambda_{S^c}$ have the same global sign and their local characters at $r$ coincide before the twist. At conductor $r^n$ an odd-order anticyclotomic character changes the sign at this inert prime by $(-1)^n$ (the trace-zero local unit has trivial value for an odd-order character and the unramified unitary CM character has uniformizer value $-1$). Equivalently use the sign decomposition of the anticyclotomic characters in the nonvanishing theorem. Old nonsplit unramified components at the other ramified places of the forms do not alter this relation. Both parities of $n$ occur at arbitrarily high conductor.

Burungale–He–Kobayashi–Ota, Theorem 1.1, applied separately to the two *fixed* $\lambda$'s and this auxiliary $r$, gives outside two finite exceptional sets
$$
 v_p\big(L(1,\lambda_S\nu)/\Omega_K\big)=\sum_{i\in S}1/e_i,
 \qquad
 v_p\big(L(1,\lambda_{S^c}\nu^{-1})/\Omega_K\big)
                                      =\sum_{i\notin S}1/e_i .
$$
The prime $p$ measuring the valuations and the variable-character prime $r$ are distinct, prime to twice both original conductors, as required by that theorem. The theta integral on the right of (7) is always integral. This proves $v_p(K_S)\le\sum_i1/e_i$, hence equality in (8). The character obtaining a unit in the first inequality did not need to lie in this second sequence. [Burungale–He–Kobayashi–Ota, Hecke $L$-values, definite Shimura sets and mod $\ell$ non-vanishing, Theorem 1.1 and Lemma 6.1](https://archive.mpim-bonn.mpg.de/id/eprint/5133/1/mpim-preprint_2024-21.pdf)

Apply (7) at $n=0$. It gives (2), including the case of zero by Waldspurger. In particular all subsets other than those of size two give zero as asserted.

## Imposing the original two rational points on both descriptions

The definite divisor lattice at $p$ has perfect diagonal pairing: its stabilizer orders are prime to $p>3$, since a quaternionic torsion element involving a prime $p>3$ would generate a commutative field of degree greater than two. Localize at the original residual Hecke system, at one sign for each $J_i$, and at the positive old $\sqrt{-3}$ involution. The resulting integral summand is self-dual and rank one by the signed native calculation at these menus. Its projector is self-adjoint: use the commuting good Hecke operators and the prime-to-$p$ involution projectors. In a self-dual rank-one lattice, the projection of $x$ is zero modulo $p$ exactly when the norm squared of that projection is zero modulo $p$.

By the four-mark result, the squared norm can be a unit only on a sign with two positives and two negatives, and a unit on any sign implies $\operatorname{Sel}_p(E/\mathbf Q)$ has dimension two. In particular if $\Sha(E/\mathbf Q)[p]\ne0$, $x$ has zero reduction in all sixteen original signed summands. Since the reduced function $\bar y$ is an actual residual $E$ eigenfunction on the same $X$ with the correct old involution, its finite Fourier transforms
$$
       2^{-4}\sum_S\epsilon_S\bar c_S,\qquad
       \epsilon_S=\prod_{i\in S}\epsilon_i ,
$$
are its evaluations on exactly those signed projections. They vanish off the two-positive, two-negative signs. On the other hand $\bar c_S$ is already supported on the six two-element subsets by the characteristic-zero computation. Vanishing at the empty and singleton sets of negative signs gives $\sum_{i<j}\bar c_{ij}=0$ and, separately for each $i$, $\sum_{j\ne i}\bar c_{ij}=0$ by subtracting twice the incident sum. Adding two vertex equations and subtracting the other two yields twice the difference of opposite edge coefficients. This proves (3) in odd characteristic. A nonzero reading cannot appear on only one complementary pair. Each nonzero complementary reading is equivalent by (1)–(2) to simultaneous equality in the two analytic lower bounds, proving the propagation assertion. In the case of nonzero original $\Sha[p]$ all readings vanish modulo the coefficient uniformizer. Each primitive value has valuation in $e^{-1}\mathbf Z_{\ge0}$ or is zero, giving (4).

This establishes actual relations among six Hecke $L$-values of two inert conductors in the original rank-two problem, at prime-power characters which reduce to the trivial character. The separate varying-$r$ theorem is used only to calibrate the fixed transfer period. It does not establish that a level-$q_iq_j$ value attains the lower bound for an infinite set of different study primes.
