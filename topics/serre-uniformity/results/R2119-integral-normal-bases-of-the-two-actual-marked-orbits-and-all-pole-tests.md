# Integral normal bases from the two actual marked orbits, and a test at every genuine denominator prime

Fix $d=19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, $K=\mathbf Q(\sqrt{-3})$, $A=A_d$, and $M=M_d:y^2=x^3+(3d)^3$. Let $G=G_d$ be the distinguished generator modulo the rational point $T=(-3d,0)$ of order two. Take the large-exponent reconstruction range in [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md). In this note $p$ is inert in $k$ and $p=1\bmod6$. For the non-CM assertions $B_r(G)=Z^p>1$ has prime index $r$ in that range, and $F$ is its actual rational marked curve. We use its given $6$-mark and a Galois identification $A[p]\simeq F[p]$. The statements for $A$ alone impose no existence hypothesis on $F$.

Let $H/k$ be the ring class field of conductor $p$ and $C=\operatorname{Gal}(H/k)$ the cyclic group of order $p+1$. For $n\mid p+1$ let $D_n/k$ be its subfield of degree $n$. Choose a complex-conjugation-fixed line among the two eigenlines of the specified conjugation $c$. With this line as origin the $n$ colors are indexed by $i\in\mathbf Z/n$, a generator $\sigma$ acts by translation, and $c$ acts by negation. For $X=A,F$, write $S_i(X)\in M(D_n)$ for the sum of the actual marked neighbors in that color. The definition here includes the source differential and eta section. In the present sign the starting coefficient is $-1728\Delta_X$; writing $\Delta_X=-d^3 w_X^6$, divide the marked coordinates by $(2w_X)^2,(2w_X)^3$ to obtain $M$. This is the same scaling on input and output. Fixing the overall sign for each $X$ gives the exact identities

$$
       \sum_i S_i(A)=[a_p]G,\qquad
       \sum_i S_i(F)=[r a_p]G.                                      \tag{1}

$$
Indeed the source abscissa on $M$ is $-d\sqrt[3]{j(X)}/4$, hence the source point is $\pm G$ or $\pm[r]G$. The [unsigned correspondence, §3](R2119-exact-two-power-division-of-the-genuine-neighbors-and-isolated-primes.md) acts on the source by $[a_p]$, and the [exact trace calculation](R2119-the-exact-unsigned-neighbor-trace-and-next-factor-of-two.md) identifies $a_p$ with the trace of $y^2=x^3-1728$, isogenous to $y^2=x^3+1$. These identifications include the common phase on the individual neighbors. Changing an initial sign merely changes the corresponding full orbit by a sign.

**The integral conclusion.** Let $\ell\ge5$ divide $p+1$, put $a=v_\ell(p+1)$, $n=\ell^a$, and assume $\ell\nmid a_p$. Then the $n$ conjugates $S_i(A)$ are a basis of the whole module

$$
             \Lambda_n=(M(D_n)/M(D_n)_{\rm tors})\otimes\mathbf Z_\ell .

$$
If $\ell\ne r$, the $n$ points $S_i(F)$ are also a basis. More precisely the change from the reference orbit to the second orbit is an element $f(\sigma)\in\mathbf Z_\ell[C_n]$ such that $f(1)=r$ and $f(\sigma)=f(\sigma^{-1})$. For $\ell\ne r$ it is a unit. In particular each primitive Fourier component of either actual orbit at every order $\ell,\ldots,\ell^a$ is nonzero and the ratio in the common multiplicity-one space is $f(\zeta_{\ell^j})$, congruent to $r$ modulo $2-\zeta_{\ell^j}-\zeta_{\ell^j}^{-1}$ in the local real cyclotomic integers. The hypothesis $\ell\nmid a_p$ is automatic at **every** prime $\ell=5\bmod6$ dividing $p+1$.

For any such $\ell\ne r,d$, including split $\ell$ when $\ell\nmid a_p$, the following test is unconditional for **every** true $q\mid Z$:

$$
 \text{all reductions of }M(D_n)\text{ at every }v\mid q
               \text{ have order prime to }\ell .                    \tag{2}

