# The canonical two angular weights of the marked cross-ratios give exactly the original second-division-layer plane

**Proved.** Let $p>37$ and let the residual image of $E/\mathbf Q$ be the full nonsplit Cartan normalizer. Put $k=\mathbf F_{p^2}$, $N=p^2-1$, $L=\mathbf Q(E[p])$, and $L^+=L^{\{\pm I\}}$. In its Cartan choose a norm-one $g$ with $g^2\ne1$ on $E[p]$; the order-four or order-six CM element at a nonquadratic own prime is allowed. On the signed marks $E[p]^\times/\{\pm1\}$ take all cross-ratios $U$ of four distinct points and $V=(gU)/U$. On the signed Cartan use the even angular projector $e_j=N^{-1}\sum_{r\in k^\times}[r]^{-j}r$, over the unramified quadratic coefficient ring or its residue field.

Over $L$, for $\sigma\in G_L$ write

$$
        b(\sigma)=(\rho_{E,p^2}(\sigma)-I)/p\ \in\operatorname{End}_{\mathbf F_p}(E[p]).

$$
This uses any compatible lift of a marked basis; the residual congruence makes the formula independent of the lift. Let $\Phi_1$ be its component in the plane of anti-linear maps $x\mapsto a x^p$, complementary to the Cartan algebra of linear multiplications $x\mapsto ax$ in $\operatorname{End}_{\mathbf F_p}(k)$. Then the Kummer radical of the elementary abelian quotient detected by $\Phi_1$ is **exactly the span of the $j=2,2p$ angular parts of all $V$**. This equality concerns the actual specialized radicals; the original signed-field statement follows by the prime-to-$p$ descent below. In particular, at attained global depth $h=1$ these two angular lines give the actual first-exit plane, and at $h\ge2$ they specialize to zero. At an isolated own depth $\nu=h=1$ the first exit has nonzero localization at the own prime, so any ordinary $p$-split input formed from these angular parts specializes to zero. The statement imposes no conditions on denominators or on auxiliary good primes.

## Universal descent functions for the whole second layer

