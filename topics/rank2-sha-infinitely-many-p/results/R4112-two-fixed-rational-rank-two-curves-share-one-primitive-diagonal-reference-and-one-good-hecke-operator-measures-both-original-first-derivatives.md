# R4112 — Two fixed rational rank-two curves share one primitive diagonal reference and one good Hecke operator measures both original first derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-fixed-rational-rank-two-curves-share-one-primitive-diagonal-reference-and-one-good-hecke-operator-measures-both-original-first-derivatives.md)。以下保留全部证明正文。

# Two fixed rational rank-two curves share one primitive diagonal reference and one good Hecke operator measures both original first derivatives

Put $K=\mathbf Q(\sqrt{-3})$ and use the same CM type for all characters. Write $A=\psi_{-200}$, $A'=\psi_{-648}$ and $B=\psi_{-45000}$ for the characters of $y^2=x^3+d$. The [fixed certificates](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md) give rank two and sign $+1$ for both targets. Their rational point pairs are $(6,4),(9,23)$ and $(18,72),(9,9)$, respectively. The curve of $B$ has nonzero central value. In the cubic twist group of the seed $-8$, the three parameters are $5,9,75$. Since $75^2/(5\cdot9)=125$ is a cube, there is a nontrivial cubic character $\eta$ such that
$$
                        A=B\eta,\qquad A'=B\eta^{-1}.                   \tag{1}
$$

There are three fixed triples of modular forms, with the **same** weight-two form, the same two global CM constituents $X,Y$ and the same reversed rank-zero Kato line at $Y$. Two triples have $A,A'$ respectively as their varying fourth constituent. The third is a common four-centre reference with primitive central class. On a positive-density set of ordinary study primes a single fixed good Hecke operator on the sum of the three actual diagonal inputs measures both unmodified first derivatives. Its resulting four-by-four Hankel matrix has rank exactly two plus the number of nonzero target derivatives. The two always present dimensions come from an explicitly nonzero first derivative on the reference, even if both target derivatives vanish.

## The fixed triples

Choose distinct odd split primes $\ell_1,\ell_2,\ell_3$ outside all old data, all larger than five. Choose fixed nontrivial characters $\epsilon,\theta,\rho$ of $\ell_i$-power order in their respective anticyclotomic ring class towers. Set $F=B\epsilon$ and use the weight-two form attached to $F$. The pairs of finite-order inducing characters for the two theta inputs are
$$
 (g_1,h_1)=(\epsilon\theta,\eta\theta),\qquad
 (g_2,h_2)=(\eta\epsilon\theta,\theta),\qquad
 (g_0,h_0)=(g_1\rho,h_1\rho^{-1}).                                     \tag{2}
$$
A finite character and its theta form are distinguished by context. All three products $g_i h_i$ agree. In the order $Fgh,Fg^ch^c,Fgh^c,Fg^ch$, the four actual global constituents are
$$
\begin{array}{c|cccc}
 i&1\text{st}&2\text{nd}&3\text{rd}&4\text{th}\\\hline
 1&X&Y&A'\epsilon^2&A\\
 2&X&Y&A\epsilon^2&A'\\
 0&X&Y&A'\epsilon^2\rho^2&A\rho^{-2}
\end{array}
\qquad X=A\epsilon^2\theta^2,\qquad Y=A'\theta^{-2}.                   \tag{3}
$$
At each choice of a new split prime the global sign stays positive. In the first tower choose $\epsilon$ so both $A\epsilon^2,A'\epsilon^2$ have nonzero centres. In the second choose $\theta$ so both $X,Y$ have nonzero centres, and in the third choose $\rho$ so the last two entries of row zero have nonzero centres. At each step these are finitely many applications of the one-variable CM nonvanishing theorem used in [Castella, Proposition 6.1.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf); a sufficiently deep character works simultaneously, since squaring permutes characters of odd prime-power order. This makes the choice once, independently of $p$.

At the old places of $\eta$, at most one finite input in each row ramifies over $K$. At $\ell_1$ again at most one finite input ramifies. At $\ell_2$ and $\ell_3$ the weight-two form is unramified. At the ramified quadratic prime the unramified inducing character contributes only the single discriminant factor. Thus the squarefree common-level condition (T) holds in every row. The three central characters have product one. Choose study primes splitting in the old fields and the fields of $\epsilon,\rho$ but with $\theta(\mathfrak p)\ne1$. The odd $\ell_2$-extension is disjoint from the base, which is unramified at $\ell_2$; inertia generates this anticyclotomic group since the class number of $K$ is one. Chebotarev gives positive density. One may include any fixed unramified-at-$\ell_2$ coefficient requirements in the splitting base, and retain larger coefficient integers where necessary. All the weight-one roots are then distinct modulo $p$, while the weight-two roots have distinct slopes. Delete fixed bad primes. If necessary delete the zero-density set $a_p(B)^M=1\bmod p$ for one fixed multiple $M$ of the character orders, using the rational CM trace bound and the fixed-trace count as in the integral comparison below.

Use the constant slice $W_1=0,W_2=T$ of [the crossed comparison](../notes/2026-12-14-the-entire-original-cm-point-quotient-is-the-explicit-regulator-of-a-fixed-rank-zero-kato-line-in-a-crossed-diagonal-family.md). Write $\Delta_i(T)$ for its diagonal classes, projected to the common $Y$ with its fixed CM identification, and $z_p=\Delta_0(0)$. Equations (3), Castella's Theorem A and explicit reciprocity give all three classes in the same global rank-one space. The centre of the reference is nonzero and the other two central classes are zero. Indeed their regulators squared are the same two nonzero fixed-centre factors times the third Katz factor evaluated at the inverse argument and the fourth at $T$, up to nonzero constants. At the centre the third factor never vanishes and the fourth factor vanishes exactly for rows one and two. The central rank-zero $Y$ has injective singular localization on its reversed global line.