$$
It suffices to test the $n$ explicit reference sums. Even after the linear mod-$p$ Frobenius of the candidate and its splitting in $K$ have been prescribed, (2) cuts actual field extensions of independently verified degrees. Sections 3 and 4 give the full $\ell^t$-division test and precise conditional proportions for split and inert $q$ in both quadratic fields. These proportions concern the specified finite Frobenius conditions. They are not conditional densities given exact order $r$ of a rational point, a condition with finite support for fixed $r$.

## 1. The primitive source generator and the exact rank

Since $H/k$ is totally ramified at $p$, and $M$ has good reduction there, every prime-to-$p$ torsion point of $M(H)$ belongs to $M(k)$. This follows by specializing prime-to-$p$ torsion, on which inertia at $p$ acts trivially. For any $\ell\ge5,\ell\mid p+1$, there is no $\ell$-torsion even in $M(k)$: the odd torsion decomposes under conjugation into rational torsion of $M$ and of its $(-d)$-twist. The former group is $\langle T\rangle$ by the fixed Mordell computation; the latter twist scales to $y^2=x^3-27$, which has 6 points modulo 5 and 12 modulo 7. These two good reductions exclude each $\ell\ge5$ by a prime-to-residue-characteristic injection. The same twist has rank zero, by its 3-isogeny with $y^2=x^3+1$ of rank zero. Hence $M(k)$ has rank one. In particular $G$ is primitive at $\ell$ even modulo torsion in $M(H)$. If it were divisible there modulo torsion, first divide the torsion summand by $\ell$ in the finite group of order prime to $\ell$. Its resulting exact division point would be unique in $M(H)$ and therefore rational, contrary to the known rational generator. We use normality of $H/\mathbf Q$ in this argument.

There is also no factor of two in the free content of $G$ over $H$. In the translated coordinate $X=x+3d$, $Y^2=X(X^2-9dX+27d^2)$. The standard 2-isogeny descent homomorphism is $[X]$ and sends $T$ to $[27d^2]=[3]$. At $G$, $x=d a_d/4$, where $a_d=96,960,5280,640320$ in order. The respective $a_d+12$ are three times $6^2,18^2,42^2,462^2$. Thus $G,G+T$ have descent values $[3d],[d]$. Neither has a half over $H$: adjoining $\sqrt{3d}$ to $k$ would supply $\sqrt{-3}$, and adjoining $\sqrt d$ would supply $i$. Both contradict unramifiedness of $H/\mathbf Q$ at 2 and 3. There is only one rational nonzero 2-torsion point over $H$, since the others require $\sqrt{-3}$; $T$ itself admits no half since $\sqrt3\notin H$. Removing the odd torsion leaves exactly the two cases just treated.

Here is the integral support computation, valid for any prime $\ell\mid p+1$, including $\ell=2$ (there is no $\ell=3$ in our range). Let $J_X\subset\{1,\ldots,a\}$ be the set of levels at which the rational rotation module generated by $S_0(X)$ has nonzero primitive order-$\ell^j$ component. The total in (1) ensures the trivial character occurs, since $a_p\ne0$ at a split CM prime. On this cyclic module the operator $1+\sigma+\cdots+\sigma^{n-1}$ agrees rationally with

$$
                 \ell^{a-|J_X|}\prod_{j\in J_X}\Phi_{\ell^j}(\sigma).

$$
The operators agree at 1 and at every other occurring character, on which both vanish. Both are integral, so their values on $S_0(X)$ agree in the free group itself. Primitivity of $G$ gives the actual bounds

$$
 a-|J_A|\le v_\ell(a_p),\qquad
 a-|J_F|\le v_\ell(a_p)+v_\ell(r),\qquad
 |J_A\cap J_F|\ge a-2v_\ell(a_p)-v_\ell(r).                         \tag{3}

$$
For $\ell=2$ the last summand vanishes. The normalization in (1) is essential to this argument.

