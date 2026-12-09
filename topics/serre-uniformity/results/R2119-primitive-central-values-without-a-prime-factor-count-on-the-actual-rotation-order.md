# Primitive central values on every coefficient orbit without a bound on the number of prime factors of the rotation order

Let $M=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_M$, and $p>37$ be inert in $M$. Let $\mathcal P=(\mathcal O/p)^\times/\mathbf F_p^\times$, a cyclic group of order $p+1$. We treat the following three families, with no bound on $\omega(p+1)$.

* Take any rational sextic twist $B$ of $y^2=x^3+1$. Use the primitive characters on the conductor-$p$ ring class field of $M$, or on its index-two subfield, and choose any one coefficient orbit over $M$. The theta characters are $\phi_B\chi$. Here put $C=\sqrt{N_B/p^{v_pN_B}}$.
* Use the same two families on the actual curves $B_-$ and its specified quadratic comparison from [the full ring class comparison](R2119-the-other-half-of-the-eisenstein-ring-class-field-and-cancellation-of-the-positive-quartic-conductor.md). The same definition of $C$ uses the actual curve in the chosen family, including at a bad coefficient prime.
* Use either parity of either faithful cubic orientation of an actual prime $K_p=M$ in [the faithful orientation theorem](R2119-faithful-cubic-orientations-at-every-actual-eisenstein-prime-including-a-bad-coefficient.md), retaining all its original assumptions on $\Delta$ and the poles. Write $\gamma$ for the actual faithful rotation character. The theta characters are $\phi_B\gamma^b$ for $(b,p+1)=1$ or $2$ and a specified $b\equiv \pm1\bmod3$. Here $C=\sqrt{N'}\asymp U_r$ is the true conductor scale obtained after local cancellations and deletion of $p$. These characters can have nonrational coefficients.

**Theorem.** For each $\eta>0$ there is an effective absolute constant $c_\eta$ such that if
$$
                         p>c_\eta(1+C)^{1+\eta},                  \tag{1}
$$
then every specified **positive-sign** coefficient orbit above contains a character with nonzero central value. Its primitive Mordell–Weil component in the specified CM type is zero. On every specified **negative-sign** coefficient orbit the same hypothesis yields a nonzero central derivative and arithmetic multiplicity one per character in that CM type. In particular when $C$ is bounded these conclusions hold above a bound independent of the factorization of $p+1$. The sharper estimates with bounded $\omega$ in the earlier central-value and derivative theorems still apply under their hypotheses.

For an actual original $E$ in the second or third family, a positive-sign orbit in the theorem therefore has the following alternative, including for integral $J=j(E)$ and when the actual coefficient prime is bad for the marked target. Either $p\le c_\eta(1+C)^{1+\eta}$, or, with an absolute effective constant,
$$
 h(J)\le {p(p-2)\over2}\log\!\left({p^2-1\over p-2}\right)
                                      +O(p\log(2p)).               \tag{2}
$$
In the second branch one also has the exact finite inequality
$$
                    2\log\operatorname{den}J\le p(p-1)\log(p+1). \tag{3}
$$
The height alternative uses a missing CM-coefficient orbit, which can be only half of a rational character orbit. In particular the large-height condition, one genuine pole of order divisible by $p^2$, or three attained factors at primes $\ge p$ counted with multiplicity force the first branch for all sufficiently large $p$. For the faithful orientation theorem, if $z\in9\mathbf Z_3$ and $\omega(U')\le1$ then there is a passing side with $C=O(1)$. Thus all three of those high-height or high-depth cases give an absolute bound for $p$, regardless of the number of prime factors of $p+1$ and the size of the single permitted contact prime. No positive-rank contradiction is asserted at small height without a separate nonzero actual primitive projection.

## 1. The exact Ramanujan weight

We recall the analytic setup explicitly so that no count of the Möbius divisors is absorbed into a fixed constant. All the primitive theta series on one chosen orbit have rational conductor $C^2p^2$ and common root sign. Set $u=2\pi/(Cp)$, $m=\operatorname{rad}(C^2p)$, $\delta=\chi_{-3}$, and $D_0=1+\log\log(3C^2)$. Their smoothed sums on ideals prime to $m$ have weights $2e^{-uN\mathfrak a}$ for the positive central value and $2E_1(uN\mathfrak a)$ for the negative central derivative, in each case multiplied by the actual algebraic Hecke character at $\mathfrak a$ divided by $N\mathfrak a$. Here $E_1(v)=\int_v^\infty e^{-t}dt/t$. The central formulas follow by splitting the weight-two Mellin transform at its center; in the negative case integrate the first derivative by parts. All primes over three are deleted, since the unitary character restricts on rational 3-adic units to the ramified $\delta_3$. The coefficients of the genuine ambient character on rational ideals $(h)$, $h>0$ prime to $m$, are $h\delta(h)$. The transfer argument and actual local cancellation in the faithful case are those of the preceding theorem. In particular one keeps the Euler factors at primes outside $m$ even if they ramify before multiplying the two characters.

For all three families one can choose a fixed starting exponent and a parameter $j\bmod t_0$ such that the family equals $\psi\Theta^j$ with the restrictions
$$
             j\not\equiv c_\ell\bmod\ell\qquad(\ell\in\mathcal L),
               \qquad \mathcal L\subset\{\ell:\ell\mid t_0\}.      \tag{4}
$$
Here $\Theta$ defines a quotient of $\mathcal P$ of order $t_0$ with kernel of cardinality $a\le18$, and $a t_0=p+1$. It is unramified outside $p$. Explicitly in the full or half ring class field the ambient rotation degree is $n=(p+1)/h_0$ with $h_0=3$ or $6$. If $3\nmid n$ use all exponents in $\mathbf Z/n$, omit zero modulo each prime divisor of $n$, and take $a=h_0$. If $3\mid n$ fix $b_*\equiv1$ or $2\bmod3$ and use exponents $b_*+3j$, excluding one class for each $\ell\mid n,\ell\ne3$; then $a=3h_0$. In the faithful family use the progression $b_*+aj$ for $a=6$ or $12$ and $\mathcal L=\{\ell\ge5:\ell\mid n\}$ of the preceding theorem. In each case pick a genuinely primitive anchor for $\psi$, so $\psi$ itself has the correct conductor away from $p$. In the averages below the ideal sums may be evaluated directly for genuine labels, without using a functional equation at any imprimitive label.

Normalize the average by the **number of retained labels**, so its orthogonality weight on the identity is one. For a projective residue line $L$ in $\mathcal P$, let $d$ be its exact order in the $\Theta$ quotient. Averaging $\Theta^j(L)$ subject to (4) gives a weight $w(L)$ satisfying
$$
 |w(L)|=
 \begin{cases}
 1/\varphi(d),&d\text{ squarefree and all }\ell\mid d
                                      \text{ belong to }\mathcal L,\\
 0,&\text{otherwise}.
 \end{cases}                                                        \tag{5}
$$
Indeed in each $\ell$-primary coordinate all residue classes are present if no exclusion was imposed, giving the identity frequency only. With one class removed modulo $\ell$, the only surviving nontrivial frequencies have order exactly $\ell$, and the normalized sum has modulus $1/(\ell-1)$ by subtracting the excluded class from a complete sum. The product over independent coordinates proves (5), including when the exclusion is a translated class. There are $a\varphi(d)$ lines of each realized order $d$. Consequently
$$
                  \sum_{L\in\mathcal P}|w(L)|
                                  \le a\,2^{\omega(t_0)}.            \tag{6}
$$
This is used only on errors with a genuine power saving in $p$. The factor in (6) would be too large on the short lines without the next argument.

The lattice for $L$ is its inverse image in $\mathcal O$; let $\alpha_L$ be a chosen shortest nonzero vector, $\lambda_L=|\alpha_L|$ in the usual complex metric. It is primitive as a lattice vector in the ambient $\mathcal O$: Minkowski gives $\lambda_L\ll\sqrt p<p$ for the primes under consideration, so any rational integer divisor of $\alpha_L$ is prime to $p$ and division stays on the same residue line. Call the six real or trace-zero lines and their Eisenstein unit multiples central. The term from all multiples of $\alpha_L$ vanishes if its ideal meets the support $m$. The following estimate concerns all other noncentral shortest lines with nonzero weight:
$$
 \sum_{\substack{L\ {\rm noncentral}\\(\alpha_L,m)=1}}
             {|w(L)|\over\lambda_L}\ll (\log p)^{-1/8}.            \tag{7}
$$
All constants here are absolute and effective, including for every omitted or required congruence in (4).

## 2. Primitive fourfold products of short vectors

First consider any dyadic range $R\le\lambda_L<2R$, $1\le R\le p^{1/10}$, and fix an integer $d\ge1$. Consider the selected primitive vectors whose residue lines belong to the subgroup $\Theta(L)^d=1$. This subgroup of $\mathcal P$ has order at most $ad$. We claim that their number is
$$
                            \ll_\varepsilon R^\varepsilon d^{1/4}
                                        \qquad(\varepsilon>0).      \tag{8}
$$
Removing the noncentral condition or imposing exact order $d$ only changes the selected subset, and the bound applies whenever the vectors meet no prime over three.

A primitive Eisenstein integer is divisible by no inert prime ideal: such a prime ideal is generated by a rational prime. At a split prime no primitive integer can have both conjugate prime-ideal factors, whose product is again generated by the rational prime. The remaining ramified ideal over three has been discarded. For each split prime occurring among the selected vectors, designate one of its two ideals with independent probability one half. Keep a vector precisely when *all* its prime-ideal factors are designated. For $\alpha$ of length $<2R$ the probability of this event is $2^{-\omega(N\alpha)}\gg_\varepsilon R^{-\varepsilon}$ by the elementary divisor bound and $N\alpha<4R^2$. Thus a single designation retains at least this fraction of the vectors. Products of any four retained vectors remain primitive in the ambient lattice, since no conjugate prime pair, inert factor or ramified prime is present. Units are harmless.

Their residues still lie in the same subgroup of order at most $ad$. If two product vectors have the same projective residue line, their determinant in the basis $1,\zeta_3$ is zero modulo $p$. It is an integer of absolute value $O((2R)^8)$, strictly below $p$ for all sufficiently large $p$ in this range. Thus the two product vectors are proportional over $\mathbf Q$. By ambient primitivity both must agree up to sign. For each nonzero product $\beta$, the number of ordered fourfold representations is at most $6^4\tau_4(N\beta)$: every prime dividing $\beta$ occurs on one designated side, each exponent can be distributed among four factors, and the unit choices give at most $6^4$ possibilities. Since $N\beta<(2R)^8$ and $\tau_4(v)\ll_\varepsilon v^\varepsilon$, this multiplicity is $\ll_\varepsilon R^\varepsilon$, after adjusting $\varepsilon$. Thus the fourth power of the number retained is $O_\varepsilon(R^\varepsilon ad)$. Combining with the discarded fraction and choosing smaller initial exponents proves (8). All the constants depend only on the chosen exponent and the absolute bound $a\le18$. The four-products argument counts actual shortest vectors in one residue subgroup. Counting arbitrary norm multiples without arranging these conjugate orientations would invalidate the primitivity step.

We now prove (7). Write $x=\log p$ and $y=1+\log\log(3p)$; the uniform bound $d/\varphi(d)\ll y$ for $d\mid t_0$ follows from the elementary Mertens product. On a noncentral shortest line of quotient order $d$ we have
$$
                 \alpha_L^{ad}\equiv\bar\alpha_L^{ad}\bmod p.
$$
This difference is nonzero in $\mathcal O$, because equality would make the quotient an Eisenstein root of unity and the actual line central. Therefore $2\lambda_L^{ad}\ge p$. In a dyadic range this implies $d\gg x/\log(2R)$ when $p$ is sufficiently large. For $R\le\sqrt x$, the disk contains $O(R^2)$ possible vectors, giving a total contribution
$$
              \ll {yR\log(2R)\over x}.
$$
Summing geometrically over these $R$ gives $O(y^2/\sqrt x)$.

For $\sqrt x<R\le p^{1/10}$ separate by *exact* quotient order. The vectors with $d>R^2$ each contribute at most $O(y/R^3)$ including the length denominator. Each vector has exactly one such order. The whole dyadic disk therefore costs $O(y/R)$, independent of the divisor count. For $d\le R^2$ use (8) with exponent $1/16$ and then (5). Summing even over all integers in this range bounds the total by
$$
      \ll y R^{-1+1/16}\sum_{d\le R^2}d^{-3/4}
                                      \ll yR^{-7/16}.
$$
The geometric dyadic sum in the middle range is $O(yx^{-7/32})$. For $R>p^{1/10}$, use (6) directly and the common reciprocal-length bound $O(p^{-1/10})$ to obtain $O_\varepsilon(p^{-1/10+\varepsilon})$. One can assign the crossing dyadic interval to the middle or large estimate by using its lower endpoint. Combining the three ranges and absorbing elementary logarithms proves (7). No signs of the noncentral contributions were needed. 

## 3. The normalized positive and negative means

Along the shortest vector and its rational multiples, the value on a positive multiple $h\alpha_L$ of its normalized ideal coefficient is a fixed phase times $\delta(h)/(h\lambda_L)$ if $(h,m)=1$. The residue line and hence $w(L)$ are unchanged by such multiplication. The fixed phase need only be bounded by one. Inclusion-exclusion at $m$ and partial summation of $\delta$ give the total absolute bound **after summing the signed rational multiples**
$$
 \ll {M_1\over\lambda_L}\quad(+),\qquad
 \ll {M_1 L_0\over\lambda_L}\quad(-),\qquad
 M_1=\prod_{\ell\mid m}(1+1/\ell),\quad L_0=1+\log^+(1/u).
 \tag{9}
$$
For the negative sign use $E_1(u\lambda_L^2h^2)/h$ decreasing and $E_1(u\lambda_L^2)\ll L_0$. A shortest vector meeting $m$ contributes zero along all multiples. The noncentral rows of each actual residue lattice have $O(R^2/p)$ points up to radius $R$: their perpendicular spacing is $p\sqrt3/(2\lambda_L)$ and the spacing along each is $\lambda_L$. Integrating the respective decreasing radial weights $e^{-uR^2}/R$ and $E_1(uR^2)/R$ gives the uniform off-line bound $O(1/(p\sqrt u))=O(\sqrt{C/p})$ for either sign. In the derivative case use $\int_0^\infty E_1(y^2)dy=\sqrt\pi$. Thus all these planar errors together cost $O(a\,2^{\omega(t_0)}\sqrt{C/p})$ by (6).

The central real lines and their unit multiples give exactly the rational ideals, counted once after division by six; the imaginary lines have their shortest line deleted at three. This last assertion also applies if some such lines have zero orthogonality weight. In the nonzero-weight cases the real lines have phase one from the averaged class character on ideals. The shortest vectors on these six residue lines are the actual unit multiples of $1,\sqrt{-3}$ for $p>37$, as follows by taking the trace or imaginary coordinate of a vector of length $\le\sqrt3$. Write
$$
 L_m(s)=L(s,\delta)\prod_{\ell\mid m}(1-\delta(\ell)\ell^{-s}).
$$
After deleting the common smoothing the rational-line main terms are
$$
         2L_m(1)\quad(+),\qquad
         2L_m(1)(-\gamma_{\!E}-\log u)+4L'_m(1)\quad(-),            \tag{10}
$$
with error $O(2^{\omega(m)}\sqrt u)=O(p^{-1/2})$ in either case. For the positive sign this follows from total variation $O(\sqrt u)$ of $(1-e^{-ux^2})/x$ and partial sums $O(2^{\omega(m)})$ of the truncated quadratic character. For the negative sign the function $(E_1(ux^2)+\gamma_{\!E}+\log(ux^2))/x$ has the same variation bound after scaling by $\sqrt u$; the remaining terms give (10) by differentiating the Dirichlet series. Here $\gamma_{\!E}$ is Euler's constant. The bound on the smoothing error follows from $2^{\omega(C^2)}\ll(C^2)^{1/4}$.

The elementary Mertens estimate gives $M_1\ll D_0$, $L_m(1)\gg1/D_0$ and $|L_m'(1)/L_m(1)|\ll D_0$. For the last bound split $\sum_{\ell\mid C^2}\log\ell/(\ell-\delta(\ell))$ at $\log^2(3C^2)$ and use Chebyshev's estimate below that point and the total logarithm of $C^2$ above it. The extra prime $p$ costs a bounded factor in all three estimates. Under (1), $D_0\ll\log\log(3p)$ and $\log(1/u)\asymp\log p$ for large $p$. Also, for any fixed $\varepsilon>0$, $2^{\omega(t_0)}\ll_\varepsilon p^\varepsilon$. Take $\varepsilon$ smaller than $\eta/(4+4\eta)$ so that (1) yields $2^{\omega(t_0)}\sqrt{C/p}\ll_\eta p^{-\varepsilon'}$ for some $\varepsilon'>0$. The resulting errors from (7), (9) and (10) are $o(1/D_0)$ on the positive family and $o((\log p)/D_0)$ on the negative one. Both averages have strictly positive real part above an effective constant depending only on $\eta$. The main term has no small sieve-density factor since we used normalization by the actual family size. This proves the central nonvanishing and simple-derivative assertions.

For the rank deductions the relevant group is the original rotation's character space after taking a fixed CM coefficient embedding. All characters in any one family are conjugate over $M$. The corresponding theta newform is cuspidal by its infinity types, has trivial central character, and is its own quadratic twist by $\chi_M$. Its modular abelian factor has rank zero or rank equal to its dimension over $\mathbf Q$ when its analytic order is zero or one, respectively; the quadratic self-twist doubles that rational rank over $M$. Decomposing the corresponding Weil restriction over $M$ into its CM-character components therefore gives zero or one in the indicated split CM type, respectively. This is the weight-two rank-zero/rank-one input of [Li–Xu, Theorem 4.2 and proof](https://arxiv.org/html/2502.12648v2#S4), as applied to the primitive character factors in the preceding theorems. The positive-sign conclusion needs only the rank-zero case. No second independent vector in a negative-sign component is supplied by the analytic argument.

## 4. An effective height alternative for one missing CM coefficient orbit

Here the marked target is considered over the actual projective field, and $K_p=M$ so all its $\mathcal O_M$ endomorphisms are defined there. In the even or odd comparison the particular primitive component is transferred from the corresponding trace in the projective field. A missing component on the reference therefore kills that component of the actual marked orbit: the trace to $C[6]$, or trace to $C[3]$ followed by the odd projection and the fixed quadratic transport, acts by a nonzero scalar on that component. In the faithful case the conclusion already concerns the untraced original rotation directly. This statement concerns the transported *specified* CM type. The rational character of the same order can still be present in its other coefficient orbit.

We detail the required adjustment to [the absolute-height marked-neighbor bound, §§1–3](R2119-full-rotation-rank-and-a-two-sum-basis-for-the-marked-neighbors-of-any-original-curve.md). Write $v>2$ for the order of a missing original character and index the rotations by a primitive character $h$ of that order. At least $\varphi(v)/2$ of its primitive exponents are missing in one fixed CM embedding: these are a single orbit under $\operatorname{Gal}(M(\zeta_v)/M)$. In the canonical projective chart $x\in\mathbf F_p$ with omitted line at infinity take
$$
   S_{b,j}=\sum_{x\in\mathbf F_p}h(x)^j\zeta_p^{bx},\qquad
   N=\bigl|N_{\mathbf Q(\zeta_{vp})^+/\mathbf Q}S_{1,1}\bigr|.
$$
The chart in the cited result gives $h(-x)=h(x)^{-1}$. Its cyclotomic argument and Parseval identity give $1\le N\le(p+1)^{(p-1)\varphi(v)/4}$; the norm factors are indexed by $(b,j)$ up to simultaneous negation. At any true pole $q$ of order $d_q$, the same local chart and the CM action on the formal logarithm show
$$
                    v_q(S_{b_q,j})\ge d_q/p
$$
for at least $\varphi(v)/2$ exponents $j$, all with the same nonzero additive frequency $b_q$. Indeed the actual $p$ affine logarithms have leading arguments $\zeta_p^{x/6}z_q$, $z_q^{6p}=q_{\rm Tate}$, with the one common sixth-root phase, and the multiplicative line lies at depth $p^2v_q(z_q)$. The higher terms after the first have valuation at least $7v_q(z_q)$, since $q\ge2p-1$ and $v_q(z_q)\ge1/6$. Extend the chosen local embedding to the CM coefficients. A vanishing $M$-linear character projection still vanishes after this formal logarithm: a genuine CM endomorphism acts by its image on the tangent line. Extending the embedding can exchange the two coefficient orbits; their sizes are unchanged. These factors remain distinct in the real norm since $b_q\ne-b_q$. This proves $\log N\ge\varphi(v)\log(\operatorname{den}J)/(2p)$ simultaneously at every true pole and gives (3).

At the complex place use the partial Ramanujan coefficients
$$
 d_v(t)=\operatorname{Tr}_{M(\zeta_v)/M}(\zeta_v^{j_0t})
                 \in\mathcal O_M,\qquad |d_v(t)|\le\varphi(v),
$$
where $j_0$ selects the missing orbit in the chosen embedding of $M$. The group-law sums $\sum_U[d_v(i(U)-i)]Y_U$ are torsion by character orthogonality, and belong to the same projective field. Here $i(U)$ is the original color modulo $v$. The cited theorem gives an absolute effective bound for each such torsion order. On the common normalized fixed complex curve, the differential of an Eisenstein endomorphism is that same complex number for the selected CM embedding (use the conjugate labeling if necessary). Thus, for $\log^+|J|>A p\log(2p)$, these sums of the chosen small complex logarithms have modulus less than the least nonzero period divided by that torsion bound. Their sums are zero as complex numbers. Inversion of the finite Fourier transform now gives the individual vanishing log sums on the specified half-orbit, since the multiplier $d_v$ is the trace of precisely those characters. The absolute constant $A$ exists as in the rational proof, from the coefficient size at most $\varphi(v)$ and $p+1$ labels; this step does not require the torsion order of a formal CM-linear combination with nonintegral coefficients.

Set $z_\infty^{6p}=q_\infty$, where $\log^+|J|=\log|q_\infty|^{-1}+O(1)$ in the large cusp. Extracting the same first term gives $|S_{b,j}|\ll p|z_\infty|^6$ for at least $\varphi(v)/2$ distinct norm factors with fixed $b$. Remove exactly $\varphi(v)/2$ such factors. The total squared absolute values of all real-norm factors is $(p^2-1)\varphi(v)/2$. The average of the remaining squared absolute values is consequently at most $(p^2-1)/(p-2)$. The arithmetic–geometric mean and the finite divisibility bound give (2); on the complement of the large cusp, adding $O(p\log(2p))$ to (3) gives the same assertion. In particular (3) excludes any $d_q$ multiple of $p^2$ for large $p$. If there are three actual factors $\ge p$ counted with their attaining multiplicities, [R1838, §1 (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) gives $p^3\ll1+h(J)$ through their quadratic compositum of degree at most eight. This contradicts (2) for large $p$. These implications give the stated arithmetic alternatives without asserting primitive support on every original curve. 

## 5. Actual primitive factors after removing a growing cofactor

There is a further application without a height hypothesis. It allows an unbounded number of distinct divisors of the rotation order in a range where a bounded subset of its primary parts carries most of the order by size.

The proof of §§1–3 works if the kernel cardinality $a$ of the ambient progression is at most $18(\log p)^{1/4}$, still with $a t_0=p+1$. In (8) replace $d^{1/4}$ by $(ad)^{1/4}$, leaving the constants absolute. In the range $R\le\sqrt x$ the bound becomes $O(ay^2/\sqrt x)$ because the lower bound for $d$ is now $x/(O(a)\log(2R))$. The middle-range cost is $O(y/\sqrt x+a^{1/4}yx^{-7/32})$, and the largest lengths cost $O_\varepsilon(a p^{-1/10+\varepsilon})$. For $a\le18x^{1/4}$ their sum remains $O(x^{-1/8})$. The planar error picks up the factor $a$, absorbed within $p^{\varepsilon}$ in (1). On a shortest noncentral line of order $d=1$ the same congruence and estimates apply; it is incorrect simply to identify every line in the now larger kernel with a central rational or imaginary line. This proves the same nonvanishing theorem for any such progression with the indicated rational central character, genuine conductor scale and common positive or negative primitive sign.

In particular, in either of the two actual ring class rows let $m_0$ be the rotation degree on the field used ($n/6$ or $n/3$, where $n=p+1$). Choose at most $k$ distinct primes dividing $m_0$, including $2$ and $3$ if they divide it. In the faithful cubic rows take $m_0=n$ for the primitive odd test or $m_0=n/2$ after tracing over the involution for the even test, with the same convention on selected primes. Suppose
$$
       \prod_{\substack{\ell^u\parallel m_0\\\ell\ {\rm unselected}}}
                       \ell^u\ \le (\log p)^{1/4}.                    \tag{11}
$$
There is no bound here on how many primes enter the left side. Impose the differences $1-h_\ell$ with $h_\ell$ of order $\ell$ only for the selected primes, keeping the actual six-point trace or the odd part of the three-point trace in the ring class case. In the faithful case keep the specified three-term CM projector and omit the redundant difference at three, with the preliminary two-point trace in the even test. All the expansions have bounded length at most $6\cdot2^{k+1}$, independent of the left side of (11). Here an element $h_\ell$ is taken in the indicated trace quotient of rotation degree $m_0$ and then lifted before acting on the original points. It need not be the order-$\ell$ element of the original rotation group when $\ell$ divides the traced kernel. If an odd projection already imposes the full two-primary part, omit the redundant difference at two; equivalently consolidate repeated labels using $(1-\iota)^2=2(1-\iota)$. The labels remain distinct after identifying the selected primary components in the relevant quotient and then taking preimages of the traced group. By [the short-sum theorem](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md), including the fixed CM-unit extension in the faithful case, some character of order $v$ occurs, with every selected primary part of $m_0$ present to its full exponent. Thus $g=m_0/v$ divides the product in (11) and is prime to six. Every member of its orbit over the fixed CM embedding occurs; in the unweighted case choose one of those embeddings with nonzero component. The sign on this orbit is unchanged: parity in the full ring class group and the cubic label in the faithful projection were fixed, and the order at the coefficient is large enough to prevent cancellation ($v\gg p/(\log p)^{1/4}$). At all other places the conductor of the selected orientation is unchanged.

The exact order-$v$ characters are parametrized by taking exponents $g b'$ in the quotient of degree $m_0$, with $b'$ primitive modulo $v$. Impose the prescribed residue modulo three (dividing by the invertible $g$), and the same primitive even or odd convention in transferring back to the untraced rotation. Equivalently in the faithful even case the untraced exponent is $2g b'$. Consequently the kernel of the varying character in (4) is at most $18g$, and its fixed character still has the true conductor outside $p$ and the same restriction on rational ideles. Apply the growing-kernel estimate above. A positive-sign orbit contradicts its genuine nonzero projection if (1) holds. After including the uniform short-sum threshold this proves
$$
            p\ll_{k,\eta}(1+C)^{1+\eta}                               \tag{12}
$$
on actual inputs satisfying (11), with no height assumption. The analytic constant is effective; the additional uniform geometric threshold in (12) is the one for a fixed number of marked summands. In the faithful case this can be used on either passing orientation. If $z\in9\mathbf Z_3$ and $\omega(U')\le1$, it gives an absolute bound (depending on $k$) for $p$ once (11) holds for the parity used on the empty side. As a sufficient common condition one may select primes in $p+1$ including $2,3$, keeping the product of all unselected exact powers at most $(\log p)^{1/4}$. This permits arbitrarily many unselected primes in the hypothesis. Neither the analytic argument nor (11) asserts the existence of actual large primes realizing any such splitting of the order.

For arbitrary $p+1$ the primitive analytic conclusion and the height alternative above apply. A geometric projector imposing maximal order at every prime has length growing with $\omega(p+1)$; the bounded-length theorem does not provide that input uniformly. Likewise the negative-sign analytic multiplicity one is compatible with a single nonzero marked component. These are the outstanding arithmetic conditions outside the alternatives proved here. 