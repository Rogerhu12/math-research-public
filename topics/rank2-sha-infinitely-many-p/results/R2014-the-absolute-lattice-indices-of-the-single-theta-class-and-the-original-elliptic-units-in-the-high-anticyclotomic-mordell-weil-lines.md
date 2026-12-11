# R2014 — The absolute lattice indices of the single theta class and the original elliptic units in the high anticyclotomic Mordell–Weil lines

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-absolute-lattice-indices-of-the-single-theta-class-and-the-original-elliptic-units-in-the-high-anticyclotomic-mordell-weil-lines.md)。以下保留全部证明正文。

# The absolute lattice indices of the single theta class and the original elliptic units in the high anticyclotomic Mordell–Weil lines

Use the notation and the sufficiently large good inert study primes of [the integral global lift](../notes/2026-12-11-an-integral-global-selmer-lift-of-the-single-anticyclotomic-theta-coordinate-of-the-coefficient-225-curve.md) for \(C:y^2=x^3+225\) over \(K=\mathbf Q(\sqrt{-3})\). Put \(\mathcal O=\mathcal O_{K_p}\), \(\kappa=\mathcal O/p\), \(\Lambda=\mathcal O[[T]]\). Use one Iwasawa action throughout; the inversion in the CM Weil pairing changes \(\chi\) to \(\chi^{-1}\) in the formula for the evaluated class. The previous result gives actual global classes
\[
 \mathcal S_{\mathrm{rel}}=\Lambda u,\quad z=B u,\quad
 c_F=H u,\quad \operatorname{loc}c_F=Fv,\quad B=\eta F H
\]
for a unit \(\eta\), with the actual smoothing at 11. In particular \(u,z,c_F\) are compact classes with corestriction transition maps. We use a native frame of the single-factor ideal. Assume \(\mu_F=0\), as in the original integral Rubin comparison. Then \(\mu_H=\mu_B=0\). Let \(S\) consist of the archimedean place and the places over \(2,3,5,p\). Write \(M=H^2_{\rm Iw}(K_\infty/K,T_pC)\), with this set \(S\) understood, and set
\[
                 t=\dim_\kappa M_{\rm fin}[p].
\]
Here \(M_{\rm fin}\) is the maximal finite \(\Lambda\)-submodule. This term keeps the portion invisible to divisorial characteristic ideals.

Let \(\chi\) have exact order \(p^n\), with \(\mathcal O_\chi=\mathcal O[\zeta_{p^n}]\), \(\pi_\chi=\zeta_{p^n}-1\), \(e_n=\varphi(p^n)\). In the parity \((-1)^{n+1}=-W(\psi)\), use the actual unnormalized sum \(\sum_{\sigma}\chi(\sigma)z_n^\sigma\) of Burungale–Kobayashi–Ota, §3.1.2 (3.5), and use the same operation for \(c_F\) and \(u\). With the cited CM involution this gives the indicated \(\chi\)-line. The lattice is the intersection of the rational Mordell–Weil \(\chi\)-line with \((C(K_n)\otimes_{\mathcal O_K}\mathcal O_\chi)\). No \(p^n\) is divided out of any orbit sum.

**Theorem.** For fixed \(p\), at every sufficiently large \(n\) in this parity the indices, written as \(\pi_\chi\)-adic lengths of the saturated line modulo the displayed generator, are
\[
\begin{split}
   i_\chi(u)&= t,\\
   i_\chi(c_F)&= t+\lambda_H,\\
   i_\chi(z)&=t+\lambda_B=\dim_\kappa M/pM .
\end{split}                                                     \tag{1}
\]
In particular the gain from the global division is exactly \(\lambda_F\). Both the finite-module term and the distinguished-polynomial term are intrinsic. The stabilization of the cohomological lattice index holds already for \(e_n>\max(t,\lambda_H,\lambda_B)\). The Mordell–Weil identification also requires that the finite character have analytic rank one.

**Global lattice.** The complex \(R\Gamma(G_{K,S},T_pC\otimes_{\mathcal O}\Lambda^\iota)\) is perfect and commutes with derived coefficient change (Fukaya–Kato, *A formulation of conjectures on p-adic zeta functions in noncommutative Iwasawa theory*, Proposition 1.6.5; one can also base change successively by the non-zero-divisor defining a finite character on the induced representation). Concretely, the residual \(H^0\) vanishes by the nontrivial prime-to-\(p\) tame character, and \(G_{K,S}\) has \(p\)-cohomological dimension at most two. Thus its minimal free complex is \([\Lambda^{r+1}\xrightarrow{D}\Lambda^{r}]\) in degrees one and two: the rank difference follows from rank one for the global compact \(H^1\) and torsion for \(M\). There are no omitted old local conditions, since old inertia and its Tate dual have no residual invariants. At every finite layer the local \(H^2\)'s at \(p\) and all old bad places vanish, by local duality and the persisting prime-to-\(p\) inertia character. Poitou–Tate at the finite layers, followed by corestriction and dual restriction, identifies \(M\) with the dual strict Selmer group of the Tate dual discrete representation. The CM Weil pairing supplies the conventional conjugation/inversion, which preserves \(\mu,\lambda,t\). [Agboola–Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves II*](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf), Proposition 3.3(ii), gives \(\lambda(M)=\lambda_B,\ \mu(M)=0\).

