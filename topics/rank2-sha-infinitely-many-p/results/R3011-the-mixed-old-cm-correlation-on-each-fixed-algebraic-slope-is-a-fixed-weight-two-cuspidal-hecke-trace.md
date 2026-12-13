# R3011 — The mixed old CM correlation on each fixed algebraic slope is a fixed weight-two cuspidal Hecke trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-mixed-old-cm-correlation-on-each-fixed-algebraic-slope-is-a-fixed-weight-two-cuspidal-hecke-trace.md)。以下保留全部证明正文。

# The mixed old CM correlation on each fixed algebraic slope is a fixed weight-two cuspidal Hecke trace

Use the two fixed undepleted old weight-one tests $g=\theta(\Omega)$ and $e=\theta(1)$ and their coefficients $b_i,c_i$ as in [the rational mixed trace](../notes/2026-12-13-one-rational-mixed-trace-with-no-conductor-denominator-and-the-exact-linear-index-of-every-regular-order-prime.md). At a good split rational $q$ take the full ring class group
$$
                        D_q=\mathbf F_q^\times/\mu_3
$$
of order $(q-1)/3$, with its split orientation. Use the same real reference line on the two bases under a fixed real CM isomorphism. For the $j=0$ rational twists with positive coefficients one may take the positive real sixth root for this isomorphism; its field is fixed. The two projective torsion characters have the same image in $D_q$, since the ratio of the two split entries of a sextic automorphism lies in $\mu_3$. The two old tests therefore give conjugate label arrays in the same ring class field $F/K$, also at this full order. Replacing the common real reference line by its other real eigenline translates both arrays by the same element and has no effect on their correlation.

Fix $\alpha\in\mathcal O_K\setminus\{0\}$ and exclude $q\mid N\alpha$. Let $t_q(\alpha)$ be the class of $\alpha/\bar\alpha$ in $D_q$. With additive group indexing put
$$
         T(q,\alpha)=q\sum_{i\in D_q} b_i c_{i+t_q(\alpha)}
              =q\operatorname{Tr}_{F/K}\bigl(b\,\sigma_{t_q(\alpha)}c\bigr).
                                                                            \tag{1}
$$
Conventions may simultaneously invert the slope and the correspondence below. There are finitely many classical normalized weight-two cuspidal eigenforms $f_\nu$ and algebraic numbers $k_\nu$, all fixed once $\alpha$ and the old tests are fixed, such that for all sufficiently large good split $q$,
$$
                         T(q,\alpha)=\sum_\nu k_\nu a_q(f_\nu).
                                                                            \tag{2}
$$
Consequently both complex absolute values of $T(q,\alpha)$ are $O_\alpha(\sqrt q)$. The level in (2) may depend on $\alpha$. By [the conductor integrality calculation](../notes/2026-12-13-one-rational-mixed-trace-with-no-conductor-denominator-and-the-exact-linear-index-of-every-regular-order-prime.md) the same fixed old integer clears the denominators of (1) at every prime, independent of $\alpha$ and $q$. That proof uses only tame ramification at $q$ and applies at this full order as well.

## The fixed product modular form

At a fixed old source write $L$ for a descending line in its $q$-torsion. The two horizontal lines are the split CM lines; the remaining $q-1$ lines form one torsor for $\mathbf F_q^\times$. The complete $D_q$ label of $L$ has exactly three lifts to this torsor. For a fixed $L$, the lines on the second base with label $i+t_q(\alpha)$ are precisely the images of $L$ under the three fixed CM isogenies which are the chosen real CM isomorphism followed by multiplication by $\alpha u$, with $u$ running over representatives of $\mu_6/\{\pm1\}$. Indeed $u/\bar u=u^2$ runs through all three unit ratios. These isogenies identify $q$-torsion as $q\nmid N\alpha$.

Expand the two old weighted divisors as their fixed finite linear combinations of old isogenies with level markings. Attach the new line on the base before making the old isogenies. For each pair of old summands and each of the three $u$ there is now a fixed source elliptic curve, with two old isogeny maps to the two marked elliptic targets. The second map includes the fixed isogeny just described. Mark on the source a sufficiently large fixed level which determines both old kernels and all the target level structures. On this level the two quotient constructions give degeneracy maps to the old modular curves. Pull back $g,e$ along them, transporting their weight-one differential trivializations by the old isogenies. The product $F_0$ is a holomorphic weight-two cusp form: each old map extends over the cusps and the $g$ factor vanishes at the cusps. Fixed scalar ratios of old differentials are included in the fixed old coefficients. This also works if an old isogeny has noncyclic kernel, by marking full torsion of an integer annihilating the kernel or by factoring off a scalar multiplication. The old points and all the sections in this construction are algebraic.

On a $q$-neighbor of the source, transport the old level and evaluate $F_0$ on the differential pulling back to the old differential. The commutation of the coprime quotient isogenies identifies this with the indicated product of original weight-one neighbor evaluations. Each of the two first-stratum evaluations carried one factor $1/q$. The multiplier $q$ in (1) therefore leaves exactly $1/q$ on the sum of products over the descending lines. Summing over all lines instead gives the weight-two operator $T_q$ at the fixed marked source, in the normalization whose eigenvalues are the classical $a_q$. Thus we have a finite sum of evaluations of $T_qF_0$, with two horizontal terms to remove for each fixed pair.

