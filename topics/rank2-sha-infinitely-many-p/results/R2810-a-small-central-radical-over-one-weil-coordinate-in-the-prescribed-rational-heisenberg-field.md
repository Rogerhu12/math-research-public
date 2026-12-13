# R2810 — A small central radical over one Weil coordinate in the prescribed rational Heisenberg field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-small-central-radical-over-one-weil-coordinate-in-the-prescribed-rational-heisenberg-field.md)。以下保留全部证明正文。

# A small central radical over one Weil coordinate in the prescribed rational Heisenberg field

Let $E/\mathbf Q$ be fixed, $p$ sufficiently large, $n=p^m$ odd, $F=\mathbf Q(E[n])$. Fix a usual rational Selmer lift whose translation group over $F$ is $E[n]$. In the notation of R2798 take a symplectic pair, its **original** full coordinate fields $F_a,F_b$ and $L=F_aF_b$, and the theta-section solution
$$
          \sigma\in\operatorname{Gal}(F_a/F),\qquad N_{F_a/F}u=b .
$$
Here $F_a=F(a^{1/n})$, $F_b=F(b^{1/n})$ and $\sigma$ is the generator chosen by the section translation. Let $Z/\mathbf Q$ be any of the single-mark lifts of R2802, with center of exact order $n$ above $L$, unramified outside $pN_E$ over $\mathbf Q$ and split at the old bad primes over $L$. Write
$$
              \eta=b^{-(n-1)/2}\prod_{i=0}^{n-1}(\sigma^iu)^i
                     \ \in F_a^* .
$$
Then there exists $d\in F^*$ with
$$
 \begin{gathered}
 h(\eta)+h(d)\ll_E n\log(2n),\qquad N_{F_a/F}\eta=1,\\
 Z=L(\gamma_Z),\qquad \gamma_Z^n=d\eta\in F_a^*,\qquad
 h(\gamma_Z)\ll_E\log(2n).
 \end{gathered}                                                       \tag{1}
$$
The bounds are uniform in the two representatives $a,b$ if one uses the balanced section specified in R2798. The rational lift $Z$ is chosen **before** the small correcting scalar $d$. Interchanging the two coordinates gives a radical over $F_b$ in the very same $Z$. Both roots have logarithmic height and each generates the full central extension over $L$.

For a unit $b$ take the integral ideal $I$ furnished in R2798 with $(u)=I/\sigma I$. Then
$$
 [N_{F_a/F}I]\ \in\ n\operatorname{Cl}(\mathcal O_F[1/p]),\qquad
  (d)\,N_{F_a/F}I\ \text{is an $n$th ideal power away from $p$}.    \tag{2}
$$
Thus the norm of the actual small ambiguous ideal meets an ordinary divisibility constraint in the torsion field after inverting the study prime.

## The explicit field and the height envelope

Changing indices in the product gives $\sigma\eta/\eta=u^n/b$; its norm is one since $Nu=b$. Let $\beta^n=b$ generate $F_b$, fix $\gamma^n=\eta$ and set $Z_0=L(\gamma)$. Every lift of $\sigma$, extended first to $L$ to fix $\beta$, multiplies $\gamma$ by $u/\beta$ times an $n$th root of unity. A generator $\tau$ of $\operatorname{Gal}(F_b/F)$ with $\tau\beta=\zeta\beta$, extended to fix $F_a$, multiplies $\gamma$ only by an $n$th root of unity. These facts prove normality over $F$. Their commutator acts on $\gamma$ by a primitive root because $\tau(u/\beta)=\zeta^{-1}u/\beta$. This proves $[Z_0:L]=n$ without assuming the Kummer order in advance. Adjust the lifts by the resulting full center so that $\sigma\gamma=(u/\beta)\gamma$ and $\tau\gamma=\gamma$. The first lift has order $n$ because $N(u/\beta)=1$ for the cyclic $\sigma$ action, and the second also has order $n$. Thus $\operatorname{Gal}(Z_0/F)$ is the Heisenberg group of order $n^3$ and exponent $n$, using oddness for its exponent. Its commutator is a perfect alternating pairing on $\operatorname{Gal}(L/F)$.

For the balanced section in R2798 put $z_w=\log\|s\|_{\sup,w}$ at the places of $F_a$, and let $U_v$ denote the common upper envelope furnished there on the places over $v$ of $F$. With the usual absolute place weights,
$$
 \log|u|_w=\frac1n\log|b|_w+z_w-z_{\sigma^{-1}w},\qquad
 \sum_w d_w(U_v-z_w)\ll_E\log(2n),\quad z_w\le U_v .
$$
A weighted telescoping gives the exact formula
$$
 \log|\eta|_w=n(\bar z_v-z_w),\qquad
 \bar z_v=\frac1n\sum_{i=0}^{n-1}z_{\sigma^{-i}w}.