We record why the primitive statement is insensitive to the coefficient field of $F$. In the [integral local and four-centre proof](../notes/2026-12-14-integral-local-reciprocity-and-a-primitive-rank-zero-diagonal-class-in-the-fixed-original-crossed-family.md), the residual local $H^0,H^2$ vanish after the trace exclusion and the localized rank-one logarithm is an integral isomorphism. The four fixed nonzero centre values are units after fixed CM periods and the displayed ordinary Euler factors. For the fixed weight-two CM newform $F$, the weight-two congruence exclusions are still finite, by separation of the finitely many newforms in its fixed tame level and ordinary weight-two control. Its Petersson factor relative to a common CM period is a fixed nonzero algebraic number up to the universal area normalization. One may see this without a rational elliptic quotient: over a fixed number field the modular factor of $F$ is isogenous to a power of a CM elliptic curve (restrict its Hecke characters beyond their finite twist fields). Pull the fixed algebraic differential and the polarization through this isogeny. The Hermitian period metric in a CM basis is an algebraic Hermitian matrix times the common elliptic area, by the rational polarization pairing; the differential has fixed algebraic coordinates. Its nonzero squared norm therefore introduces only finitely many primes. The same reasoning applies to its Hecke conjugates. The common reference class is consequently primitive on the actual $Y$ lattice outside the exclusions above. The rank computation below already holds over the coefficient field with a nonzero central reference.

## The Hecke measurement

Choose one fixed rational split good prime $v=\lambda\bar\lambda$ with $\theta(\lambda)=\epsilon(\lambda)=1$, $\eta(\lambda)$ a nontrivial cube root, and $\rho(\lambda)=\zeta$ of order $>5$. Such primes exist by the independence of the three external inertia groups and the old cubic field. Label the prime of $K$ above $v$ for the specified characters. The Hecke eigenvalues on the first inputs at their conventional weight one are the fixed, pairwise distinct algebraic integers
$$
             a_1=2,\qquad a_2=-1,\qquad a_0=\zeta+\zeta^{-1}.
$$
On the indicated slice the first input's arithmetic weight coordinate has $1+S_1=(1+p)(1+T)$. The coefficient of $T$ in its $v$th eigenvalue for the reference is
$$
              c_p=\frac{\zeta\log_p\lambda+\zeta^{-1}\log_p\bar\lambda}
                            {\log_p(1+p)}\ne0.                            \tag{4}
$$
Indeed the CM theta coefficient sums its two ideal terms; factoring off the weight-one value, their varying factors are $(1+T)^{\log_p\lambda/\log_p(1+p)}$ and the corresponding conjugate-ideal factor. Marking the opposite local CM embedding exchanges the two local logarithms. Units in $K$ are roots of unity. The logarithms of $\lambda,\bar\lambda$ are rationally independent at each retained $p\ne v$: a rational relation would make a nonzero integral power product a root of unity in $K$, contradicting the two distinct ideal valuations. [Brumer's linear independence theorem](https://doi.org/10.1112/S0025579300003703) gives (4). This argument needs nonvanishing only.

For $n\ge0$, take the sum of the three genuine inputs, each with $T_v^n$ on its first theta form, and apply their identified global $Y$ projections. Let $M_n$ be the derivative at zero of this sum in the frame $z_p$. With $b_i=\Delta_i'(0)/z_p$, Hecke equivariance and the ordinary product rule give
$$
 M_n=b_0a_0^n+c_p n a_0^{n-1}+b_1a_1^n+b_2a_2^n.                      \tag{5}
$$
Direct sums of the three tame correspondences can be used if their original levels differ. This uses actual powers of one fixed good correspondence on the separate inputs before summation, with no moving interpolation operator.

For $H=(M_{i+j})_{0\le i,j<4}$ set $v(x)=(1,x,x^2,x^3)^t$. Factor $H$ through the columns $v(a_0),v'(a_0),v(a_1),v(a_2)$. The middle matrix has first block $\bigl(\begin{smallmatrix}b_0&c_p\\ c_p&0\end{smallmatrix}\bigr)$ and remaining diagonal $b_1,b_2$. The confluent Vandermonde determinant of the outer matrix is $(a_1-a_0)^2(a_2-a_0)^2(a_2-a_1)$, up to ordering. It is fixed, and is a unit outside finitely many primes. Hence
$$
                    \operatorname{rank}H=2+\#\{i=1,2:b_i\ne0\}.         \tag{6}
$$
Equivalently the two non-reference terms in (5) are isolated by applying the second difference with characteristic polynomial $(x-a_0)^2$ to the actual sequence. Positive rank beyond two gives a finite usual primary group for the corresponding rank-two rational curve: the square of the unsquared regulator has the order of the primitive anticyclotomic Katz factor of that curve. A nonzero $b_i$ makes that order exactly two. The ordinary CM main conjecture and base control bound the full rational Selmer dimension by that order, so the two rational directions exhaust it. The Kummer exact sequence then gives zero Tate module of the usual primary, and its cofiniteness gives finiteness of the entire primary group.

The nonzero right-hand contribution in (5) comes from a specific weight derivative of the reference Hecke eigenvalue. It is already present in the two-dimensional reference block when $b_1=b_2=0$. Exchange of the two weight-one inputs interchanges the varying arguments and the third and fourth characters; it leaves each fourfold global product unchanged and introduces no four-centre reference into a row with a rank-two central factor. A proof of rank at least three for infinitely many study primes would give the fixed finite-family existence assertion. Formula (4) alone gives rank two.