When $\ell\nmid a_p$ every level occurs on the reference. For each nontrivial character of $C_n=\operatorname{Gal}(D_n/k)$ the CM neighbor is the conductor-$p$ Heegner point after the fixed modular map, up to the common sign and the fixed isogeny of the [conductor-$p$ theorem](R2119-a-conductor-p-heegner-eigenspace-and-simultaneous-division-at-the-original-mordell-poles.md). The same comparison for this sign uses $j(A/U)=(-4x(Y_U)/d)^3$: both lifts are in $H$ and $H\cap\mu_6=\{\pm1\}$; transitivity makes their sign common. Nonzero rational primitive projection implies nonzero projection for every conjugate complex character of that order. [Nekovář, *The Euler system method for CM points on Shimura curves*, §3.1 and Theorem 3.2](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf), consequently gives multiplicity exactly one in $M(D_n)\otimes\mathbf C$ at each such character. Its CM exclusion holds since all quadratic subfields of $H$ are unramified at 3 and the target's CM field is $K$. The trivial character has multiplicity one by the calculation of $M(k)$. Hence the actual rank of $M(D_n)$ is $n$.

## 2. Normal bases and the local test

In $\Lambda_n/\ell\Lambda_n$, $(\sigma-1)^{n-1}S_0(A)=\sum_i S_i(A)=a_pG\ne0$. In the group algebra $\mathbf F_\ell[C_n]=\mathbf F_\ell[u]/u^n$, $u=\sigma-1$, every nonzero ideal contains $u^{n-1}$. The map of this algebra into the reduced lattice taking 1 to $S_0(A)$ is therefore injective. Its target has the same dimension $n$; Nakayama lifts the $n$ conjugates to a $\mathbf Z_\ell$-basis. Apply the same calculation to $S_0(F)$ when $\ell\ne r$, or expand $S_0(F)=f(\sigma)S_0(A)$ in the first basis without this restriction. Applying trace in (1) gives $f(1)=r$. Complex conjugation fixes both zero-color sums and sends $\sigma$ to $\sigma^{-1}$; faithfulness of the basis gives the inversion identity. The group algebra is local with reduction augmentation its residue homomorphism, so $f$ is a unit exactly if $\ell\ne r$. A symmetric integral polynomial at $\zeta$ is a polynomial in $\zeta+\zeta^{-1}$ for odd $n$, by pairing exponents and using the recurrence for $\zeta^v+\zeta^{-v}$. Evaluation at $\zeta=1$ proves the claimed local congruence.

At $p=1\bmod6$ the CM Frobenius $\pi\in\mathcal O_K$ has norm $p$ and trace $a_p$. For $\ell=5\bmod6$ the residue ring of $\mathcal O_K$ is the field of $\ell^2$ elements. If both $p=-1$ and $a_p=0\bmod\ell$, then $\pi^2=1\bmod\ell$ gives $\pi=\pm1$ with norm 1, contradicting $p=-1\bmod\ell$. Thus every such $\ell\mid p+1$ applies; only the single prime $r$ can affect the second basis, and then at most one entire level is missing there by (3).

At any true $q\mid Z$, R1336 gives $q\ge2p-1$, $q\nmid 6dp$, and $v_q(j(F))=-6p\,v_qZ$. Every $p$-quotient of the Tate curve has a pole in its own invariant (parameters $q_T^p$ or $\zeta_p^b q_T^{1/p}$). Thus every normalized neighbor lies in the formal subgroup of the good $M$, at every chosen place, since its invariant is $(-4x/d)^3$. All $S_i(F)$ reduce to the identity. Reduction followed by projection to the $\ell$-Sylow of the finite residue group annihilates torsion of $M(D_n)$, whose order is prime to $\ell$. This map factors through $\Lambda_n$, by the unique extension of a homomorphism to a finite $\ell$-group. The $F$-basis forces it to be zero. Conversely its vanishing is tested on the reference basis. This proves (2), with no division by an unknown index or replacement of $F$ by a convenient alternative curve.

## 3. The joint division fields above the actual linear $p$-field

Hereafter $\ell\ge5$, $n=\ell^a\parallel p+1$, $\ell\ne r,d$, and $\ell\nmid a_p$. Let

$$
 P=\mathbf Q(A[p]),\qquad B_0=P K,\qquad
 B_t=B_0(M[\ell^t]),\qquad
 N_t=B_t\bigl([\ell^t]^{-1}S_i(A):i\in\mathbf Z/n\bigr)
       \quad(t\ge1).