Let \(m_i\) be the signed maximal minors of \(D\), and \(b\) their greatest common divisor. The height-one elementary-divisor theorem gives \((b)=\operatorname{char}_\Lambda M\). The vector \(v_i=m_i/b\) has relatively prime coordinates and spans \(\ker(D)\) over \(\Lambda\). Indeed it spans rationally; at every height-one localization one coordinate is a unit, so any scalar whose multiple of \(v\) is integral belongs to every such localization and hence to the normal ring \(\Lambda\). It therefore agrees with \(u\) up to a unit. Let \(t_0=\min_i\operatorname{ord}_T(\bar v_i)\), with the bar meaning reduction modulo \(p\), and put the order of zero equal to infinity. At least one component is nonzero modulo \(p\), because \(v\) is primitive. Fitting ideals commute with reduction, and \(\kappa[[T]]\) is a DVR. Consequently
\[
 \dim_\kappa M/pM=\operatorname{ord}_T\operatorname{Fitt}_0(M/pM)
                  =\lambda_B+t_0.
\]
Since \(M\) is finite over \(\mathcal O\) and its \(\mathcal O\)-rank is \(\lambda_B\), its \(\mathcal O\)-torsion equals \(M_{\rm fin}\). The elementary divisors over \(\mathcal O\) give \(t_0=t\). This proves, in particular, that the first nonzero residual coordinate is independent of the chosen minimal resolution.

There is also a residual module statement. The exact sequence for multiplication by \(p\) on the compact representation gives
\[
 0\longrightarrow H^1_{\rm Iw}(T_pC)/p
   \longrightarrow H^1_{\rm Iw}(C[p])
   \longrightarrow M[p]\longrightarrow0.
\]
Since \(\mu_B=0\), the reduction of \(D\) has rank \(r\) over \(\kappa((T))\). Its kernel over the DVR \(\kappa[[T]]\) is free of rank one and saturated, and \(\bar u\) has content \(T^t\) in that kernel. Thus \(M[p]\simeq\kappa[[T]]/(T^t)\), including the case \(t=0\). If \(\operatorname{loc}u=Gv\) in the signed local basis, then \(t\le\lambda_G\): there is no local \(H^2\) at \(p\), hence residual localization carries the displayed multiple \(T^t\) to \(\bar G\bar v\) in the free residual local module. This identifies the actual primitive residual global direction even when the reduction of the original integral generator is divisible by \(T\).

**Evaluation and restriction.** Substitution \(T\mapsto\zeta_{p^n}-1\) in the free complex computes compact global cohomology for the character twist, by derived change of rings. Its \(H^1\) is the actual kernel of \(D_\chi\) in \(\mathcal O_\chi^{r+1}\). That kernel is saturated, since the quotient injects into a free module. If \(e_n>t\), among the entries of \(v(\chi)\) the least valuation equals \(t\): the coefficient of \(T^t\) in some entry is a unit, all lower coefficients are multiples of \(p\) of valuation at least \(e_n\), and higher powers have valuation larger than \(t\). No cancellation can affect this term. Precisely the same argument gives valuations \(\lambda_H,\lambda_B\) for \(H(\chi),B(\chi)\) when \(e_n\) exceeds these numbers. This proves all three claimed indices in rational-line intersections in the twisted \(H^1(K)\).

Restriction to \(K_n\) preserves those indices exactly. For any \(a\ge1\) the residual tame character at \(p\) is nontrivial over the \(p\)-extension \(K_n/K\), so that \(H^0(K_n,T_pC\otimes\mathcal O_\chi/\pi_\chi^a)=0\). Inflation–restriction for the finite coefficients makes restriction injective. If a twisted compact class became divisible by \(\pi_\chi^a\) after restriction, its mod-\(\pi_\chi^a\) image would vanish there and hence already over \(K\). Shapiro identifies restriction of the character specialization with the unnormalized orbit sum: restriction of the induced module decomposes it into the summands indexed by the cosets, the components of the class are the conjugates of its finite-level value, and evaluation weights them by the character. This calculation accounts for the possible inversion mentioned above and introduces no \(p^n\) denominator.

**The Mordell–Weil lattice.** [Burungale–Kobayashi–Ota, *p-adic L-functions and rational points on CM elliptic curves at inert primes*](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-lfunctions-and-rational-points-on-cm-elliptic-curves-at-inert-primes/7F847A218FE1F6DBB390CC0279089C34), Theorem 1.2(b), §3.1.2 (3.5), identifies the rational line of the nonzero \(z_\chi\) with the rank-one Mordell–Weil line when the twist has analytic rank one. The nonvanishing theorem of Rohrlich quoted immediately after their Theorem 1.2 supplies this for all but finitely many characters in the parity at fixed \(p\). The fixed smoothed elliptic unit changes the pure normalization by an Iwasawa unit in the range here. In that range the specialized \(H(\chi),B(\chi)\) are nonzero, so \(u_\chi,(c_F)_\chi,z_\chi\) span that same rational line. The image of \(C(K_n)\otimes\mathcal O_\chi\) is saturated in global cohomology: the Kummer sequence embeds its quotient into the \(\pi_\chi\)-torsion-free Tate module of the Weil–Châtelet group after coefficient extension. Taking the intersection with the rational eigenspace therefore preserves the indices computed above. This proves (1).

The primitive-character integral points of (1) lie above layers that vary with the study prime and with the character. The formula supplies neither a uniform bound in \(p\) on the threshold nor a nonzero augmentation of \(c_F\).
