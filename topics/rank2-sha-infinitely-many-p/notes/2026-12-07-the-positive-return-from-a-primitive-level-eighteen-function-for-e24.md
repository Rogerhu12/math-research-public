# A primitive level-eighteen rational function for both full tame projections of $E_{24}$

Let $E':y'^2=x'^3-648$, $K=\mathbf Q(\omega)$, $\epsilon=-\omega^2$, $\delta=\sqrt{-3}$ and $A=E'[72]$. Take the orbit $\mathcal P$, the six classes $S_j=[\epsilon^j]\mathcal P$, the function $W=y'^2/x'^3$ and the original rational unit $U$ of [the rational-unit proof](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). Each $S_j$ has $432$ points. The original divisor is $m=\sum_jm_j[S_j]$ with $m_j=(2,1,-1,-2,-1,1)$. For functions use the multiplicative operators
$$
 \mathcal T F(P)=\prod_{T\in\mathcal P}F(P+T),\qquad
 \mathcal M F(P)=\prod_{j=0}^5 F([\epsilon^j]P)^{m_j}.
$$
The plus in the first operator matters. The polynomial $Q$ in the certificate below is monic of degree $27$. Put $x=x'/6$ and
$$
 B_*(P)=Q(\omega x)Q(\omega^2x)/Q(x)^2 .
$$
Its entire divisor is supported on primitive $18$-division points. The unprojected product is $\mathcal T B_*=U^{-3}$. In particular the exact identities are
$$
 \mathcal M\mathcal T B_* =U^{-18},\qquad
 P_a\log U(S)=-\tfrac13 P_a\log\mathcal T B_*(S)
       \quad(a=1,p),                                               \tag{1}
$$
for the primitive strict $p$-division point $S$ and the two original tame projections at every sufficiently large inert $p$. The $432$ factors $B_*(S+T)$ are regular units in the corresponding tubes. The usual $\Sha$ bound in [the all-inert comparison, (3)–(6)](2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md) therefore applies with this replacement, including its coupled fifth digit. It requires the complete translated product.

## Additive Fourier calculation

Identify $A$ with $\mathcal O_K/(72)$ using the original marked generator. On its units the six classes are the fibres of the primitive character $w$; extend multiplicative characters by zero on nonunits. The function $m=w+w^{-1}$ is independent of reversing the choice of sixth root. Both summands are primitive at the top dyadic and ternary layers. Each other power of $w$ loses at least one top layer: even powers kill the top dyadic sign, and $w^3$ kills the top cubic phase. In fact the dyadic part of $w^2$ factors through $(\mathcal O_K/(2))^\times$, since its order divides three.

Take an additive Fourier transform using any primitive pairing. At primitive frequencies $t$ one has
$$
 \widehat m(t)=g_+ w^{-1}(t)+g_- w(t),\qquad
 \widehat{1_{\mathcal P}}(t)=\widehat m(t)/6,\qquad
 g_+g_-=w(-1)|A|=-5184 .
 \tag{2}
$$
At the other frequencies $\widehat m=0$. These Gauss-sum facts follow by translating by the kernel of a proper conductor; for a primitive character, orthogonality gives its absolute Gauss norm $|A|$, and changing sign in the inverse character supplies $w(-1)=-1$. The indicator of $\mathcal P$ is the average of all six characters on the units. Thus only the two primitive terms survive on the indicated frequencies.

The Fourier transform of $\operatorname{div}(\mathcal T U)$ is $\widehat m(t)\widehat{1_\mathcal P}(-t)=-\widehat m(t)^2/6$ on this support. It is even. Its dyadic frequency coordinate depends only on reduction modulo $2$, including all frequencies vanishing modulo $2$ where it is zero. Fourier inversion then puts the spatial dyadic support in $E'[2]$. Hence all poles and zeros are in $E'[18]$. The rational function $\mathcal T U$ is even: its quotient by its reflection is constant, and at $O$ its order $\sum_{T\in\mathcal P}m_T=864$ is even. In particular the two odd $p$-angle projections of this first product vanish exactly.