$$
Adjoin all preimages here, so the definitions are intrinsic. These fields are Galois over $\mathbf Q$. The CM action on the $p+1$ lines has field $H$: the $p+1$ different $j(A/U)$ realize all conjugates of a generator over $k$ for the order of conductor $p$, and the projective action is the dihedral action on these lines. Its kernel on all lines consists of scalar matrices. Thus $[P:H]\mid p-1$, $[H:D_n]=(p+1)/n$, and $[B_0:D_nK]$ is prime to $\ell$. This calculation uses the full $\ell$-part of the projective orbit before adjoining $P$. The field $P$ is unramified at 3 by good reduction of $A$ there, hence $P\cap K=\mathbf Q$. It is also unramified at $\ell$ since $\ell\ne p,d$; when $\ell=5\bmod6$, exclusion of $d$ is automatic. Thus $B_0/\mathbf Q$ is unramified at $\ell$.

Put $\mathcal O=\mathbf Z_\ell[\zeta_3]$. First let $\ell=5\bmod6$, so this is the ring of integers of the unramified quadratic extension. The good supersingular curve $M$ has all its CM endomorphisms over $B_0$; its local Tate module is free of rank one over $\mathcal O$. Inertia at any $\ell$-place of $B_0$ realizes the full $(\mathcal O/\ell^t)^\times$. For detail, the height-two series $[\ell](T)/T$ has constant $\ell$, all intermediate coefficients up to degree $\ell^2-2$ divisible by $\ell$, and a unit at degree $\ell^2-1$. Thus each nonzero first-order point has valuation $1/(\ell^2-1)$, normalized at $\ell$. Given a point of depth $1/((\ell^2-1)\ell^{2j})$, the constant coefficient of $[\ell](T)-t(P)$ and its first unit coefficient give by the same Newton segment preimages of valuation $1/((\ell^2-1)\ell^{2j+2})$; all roots are formal. These denominators persist after maximal unramified base change. The inertia orbit of any primitive $\ell^t$-point has size at least $(\ell^2-1)\ell^{2t-2}$, the full size of the ambient unit group. This proves the assertion and gives the central scalar $-1$ over $B_0$, for every $t$.

For $\ell=1\bmod6$ one has $\mathcal O=\mathbf Z_\ell\times\mathbf Z_\ell$ and $M$ has ordinary good reduction. The two CM idempotents split the Tate module into rank-one factors. At a place above the first CM prime of $\ell$, inertia acts trivially on the étale factor and by the cyclotomic character on its ordinary connected complement (use determinant on the direct sum). At a place above the other prime, complex conjugation in the normal field $B_0/\mathbf Q$ interchanges the two idempotents. Unramifiedness of $B_0$ at $\ell$ gives the full local cyclotomic units on each active summand. Together these two inertia groups fill $(\mathcal O/\ell^t)^\times$, including the central scalar $-1$.

The division field is exactly as large as allowed:

$$
       \operatorname{Gal}(N_t/B_t)\simeq (\mathcal O/\ell^t)^n.       \tag{4}

$$
First the reference basis remains independent over $\mathcal O/\ell$ in $M(D_nK)/\ell$. For a relation with integer representatives $a_i+b_i\zeta_3$, conjugate by the element fixing $D_n$ and inverting $\zeta_3$. Subtraction and the invertibility of $\zeta_3-\zeta_3^{-1}$ modulo $\ell$ make the combination with coefficients $b_i$ divisible. A rational-coefficient combination divisible over $D_nK$ is divisible over $D_n$ modulo $\ell$ by trace, since the degree is two. Independence follows first for $b_i$, then $a_i$. The intersection $D_n\cap K=\mathbf Q$ was checked above. The same norm argument works from $B_0$ to $D_nK$ because that degree is prime to $\ell$.

If one of these nonzero residual combinations were divisible at $B_t$, its class over $B_0$ would inflate from $H^1(\operatorname{Gal}(B_t/B_0),M[\ell])$. That group is zero: the central $-1$ acts on the coefficients and its difference from 1 is invertible (equivalently compare the two 1-cocycle expansions of $zg=gz$). This includes $t>1$, for which a bare use of degrees prime to $\ell$ would fail.