Here is an integral proof that the total horizontal contribution vanishes. It avoids a normalization choice for the two individual toric eigenlines. Write $q=\pi\bar\pi$ with a marked generator. Each horizontal quotient identifies with the original elliptic curve by its CM endomorphism. In weight two its contribution has the form
$$
                          (\pi^2/q)u+(\bar\pi^2/q)v,                    \tag{3}
$$
where $u,v$ belong to a finite fixed set of algebraic numbers and are fixed once the old residue class of the chosen generator and its conjugate is fixed. Indeed the induced maps on the finite old level depend only on those residues and the differential pulls back under the endomorphism by $\pi$ or $\bar\pi$. Sum (3) over the finitely many fixed terms first. All evaluations of $T_q F_0$ in the enlarged old level are integral away from a fixed set including primes of $N\alpha$. This follows also from the integral Fourier coefficients of $T_qF_0$, the integral old model and the $q$-expansion principle. Equation (1) is integral there by the opposite inertia eigenspaces in the mixed trace, at both places above $q$. Hence (3) is integral at both places. Clearing fixed denominators, at one place its reduction after multiplying by $q$ implies $v=0\bmod\mathfrak q$, and at the other it implies $u=0\bmod\bar{\mathfrak q}$. Every allowable old residue class of a generator is realized by infinitely many degree-one primes of $K$ by the prime ideal theorem in ray classes, with generators differing by an old-trivial element. The existence of each class under consideration is already witnessed by the initial marked prime. Thus the fixed constants $u,v$ on that class are both zero. Removing the horizontal terms leaves exactly the claimed finite sum of old cuspidal evaluations.

Diagonalize the good Hecke operators on the fixed weight-two space. Old degeneracy copies have the same good systems, and all eigenprojections and CM evaluations are algebraic. This proves (2). The weight-two Weil bound $|a_q(f_\nu)|\le2\sqrt q$ gives the estimate, also after conjugating the data.

## Nonzero rational directional readings

There are fixed old slopes $\alpha,\beta$, and a choice between the unchanged array $T_j=q\operatorname{Tr}(b\sigma^j c)$ and
$$
            T'_j=T_j+\sqrt{-3}\bigl(T_{j+t_q(\beta)}-T_{j-t_q(\beta)}\bigr),
                                                                            \tag{4}
$$
for which the rational real-sign projection of $T'_{t_q(\alpha)}-T'_{-t_q(\alpha)}$ is nonzero on a positive-density set of split $q$. The real-sign projection here consists of multiplying by the fixed factor $1$ or $\sqrt{-3}$ from the mixed trace, without any averaging. The operator (4) preserves the real-sign reflection and has augmentation one. Its contribution to the full rational first moment has integral difference from the old one after the fixed old clearing: modulo the angular order the translation difference is a multiple of the total sum of $T_j$, which is zero. Thus it preserves the old reduced-denominator test at every eligible order prime.

For existence, take one [retained short conductor](../notes/2026-12-13-the-exact-tame-slopes-of-the-single-old-artin-cm-label-after-one-sided-gaussian-transfer-and-a-pole-at-only-one-conductor-place.md). At a primitive character of its large prime-order quotient the two original Fourier values $B_\chi,C_{\chi^{-1}}$ are nonzero. Projection from full order preserves these values. Thus the full $T$ has a nonzero primitive Fourier component. If $T_j-T_{-j}$ is already nonzero for some $j$, use the original array. Otherwise $T$ is even. Lift a generator at this prime-order component to $t_q(\beta)$ by the split Chinese remainder theorem in $\mathcal O_K$. Translating by this label and by its inverse gives different values on that component; their difference is an odd nonzero array. Equation (4) now has nonzero odd part. Lift any nonzero odd-part label to $t_q(\alpha)$ in the same way. The chosen isogenies have degree prime to this witness prime. Their old levels can use only primes of the original old data and these degrees, so the witness prime is good for every resulting correspondence. The horizontal computation applies there as well, because the original and the fixed chosen forms have integral models there; equivalently the common old Artin horizontal test is its empty zero under a horizontal CM translate.

By (2) this rational directional reading is a fixed algebraic linear combination of weight-two Hecke eigenvalues. Use their Galois representations, a fixed good coefficient prime avoiding the nonzero value at the witness, and Chebotarev on the finite residual product together with the old splitting conditions. A positive-density set has nonzero reading. After clearing its fixed old integer, its absolute value is at most $C_{\alpha,\beta}\sqrt q$. Thus, for all sufficiently large $q$ in this set, its residue at $q$ is nonzero as well. This is a fixed directional coefficient of the actual mixed table with its full first-moment calibration. It leaves the weighted sum over the other angular labels in (1) of the mixed-trace construction to be controlled.