The classical divisor and Weil-function conventions are those in [V. S. Miller, *The Weil Pairing, and Its Efficient Calculation*, J. Cryptology 17 (2004), §§3–4](https://link.springer.com/content/pdf/10.1007/s00145-004-0315-8.pdf). The descent character needed here is proved directly below.

Use the generic full $p$-level modular curve with constants $\mathbf Q(\mu_p)$ and its universal marked elliptic curve. Work on a connected Weil-pairing component; the determinant action transports the constants in the usual full modular function field. For marked $p$-torsion $P\ne O$ choose $f_P$ with

$$
                       (f_P)=p[P]-p[O].

$$
For any $p$-point $Q$, choose a marked $S$ so that $S,Q+S$ both avoid $P,O$, and put

$$
                     H(P,Q,S)=f_P(Q+S)/f_P(S).

$$
The divisor is principal since $pP=O$. It has a function over the ground field, for example by Riemann--Roch over that field; changing its normalization cancels from the ratio. There are more than four possible auxiliary marks, so the required $S$ always exists. These ratios are units on the open characteristic-zero level curve. At the local ring of a smooth parameter, the horizontal divisor of $f_P$ is the indicated difference of two sections, and any vertical contribution is a multiple of the entire smooth integral fiber. The two disjoint evaluations cancel that multiple and both horizontal evaluations are units. Thus zeros and poles can occur only at cusps. Transport by a marked isomorphism takes $H$ to the ratio with transported indices, since the functions with transported divisor differ by a common scalar. Simultaneous negation of the three labels gives the same ratio by applying $[-1]$. In particular all the $H$ used on an original curve lie in $L^+$.

To compute their Kummer characters after specializing, work first over $L$. Choose a ground-field function $h_P$ with divisor $[p]^*([P]-[O])$: summing the points above $P$ and above $O$ in the elliptic group gives difference $pP=O$, so this ground-field divisor is principal. Now $f_P\circ[p]$ differs from $h_P^p$ by a scalar. For $[p]R_Q=Q,\ [p]R_S=S$, an actual $p$th root of $H$ is

$$
                         h_P(R_Q+R_S)/h_P(R_S).

$$
Translation by any $T\in E[p]$ multiplies $h_P$ by the constant character $h_P(Z+T)/h_P(Z)$, the Weil pairing with $P$ up to the fixed convention for its order. These characters are a perfect dual as $P$ varies. Directly, if this character is trivial, $h_P$ is invariant under all deck translations of $[p]$, so descends through $[p]$ to a function with divisor $[P]-[O]$, forcing $P=O$. The group law in $P$ gives the product rule up to the fixed pairing convention. Under $\sigma\in G_L$, the increments of $R_S$ cancel in the displayed quotient, leaving precisely the Weil character of $\sigma R_Q-R_Q=b(\sigma)(Q)$. Thus as $P,Q$ vary the characters of the $H$ span the dual, twisted by $\mu_p$, of the actual image of $b$. No choice of independent lifts or normalization of $f_P$ changes these classes.

On the Cartan, conjugation on the two anti-linear weights has exponents $1-p,p-1$. Duality and the Weil twist of exponent $p+1$ give precisely $2p,2$. Conjugation on the Cartan-algebra subspace is trivial and its twisted dual has angular exponent $p+1$. Since $\det g=1$ and $g^2\ne1$, $g-1$ kills the latter and is invertible on each of the former. Hence $(g-1)H$ gives precisely the radical for the anti-linear component of $b$ on every specialization. This component is either zero or the whole irreducible plane under the full normalizer.

## The common integral lattice and primitivity of its descent-function input

Inside the universal modular units take the group generated jointly by all $(g-1)H(P,Q,S)$ and all $(g-1)U$. Quotient by its roots of unity and denote the resulting lattice by $\Lambda$. An element of zero divisor is a constant in $\mathbf Q(\mu_p)$, fixed by $g$. The norm under the signed group generated by $g$ is one on every generator, hence this constant has order dividing the signed order of $g$, prime to $p$. Thus the divisor map embeds $\Lambda$ into the integral cusp permutation module, with no effect from the dropped constants on reduction modulo $p$. The signed Cartan acts regularly on the $N/2$ cusps, indexed by the nonzero Tate component functionals modulo sign. Therefore, over $\mathcal O=\mathbf Z_{p^2}$, each $e_j(\Lambda\otimes\mathcal O)$ has rank at most one. All equalities below are in this **joint lattice**; no saturation of a subgroup of cuspidal divisors is assumed.

At the generic point the second-level image already contains the full traceless matrix algebra. Indeed analytically the connected cover $X(p^2)\to X(p)$ over the cyclotomic constants contains the deck changes $I+pB\bmod p^2$ for every trace-zero $B$: the special-linear full marking lifts modulo $p^2$, reduction $\mathrm{SL}_2(\mathbf Z)\to\mathrm{SL}_2(\mathbf Z/p^2)$ is surjective, and its kernel of reduction to level $p$ modulo $p^2$ consists exactly of these matrices. The signed quotient does not remove any nonidentity such element for odd $p$. Equivalently one may first base change to $\mathbf C$, where this is the covering defined by $\Gamma(p^2)\subset\Gamma(p)$. Sign does not change the generic $p$-primary congruence kernel. In particular its anti-linear component is nonzero and contains the full anti-linear plane (its elements are traceless). The preceding direct descent-function calculation applies at this generic fiber as well. Consequently the images of the descent-function generators modulo $p$ in the Kummer radical are nonzero on both conjugate angular weights. Thus on each of these weights the descent-function subgroup maps nontrivially to the reduction of the joint integral line $\Lambda$. It generates that line over $\mathcal O$ by Nakayama. This argument makes no use of ordinary ideal classes or of a local comparison of two global maps.

## Primitivity of the raw four-point input

It remains to prove the reverse integral primitivity for cross-ratios. Take the cusp functional $B(v)=\mathrm{Tr}_{k/\mathbf F_p}(v)$, and use the [signed Tate cusp formula](R2119-vanishing-of-all-interior-even-cyclotomic-moments-at-the-actual-split-poles.md). For $j=2$, the $B$-coordinate of the divisor of $e_2 U$ is

$$
 \frac{\Xi(\mathbf x)}{2pN}
 \left(\sum_{B(v)=1}[v]^{-2}\right)
 \left(\sum_{s=1}^{p-1}[s]^{-2}s(s-p)\right),
 \qquad
 \Xi(\mathbf x)=\sum_\delta [z]^2.

$$
Here the four signed pairs are $(a,b),(c,d),(a,c),(b,d)$ with signs $+,+,-,-$, and $z$ takes both the sum and the difference within each pair. Multiplication by $g-1$ adds the unit $g^2-1$ in the corresponding character. The scalar parenthesis is $-1\bmod p$. In the affine parenthesis the reciprocals of the trace-one points are the $p$ roots of $X^p-X^{p-1}-1$; their square sum is $1$ by the first two Newton identities. Both parentheses are therefore units.

We show that there is a tuple of nonzero **rational labels** on one $\mathbf F_p$-line, pairwise distinct up to sign, with $v_p(\Xi)=1$. Every $\Xi$ is divisible by $p$ by the parallelogram identity. Suppose for contradiction they were all zero modulo $p^2$. For $n\in\mathbf F_p$ put $H(n)=[n]^2\bmod p^2$, $H(0)=0$, and write $X=\mathbf F_p^\times/\{\pm1\}$. For distinct $a,b$ in $X$ put

$$
                        K(a,b)=H(a+b)+H(a-b).

$$
Evenness makes this independent of both choices of signs. Our supposition says $K(a,b)+K(c,d)=K(a,c)+K(b,d)$ for every ordered quadruple of distinct labels. Hence there are unique $s_a\in\mathbf Z/p^2$ with $K(a,b)=s_a+s_b$ off the diagonal: for one base $o$, the value $K(a,b)-K(a,o)-K(b,o)$ is constant on distinct $a,b\ne o$, by comparison through a fourth point. Divide that constant by two to obtain the coefficients, with its negative half at $o$. Uniqueness follows from testing three distinct indices and invertibility of two. Multiplicative homogeneity $K(ta,tb)=H(t)K(a,b)$ then gives $s_{ta}=H(t)s_a$, by uniqueness. Thus $K(a,b)=c(H(a)+H(b))$ with $c=s_1$. Modulo $p$ this forces $c=2$, for example at $a=2,b=1$ since $p>37$.

Write $c=2+pC$ and, for the **integer representatives** $1\le n\le p-1$, put $F(n)=(H(n)-n^2)/p\bmod p$. For $2\le n\le p-2$ the two signed labels $n,1$ are distinct, and both integers $n-1,n+1$ remain in the chosen range. Substitution into $K(n,1)$ yields

$$
                    F(n+1)-2F(n)+F(n-1)=C(n^2+1).

$$
The values on the full interval $1,\ldots,p-1$ therefore agree with a polynomial of the form $P(n)=B_4 n^4+B_2 n^2+A n+B_0$ over $\mathbf F_p$: choose $12B_4=C,\ 2B_4+2B_2=C$ and choose its affine part at the first two indices. Reflection $H(p-n)=H(n)$ gives $F(p-n)=F(n)+2n$ modulo $p$, so $A=-1$. On the other hand $H(2n)=H(2)H(n)$ gives $P(2n)=4P(n)+P(2)n^2$ for $1\le n\le(p-1)/2$, where $2n$ is still an integer in the chosen range. This polynomial identity holds identically because its degree is at most four and there are more than four arguments. Its linear coefficient gives $2A=4A$, a contradiction. This proves the tuple assertion for every $p>37$.

Its $e_2(g-1)U$ divisor has a unit coordinate. In particular it is primitive in the joint angular lattice since a multiple of $p$ there would have every cusp coordinate divisible by $p$. Galois conjugation of the unramified coefficient ring gives the same assertion at $2p$. Together with the generic primitivity of the descent-function span this gives equality of the two universal angular submodules modulo $p$, indeed of their $\mathcal O$-lines. Evaluating the resulting finite $\mathbf F_{p^2}$-linear relations uses only integer exponents modulo $p$ after descent of scalars. Every universal unit is defined and nonzero at every smooth characteristic-zero marked curve, so the equality specializes on each original $E$, even if its common image becomes zero.

## Consequences for the actual tower

Restriction on Kummer classes from $L^+$ to $L$ is injective by norm since the degree is two; the signed generators already lie in $L^+$ and $\mu_p\subset L^+$. The same universal relations and their common specialization thus describe the signed radical, and adjoining its roots after base change gives the specified actual quotient over $L$. For the global Cartan depth $h$, the first off-Cartan component modulo $p^2$ is nonzero exactly at $h=1$; it is the actual first-exit homomorphism there. To see the equivalence directly, if $b(G_L)$ is contained in the Cartan algebra, the off-Cartan divided cocycle factors through the prime-to-$p$ residual normalizer and is a coboundary; a lifted change of marking realizes containment in the lifted normalizer modulo $p^2$. Conversely such containment forces that component to vanish. At $\nu=h=1$ the [original type calculation](R2119-the-own-prime-type-character-on-torsion-cross-ratios-and-neighboring-discriminants.md) proves the actual first exit has nonzero localization at the own prime. Its irreducible Kummer radical can have no nonzero $G$-stable subspace whose extension is everywhere split above $p$. In particular a good prime with zero Frobenius in the actual first-exit plane has zero residue in the canonical marked angular packet as well. Other angular weights are not covered by this identification.

## Exact trace readout at a genuine good prime

At a good or quadratically good inert $\ell\ne p$, let $\Pi$ be the Frobenius on the Tate module of the good local twist, $a_\ell$ its integer trace, and $t=2r$ its order on signed $p$-labels. Thus $p\mid a_\ell$, $p\nmid r$, and $\bar\Pi$ is an invertible anti-linear matrix. Cayley--Hamilton gives

$$
 \Pi^{2r}=(-\ell)^r I+r(-\ell)^{r-1}a_\ell\Pi\pmod {p^2}.

$$
Normalize its residual sign over $L^+$. The anti-linear component is nonzero exactly when $p^2\nmid a_\ell$. By the equality of radicals proved above, the two canonical angular residues of a primitive rational-label tuple are nonzero exactly under this same condition. A common nonzero change of the Weil-pairing or residue-logarithm convention does not affect this test. In particular they both vanish whenever $a_\ell=0$; they cannot produce a second independent plane at a short inert prime where the first exit vanishes.

If instead the residual good Frobenius belongs to the Cartan and is nonscalar, its normalized $t$-th power commutes with it. Its first congruence coefficient therefore belongs to the centralizer of that nonscalar matrix, namely the Cartan algebra. All canonical angular residues again vanish. This statement deliberately retains the nonscalar condition.

This is an exact identification of an existing torsion source, not an absolute exclusion of exceptional primes. The ordinary inputs in the other angular weights must be tested separately. In particular no argument that cancels only the own-prime localization of two purportedly independent canonical planes can establish their global independence: the two global sources here have already been identified.