Choose division points to identify the translations with a subgroup $U$ of $(\mathcal O/\ell^t)^n$. It is additive and stable under all diagonal CM units; in particular its residual image is a module over $\mathcal O/\ell$. In the field case the units and zero give all scalars. In the split case the units $(1,-1),(1,1)$ and division by two give both idempotents. A proper residual image therefore has a nonzero annihilating $\mathcal O/\ell$-linear form: in the split case take a nonzero functional on a deficient factor and zero on the other factor. Lifting its coefficients to actual integral CM endomorphisms and applying them to the $\ell$-division points obtained by multiplying chosen $\ell^t$-preimages by $\ell^{t-1}$ would give a division point over $B_t$ for the prohibited residual combination. Hence the residual image is full, and the usual lifting for a finite $\ell$-group gives all the translations in (4). This proof accounts for possible intersections with the full linear $p$-field and with higher CM torsion levels.

## 4. Finite tests in the four prescribed Frobenius cases

Condition (2) can be tested directly from the reference reductions at any candidate $q\nmid 6dp\ell$; it uses no splitting restriction on the candidate. Here are more explicit field degrees for four useful choices of the initial mod-$p$ and $\ell^t$-data. The counts below use only the finite levels just constructed. Write $R_t=\mathbf Z/\ell^t$. In $P$ prescribe the identity, or the chosen actual complex conjugation $c_A$ of $A[p]$. These have respective $p$-traces $2,0$ and determinants $1,-1$, and restrict to the identity or reflection on the $n$ colors. In $K$ independently prescribe either sign, and on $M[\ell^t]$ prescribe the identity for the positive sign and an actual complex-conjugation involution for the negative sign. These prescriptions give an actual element $b\in\operatorname{Gal}(B_t/\mathbf Q)$ of order at most two: $P\cap K=\mathbf Q$, and all CM units are available over $B_0$ to adjust any lift acting with the selected sign on $K$. In the negative case the stipulated action is semilinear on the rank-one $\mathcal O/\ell^t$, with fixed and negative summands of $R_t$-rank one each (over $R_t$, determinant $-1$, trace zero and two invertible). In the split coefficient algebra the CM involution exchanges the two algebra factors and its positive and negative $R_t$-ranks are still one each. In the $k$-split columns one can also prescribe the scalar $-I$ whenever present in the actual image on $A[p]$, with exactly the same color permutation and counts. Conditions may equivalently be imposed up to simultaneous conjugacy.

On the translation module $U$ in (4), $b$ acts by its action on the coefficient point and permutation of colors. Let $s$ be the $R_t$-rank of $U^b$, and let $s_G$ be the rank of the fixed submodule on the one copy $M[\ell^t]$ for the earlier rational mark $G$. For the indicated signs on $(k,K)$ the values are

$$
\begin{array}{c|rrrr}
 (k,K)&(+,+)&(-,+)&(+,-)&(-,-)\\\hline
 s&2n&n+1&n&n\\
 s_G&2&2&1&1 .
\end{array}

$$
For a reflection on an odd number of colors there is one fixed color and $(n-1)/2$ transpositions. On a transposed pair the fixed module has $R_t$-rank two with either coefficient sign. This proves the table.

Over this finite Frobenius fiber, every true denominator prime must satisfy a further condition fulfilled by exactly

$$
                       \ell^{-t s}                                   \tag{5}

$$
of its elements. After imposing just the corresponding return test for $G$, the fraction for all the coordinates is exactly $\ell^{-t(s-s_G)}$. In the completely split base case the test is complete splitting in $N_t$. To verify all four cases, choose an order-at-most-two lift $b_0$ of $b$ to $\operatorname{Gal}(N_t/\mathbf Q)$ (the kernel is an odd group; take a Sylow 2-subgroup in the inverse image of $\langle b\rangle$). For a lift $v b_0$, its square is the translation $(1+b)v$, uniformly distributed on $U^b$ since 2 is invertible. At an unramified good candidate $q$, this square represents Frobenius over the degree-two residue extension, which fixes the color coordinates and $M[\ell^t]$. A true $q$ has all the $S_i(A)$ of order prime to $\ell$ after reduction, also after this residue extension. Consequently each admits an $\ell^t$-division point there. All preimages are fixed since the differences are torsion already rational there; prime-to-$q$ étaleness identifies this test with $(1+b)v=0$. In the identity fiber squaring kills only the zero translation. For the rational mark, (1) and $\ell\nmid a_p$ identify the translation of its division fiber with the sum of the $n$ translations up to the unit $a_p$: choose a preimage for $G$, and the possible torsion difference from the sum is fixed by the squared Frobenius. Summation from $U^b$ onto $M[\ell^t]^b$ is surjective by placing a fixed coefficient on the fixed zero color. For this one-point test the fraction is $\ell^{-t s_G}$. Division gives the second fraction.