$$
It remains valid when the decomposition group is nontrivial, so a place occurs repeatedly in the displayed average. In particular $h(\eta)\ll_E n\log(2n)$ by taking positive parts. More importantly, at every $F$-place $v$ there is a bound uniform over **all** conjugates
$$
 \max_{\iota:Z_0\hookrightarrow\overline F_v}\log^+|\iota(\gamma^{-1})|_v
      \le U_v-\bar z_v,\qquad
       \sum_v d_v(U_v-\bar z_v)\ll_E\log(2n).                      \tag{3}
$$
The use of the inverse root in (3) follows from the upper bound on $z_w$ and will avoid loss proportional to the number of conjugates.

## Matching a prescribed rational center

Write $D=ZZ_0$ and $G=\operatorname{Gal}(D/F)$. Its two Heisenberg projections have the same translation quotient $\operatorname{Gal}(L/F)\simeq R^2$, $R=\mathbf Z/n$. Commutators for both are perfect alternating pairings on that quotient. They differ only by a unit scalar on the center because $\bigwedge^2 R^2$ has rank one. Use this scalar to identify the two central characters: take on the explicit center the primitive character through which it acts on $\gamma$, and on the prescribed center the unique primitive character that gives the same scalar on every commutator.

There is an algebraic integer $t\in Z$ of house at most $(2n)^{C_E}$ on which the prescribed center acts by that character. Indeed $[Z:\mathbf Q]\le n^3|\operatorname{GL}_2(R)|$ and the log root discriminant is $O_E(\log(2n))$ by R2802. By the small integral rational-basis lemma of R2774 there is a $\mathbf Q$-basis of integral elements of house at most a constant times the root discriminant. Apply the center Fourier sum to those elements. At least one sum is nonzero by linear independence of distinct field automorphisms, and it has house at most $n$ times that bound. The coefficients of the sum lie in $\mu_n\subset F$ and have house one.

The element $t/\gamma\in D^*$ is fixed by $[G,G]$ by the matched central characters. The quotient $G/[G,G]$ is abelian of exponent dividing $n$ since $G$ embeds in a product of two groups of exponent $n$. It acts $F$-linearly on its fixed-commutator field. Take a nonzero Fourier projection
$$
             \delta=\sum_{h\in G/[G,G]} \rho(h)^{-1}h(t/\gamma)
$$
for one of its $\mu_n$-valued characters $\rho$. Such a projection exists by character decomposition over $F$. Then $\delta^n=d\in F^*$. At any place above $v$ the nonarchimedean triangle inequality bounds this sum by its largest term, and at an archimedean place there is also a factor at most $|G|$. Since $|G|\le n^6$, the house bound on the integral $t$ and (3) give $h(\delta)\ll_E\log(2n)$. This proves the asserted estimate on $d$.

The subgroup $\operatorname{Gal}(D/L)$ is central in $G$. On it $t/\gamma$ transforms by the quotient of the two chosen primitive characters. Every nonzero Fourier projection has the same restriction there. Thus $\gamma_Z=\delta\gamma$ transforms by the character of the prescribed center alone. Its stabilizer in $\operatorname{Gal}(D/L)$ fixes exactly $Z$, proving (1). Applying the same argument after interchanging coordinates gives the second radical.

## Divisibility of the norm ideal

For $b$ a unit the product defining $\eta$ yields
$$
                 (\eta)=j(N_{F_a/F}I)/I^n
$$
where $j$ denotes extension of ideals. Indeed the product of all the conjugate ideals is the extended norm ideal, with multiplicities also at primes with decomposition or inertia. At each finite prime away from $p$, the extensions $F_a/F$ and $L/F_a$ are unramified. At good primes this follows from the usual unramified local condition; at the fixed bad primes the large-$p$ local Kummer group vanishes. The central extension $Z/L$ is unramified there by its choice. Since $d\eta$ is an $n$th power in $Z$, its valuation at every such prime of $F_a$ is divisible by $n$. Extending ideals from $F$ to $F_a$ preserves those valuations. The displayed ideal identity now gives (2).

## Sources

- [R2798, the actual norm solution, balanced local section norms, and ambiguous ideal](../notes/2026-12-13-logarithmic-height-solutions-of-both-norm-equations-between-the-original-weil-coordinates.md).
- [R2802, rational Heisenberg extensions and their ramification](../notes/2026-12-13-a-marked-unramified-cyclotomic-square-for-all-rational-usual-selmer-classes-on-their-joint-division-field.md).
- [R2774, a short integral rational basis controlled by the root discriminant](../notes/2026-12-12-a-short-rational-basis-of-cm-covering-sections-and-small-symmetric-splitting-fields-with-prescribed-frobenius.md).