The transform for two successive positive-orbit translations is $\widehat m^3/36$. Its characters $w,w^{-1}$ together contribute $(3g_+g_-/36)\widehat m=-432\widehat m$. Its remaining character has order two. The integer operator $\mathcal M$ multiplies the first two characters by $6$ and kills the other. Therefore
$$
 \mathcal M\mathcal T^2 U=U^{-2592}.                               \tag{3}
$$
There is no multiplicative factor: the divisor of $\mathcal T^2 U$ is odd by (2), so this product is regular and nonzero at $O$, where applying $\mathcal M$ gives $1$.

## The rational mother

The [exact JavaScript certificate](../scripts/e24-level-eighteen-positive-return.js) computes the divisor convolution on the $324$ points of $E'[18]$ by good reduction at $71$, using the same marked points as [the six-orbit certificate](2026-12-07-the-six-primitive-orbits-and-the-steinberg-equation-on-e24.md). Reduction is injective on $A$, so these are characteristic-zero integer multiplicities. An annihilator $(2^i\delta^j)$ signifies exact order as an $\mathcal O_K$-module element. The nonzero rows are
$$
\begin{array}{c|r|r}
(i,j)&\operatorname{ord}(\mathcal T U)&\#\\\hline
(0,0)&864&1\\
(1,0)&-288&3\\
(0,1)&-432&2\\
(1,1)&144&6\\
(1,4)&48&108\\
(1,4)&-96&54
\end{array}
$$
All rows are divisible by $48$. The $54$ negative primitive marks have $27$ distinct $x=x'/6$ coordinates. They are a rational divisor, since $\mathcal T U$ is rational and this order distinguishes them. Their monic polynomial $Q\in\mathbf Z[x]$ is given by its coefficients in increasing order:
$$
 \begin{aligned}
 Q:\quad &-5159780352,\ 46438023168,\ -185752092672,\ 421812043776,\\
 &-611433971712,\ 617238724608,\ -477279682560,\ 315714060288,\\
 &-186074578944,\ 85870927872,\ -21579706368,\ -4743235584,\\
 &8131580928,\ -3867595776,\ 867801600,\ -640680192,\\
 &608767488,\ -121398912,\ -127795968,\ 104011776,\\
 &-41492736,\ 11307600,\ -2210976,\ 323352,\\
 &-37044,\ 2700,\ -108,\ 1
 \end{aligned}
$$
In this normalized $x$ coordinate one can compute multiplication using $y^2=x^3-3$ (a change of $y$ alone after scaling). If $x([k]P)=N_k/D_k$ in this model, the monic polynomial of all $81$ primitive $18$-division $x$-coordinates is
$$
 (N_6^3-12D_6^3)/(N_3^3-12D_3^3).
$$
Indeed the target $x^3=12$ consists of the non-$\delta$ three-division points, and subtracting the $[3]$-preimages removes the trivial dyadic part. This gives $Q$ integral, as the primitive polynomial is monic integral. The coefficients printed above were found by lifting at $71$; the certificate verifies divisibility **in $\mathbf Z[x]$** and vanishing exactly at the specified negative orbit in the reduction. The full primitive polynomial has simple reduction, so this identifies the factor uniquely. The other two $27$-element sets are its $\omega$-rotations. For example $\operatorname{Gal}(\overline K/K)$ acts through $\ker w$ on the $72$-level, and its image at $18$ is $\ker(w^2)$ of index three: the kernel of reduction on the dyadic side has $w$-image exactly $\{\pm1\}$. The three unit rotations permute its three primitive orbits transitively.