The fractions are Chebotarev proportions in precisely the finite Frobenius fibers indicated and are unchanged when simultaneous conjugates of $b$ are allowed. The test for $G$ is necessary for true index $r\ne\ell$, as is also immediate from the exact order $r$ at a good denominator prime. In each fiber (5) still requires further independent conditions after that single necessary test. No sufficiency for being a divisor of $Z$ is used.

## 5. Exponent ranges and the integral exception

If $p+1$ has two different odd prime divisors $5\bmod6$, at least one of their full powers supplies both actual normal bases, for every possible prime index $r$. More generally all such distinct primes except possibly $r$ supply them. Among primes $p=1\bmod6$ inert in the fixed $k$, the number of such prime divisors tends to infinity in relative density. Indeed for any finite selection of primes $\ell=5\bmod6$ disjoint from $6d$, the events $p=-1\bmod\ell$ are independent in prime density, each of probability $1/(\ell-1)$, by the prime number theorem for progressions and the Chinese remainder theorem. The sum of these probabilities diverges and the variance of the finite sum is at most its mean; Chebyshev followed by enlargement of the finite set proves the assertion for every fixed target number. The individual tests above apply without taking any density limit.

There is a different sparse exception when $r\nmid p+1$. If there is no common primitive order $\ell^j>2$ for *any* prime $\ell\mid p+1$, (3) implies $p+1\mid 2a_p^2$. Write $a_p=2x$ and $p=x^2+3y^2$, $x,y\in\mathbf Z$: the split CM Frobenius is 1 modulo 2 since the 2-torsion of $y^2=x^3-1728$ is full over $\mathbf F_p$ at $p=1\bmod3$, so it lies in $1+2\mathcal O_K\subset\mathbf Z[\sqrt{-3}]$. The integer $h=2a_p^2/(p+1)>0$ is less than 8 by Hasse and is 1 modulo 3. Thus

$$
             h\in\{1,4,7\},\qquad
             (8-h)x^2-3h y^2=h .                                     \tag{6}

$$
There are effectively $O(\log X)$ such candidate primes $p\le X$. Multiplication by $8-h$ gives a norm equation of fixed nonzero norm $h(8-h)$ in each of the real quadratic orders with radicand $3h(8-h)=21,48,21$; for the variable of the first square use $(8-h)x$. A fixed unit $>1$ of norm one in that order reduces any solution, up to sign, to one in a bounded interval in the first real embedding; the norm bounds its conjugate too, leaving finitely many effectively enumerable representatives. Each orbit in the original height box has $O(\log X)$ elements. For indices exceptional to this coprimality one still has the unconditional implication $p+1\mid 2r a_p^2$ under the same absence of common components.

As a direct two-primary range, for $p=7\bmod8$ the norm formula gives $y$ odd and $x=2\bmod4$, so $v_2(a_p)=2$. When $v_2(p+1)\ge4$, at least one of the reference orders $4,8,16$ therefore occurs. In the [all-exponent count](R2119-effective-counts-residue-classes-and-local-depths-for-all-original-cm-exponents.md) for marked $j$'s one may use $n\le16$ in the genus $1+n(p-1)^2/(2\gcd(n,2))$, giving $O(p^2)$ irrespective of the odd cofactor. If $v_2(p+1)\ge6$, at least one of $4,8,16,32,64$ occurs in **both** actual orbits, by (3). Wherever (3) or (6) gives a common nonquadratic primitive order, Nekovář's theorem places the two nonzero projected points in the same multiplicity-one character spaces; it need not give a rational scalar between the corresponding real points when the real cyclotomic field has degree greater than one. The full integral normal-basis and denominator conclusions above have their stated stronger hypotheses. None of the finite Frobenius proportions bounds an individual unprescribed largest divisor of $Z$.