Define
$$
 H(P)=\frac{x'^3+5184}{x'^3(x'^3-648)},\qquad B=H^3 B_*.
$$
The divisor in the table is exactly $48\operatorname{div}B$. Indeed $H^3$ supplies the first four rows and the quotient $B_*$ the last two. In the normalized coordinate $H=6^{-3}(x^3+24)/(x^3(x^3-3))$. At $O$ the Néron leading coefficient of $B$ is $1$ and its order is $18$. Thus $\mathcal T U=c B^{48}$ for a rational scalar. The next section gives $c=648^{144}$; knowing the scalar is unnecessary for the return through $\mathcal M$. Equations (3) and the normalization at $O$ yield $\mathcal M\mathcal T B=U^{-54}$. Finally
$$
 H=(9-8W)(1-W)/(648W).
$$
In the notation $[h]=\prod_T h(W(P-T))^{m_T}$, the full Lattès identities [in (9)](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md) give the weighted product for $H$ as $U^{12}$. Since $H$ is rotation invariant, the plus translation in $\mathcal T$ reverses $m$ and gives $\mathcal M\mathcal T H^3=U^{-36}$. Division proves (1).

## The exact forward constants

Let $c_T$ be the leading coefficient of $U$ at $T$ in a translated parameter with Néron tangent $1$. Put $C_j=\prod_{T\in S_j}c_T$. All these products are in $K^\times$ and are integral units away from $2,3$. Indeed the orders of the tame differences are preserved at all other primes and the elementary factors $W$ have unit leading term there. The complete calculation is
$$
 C_j=2^{216m_j}3^{288m_j}=648^{72m_j}.                             \tag{4}
$$
Here are details permitting a reproduction without large number fields. For a complete kernel $E'[2^i\delta^j]$ take the product of the leading coefficients of $W$ over this kernel. Write a norm of $W$ up to a root of unity as $2^a3^b W^n(1-W)^h$. Norms by $2$ and by $\delta$ on $(a,b,n,h)$ respectively give
$$
 (4a-6n-6h,4b+6n,0,n+h),\qquad (3a-6n-6h,3b+3n,n,-n).
$$
These follow directly from the two Lattès maps in [the positive-product calculation](2026-12-07-the-six-primitive-orbits-and-the-steinberg-equation-on-e24.md). Substitute $[2^i\delta^j]P$ in the target norm. Since $1-W$ has initial term $648 z'^6$ at $O$, the two resulting valuations are $a+(3+6i)h$, $b+(4+3j)h$, normalized by $v_2(2)=v_3(3)=1$. Two ordinary successive differences in the indices recover the valuations for exact annihilator.

For the norm over $S_k$ of the leading terms of the positive product $U_0(P)=\prod_{T\in\mathcal P}W(P-T)$, count the exact annihilators of $T-T_0$, $T\in S_k$, with any fixed $T_0\in\mathcal P$. Multiply each count by $432$ and by the corresponding exact-annihilator valuations divided by the size of that annihilator orbit. This averaging is valid: the pairs are invariant under the Galois group $\ker w$, acting transitively on $\mathcal P$, and adjoining rotations makes the local multiplicities uniform on the full stratum. Rotation changes a leading coefficient only by a root of unity. More explicitly, multiplying the products over all six rotations makes each possible difference in a fixed stratum occur the same number of times. The resulting six valuation pairs are
$$
 \begin{split}
 &(-370224,279648),\quad(-374544,280800),\quad(-375192,278208),\\
 &(-369792,281952),\quad(-375192,278208),\quad(-374544,280800).
 \end{split}
$$
For $U$ take their cyclic convolution with $m$, obtaining $(216m_j,288m_j)$. The remaining ambiguity in $K$ is $\mu_6$. Direct multiplication of all leading terms in the original $71$-model gives residues $(29,10,64,49,64,10)$, equal to $648^{72m_j}\bmod71$ in each case. The Néron rescaling from $E_1$ contributes $a^{432m_j}=(-648)^{72m_j}$ here, $a=\delta24^{1/6}$. Reduction is injective on $\mu_6$, giving (4). This also supplies the constant $\mathcal T U/B^{48}$ from $j=0$.

To relate (4) to the original whole Frobenius quotient write $Y$ for the translated strict Lubin–Tate coordinate, $q=p^2$, $M=q-1$. At a primitive mark $T$ remove from $p^{-1}\log(U([-p]P)/U(P)^q)$ the exact singular term $m_Tp^{-1}\log(1-pY^{-M})$. Its remaining constant is
$$
 p^{-1}\{\log_p c_{[-p]T}-q\log_p c_T\}.
$$
This follows by factoring $U(T+P'(Y))=Y^{m_T}u_T(Y)$ and using $[-p]Y=Y^q-pY$. The sum over $S_j$ is $(1-q)\log_p C_j/p$ since $[-p]$ permutes this orbit at every good inert prime. The labels $j$ carry the original vector $m_j$, while the first translated function is even in its **variable** and its two native odd projections vanish. In the $E_1$ Néron frame the preceding leading-coefficient products are all $1$; the monomial in (4) equals the sextic change of tangent. The second translation in (1) recovers the whole original projections and requires the actual $432$ translated germs of $B_*$. Their nonvanishing to the required depths for infinitely many varying primes remains unresolved.

## The unprojected return and the degree-twelve function

Choose the additive pairing in (2) as $(t,b)\mapsto\exp(2\pi i\,\operatorname{Tr}_{K/\mathbf Q}(tb/(72\delta)))$, which is perfect since $(\delta)$ is the different. Its value at $\bar b$ for $t=1$ equals its value at $-b$. The finite source satisfies $w(\bar b)=w(b)^{-1}$ by [the character calculation](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). Substituting $\bar b$ in the defining Gauss sum therefore gives $g_-=-g_+$ and $g_+^2=5184$. For a sixth root $w$ one has $(w^{-1}-w)^3=-3(w^{-1}-w)$. Thus the entire Fourier transform $\widehat m^3/36$ equals $-432\widehat m$. The order-two component vanishes before any projection.

Put $h=648H=(9-8W)(1-W)/W$. Its divisor is the additive convolution
$$
 (4[O]-[E'[2]])*(3[O]-[E'[\delta]]) .
$$
Its transform is $12$ times the indicator of the primitive additive frequencies. This follows by orthogonality to the two kernels; the two subtractions remove exactly frequencies divisible by $2$ or $\delta$. Hence $\operatorname{div}\mathcal T h=-2\operatorname{div}U$. Precisely $N_2h=N_\delta h=1$. For example the Lattès polynomials give $N_2(9-8W)=729$ and $N_\delta(9-8W)=-27W/(1-W)$. Combining with the earlier norms of $W,1-W$ gives the claim. The full primitive set is a union of complete $[2\delta]$ fibres and $h$ is rotation invariant. Therefore $\mathcal T h(O)^6=1$; real conjugation and positivity on real primitive points fix the sign. This proves $\mathcal T h=U^{-2}$.

Since $\mathcal T U=648^{144}B^{48}=h^{144}B_*^{48}$, the full divisor identity for $\mathcal T^2 U$ now gives
$$
 \operatorname{div}\mathcal T B_*=-3\operatorname{div}U .
$$
The certificate also checks this separately by adding all $162\cdot432$ signed translated divisors and comparing every multiplicity. For the constant, $N_2B_*=1$. Indeed for each primitive $9$-division ternary component the three nonzero binary components give the three $w^2$-classes, with orders $1,1,-2$. The dyadic part of $w^2$ is nontrivial on $\mathbf F_4^\times$: equivalently the computed negative primitive orbit projects bijectively onto the $54$ primitive $9$-division points under $[2]$. This can also be checked directly on the $54$ certified points. At $O$ the kernel product equals $1$, because the three nonzero dyadic $x$ coordinates rotate cyclically in the definition of $B_*$ and $B_*(O)=1$. In particular $N_4B_*=1$. The preimage by $[4]$ of $[4]\mathcal P$ is exactly $S_0\cup S_3$: its image has size $54$ by the reduction of $\ker w$ to $\ker w^2$ on level $18$. The set $[4]\mathcal P$ is closed under negation since $w^2(-1)=1$. Evenness of $B_*$ gives $\mathcal T B_*(O)^2=1$. It is positive on real primitive points by its conjugate pair of numerator polynomials; nonreal points occur in conjugate pairs. Thus, before all tame or local projections,
$$
 \boxed{\quad \mathcal T h=U^{-2},\qquad
 \mathcal T B_*=U^{-3},\qquad \mathcal T(B_*^2/h^3)=1.\quad}
$$
The fixed mothers on the left are regular units at every primitive $72$-mark. This exact comparison retains all differences of the marked functions before applying the usual $\Sha$ test. A lower bound for the original angle at infinitely many primes would still require a nonvanishing result for this complete translated product.
