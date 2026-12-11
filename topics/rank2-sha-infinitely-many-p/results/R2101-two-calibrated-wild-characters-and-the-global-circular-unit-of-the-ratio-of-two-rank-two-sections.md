# R2101 — Two calibrated wild characters and the global circular unit of the ratio of two rank-two sections

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-calibrated-wild-characters-and-the-global-circular-unit-of-the-ratio-of-two-rank-two-sections.md)。以下保留全部证明正文。

# Two calibrated wild characters and the global circular unit of the ratio of two rank-two sections

Retain the two degree-$360$ sections $s_A,s_B$ of $E_{225},E_{-200}$, $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and $\lambda=2+\delta$. The [primitive conductor calculation](../notes/2026-12-11-the-exact-conductor-of-every-primitive-logarithmic-character-of-the-ratio-of-two-rank-two-ordinary-measures.md) gives the scalar
$$
 \sum_{a\in I}\chi(a)-\sum_{b\in J}\chi(b),\qquad
 I=(4\delta,10,2\lambda,2\bar\lambda),\
 J=(\delta,5\delta,3\lambda,3\bar\lambda)
$$
for nonvanishing of the physical logarithmic resolvent. Fix any primitive pure wild character $\chi$ of the opposite ordinary ray of exact conductor $V^k$, $k\ge2$. Its wild cyclic target has order $p^{k-1}$. Write it additively in the following multiset calculation only, putting $x=\chi(2), y=\chi(\delta), z=\chi(5), w=\chi(\lambda),v=\chi(\bar\lambda)$ in $\mathbf Z/p^{k-1}$. The sparse cyclotomic polynomial test gives
$$
 \{2x+y,x+z,x+w,x+v\}=\{y,y+z,2y+w,2y+v\}
$$
as multisets precisely when this first resolvent vanishes. Indeed $\chi(3)=2y$ because the character kills $-1$. The sum gives $5x=5y$. With $x=y$, cancel $x+z$ and subtract $x$ from the three remaining entries to find
$$
             \{2x,w,v\}=\{0,x+w,x+v\}.                                 \tag{1}
$$
If $x=0$ this holds identically. Otherwise either $w=0$ or $v=0$. In the former case the remaining pair reads $\{2x,v\}=\{x,x+v\}$, so $v=x$. Exchanging the last two entries gives the other case. Thus the full test is $x=y$ and either $x=0$ or $\{w,v\}=\{0,x\}$.

Now take the second fixed calibration $s_A(\lambda z),s_B(\bar\lambda z)$ on degree $2520$. Use the fixed ordinary ray enlarged to account for the pullbacks. Its unit domain is unchanged and its two usual logarithmic tests are exactly those of $s_A,s_B$, respectively, since their unit masses vanish and $\lambda,\bar\lambda$ are $p$-units. Consider the logarithmic resolvent of the ratio of its two physical masses at the primitive points of this polarization. Write $A_\chi,B_\chi$ for the multiplicative character sums on the complete six old sigma multipliers of each section, with no common factors discarded. Factors differing by a sixth root give the same character. Their difference is the difference above, since the two extra old terms cancel by the [complete common-polarization divisor](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md). The new multiplier is
$$
                  \chi(\lambda) A_\chi-\chi(\bar\lambda) B_\chi .      \tag{2}
$$
This uses multiplicative character notation. The Fourier-Green and global-unit comparison proving the conductor formula applies unchanged to six numerator and six denominator terms. In particular nonvanishing is equivalent to that of (2). The different degree changes the generator of the physical primitive labels by a unit, which multiplies the character sum by a nonzero factor. Neither $A_\chi$ nor $B_\chi$ vanishes: a sum of six pure $p$-power roots with positive multiplicities cannot vanish for $p>6$, for instance by reducing at the prime over $p$. When the original multiplier is zero, the second one is zero precisely if $w=v$. In (1), with $w=v$, the alternative for $x\ne0$ is impossible. The simultaneous vanishing is therefore equivalent to
$$
 \begin{split}
   2^{p-1}&\equiv3^{p-1}\equiv1\pmod{p^k},\\
   (\lambda/\bar\lambda)^{p-1}&\equiv1\pmod{V^k}.                      \tag{3}
 \end{split}
$$
The first two entries are rational integers, and $2y=\chi(3)$ with $p$ odd. Faithfulness of a primitive wild character gives (3) in both directions. In particular failure of the classical base-two Wieferich congruence at any retained prime forces a genuine first-wild nonzero logarithmic resolvent of the same two original curve measures in one of these fixed calibrations. Their usual bottom derivatives are a separate test.

There is a second arithmetic reading valid without the strong ordinary ray restriction. Let $p$ be any sufficiently large prime away from the fixed conductor and $p$ split or inert in $K$. On the full $p^k$-division orbit take a generator $P$ of $E_1[p^k]$ as an $\mathcal O_K/(p^k)$-module and the character $\chi=\theta\circ N$ on $(\mathcal O_K/(p^k))^\times$ for a primitive pure wild Dirichlet character $\theta$ of conductor $p^k$. It factors through the ray class group, since $N\mu_6=1$. If $p$ splits it is primitive on each factor; if $p$ is inert, norm on the principal unit quotients of the unramified quadratic local field is surjective. The conductor is $(p^k)$. The CM reciprocity on units acts through the full ray class group on the $\mu_6$-invariant quantity $U([c]P)$. Indeed the Weber quotient by the automorphisms of $E_1$ realizes the ray class field of $K$ (class number one). In particular the absolute values at embeddings of this ray field over $K$ are all obtained by these multiplications.

The proof of the primitive-character formula applies on this group as well. At $p$ itself $U$ is a unit at all the arguments: in inert reduction all points reduce to $O$; in split reduction a full primitive point has a nonzero component of exact order $p^k$ on the étale axis. At old places the ratios of conjugates are units by the same potentially good reduction calculation. The finite additive Gauss sum is over $\mathcal O_K/(p^k)$, with primitive trace-dual additive character; at split $p$ it is the product of the two nonzero local Gauss sums. Thus the physical $p$-adic logarithm of this full-ray unit has nonzero $\chi$-resolvent precisely when $M(\chi)\ne0$. Now $w=v$ automatically since $N\lambda=N\bar\lambda=7$, $x=\theta(4)$ and $y=\theta(3)$. The calculation above shows that the unique uncalibrated multiplier vanishes precisely when $2^{p-1}\equiv3^{p-1}\equiv1\bmod p^k$. This last assertion concerns the full division orbit and a norm-inflated character. At split primes the ordinary cylinder uses just the opposite axis; at inert primes the norm direction differs from the norm-one direction. Consequently full-ray nonvanishing does not establish ordinary or signed Selmer finiteness for either curve.


## The global cyclotomic unit, with integral finite-level scale

We give a global equality for the actual algebraic numbers, at split and inert $p$. Let $\epsilon=\chi_{-3}$, take $D=p^k$, $k\ge1$, and choose compatible generators $P_k=\Omega/D$ in the period uniformization with lattice $\Omega\mathcal O_K$. Choose $\zeta_D=\exp(2\pi i/D)$ in the same complex embedding. Write $\Delta\subset(\mathbf Z/D)^\times$ for the Teichmüller group (all units for $k=1$) and $F_D=\mathbf Q(\mu_D)^\Delta$. Set
$$
 C_D=\prod_{a\in\Delta}(1-\zeta_D^a),\qquad
 W_D=\prod_{\substack{c\in(\mathcal O_K/D)^\times\\Nc\in\Delta}}U([c]P_k),
 \qquad t_D=(p-1)|\ker N|.
$$
Both numbers belong to the totally real $F_D$. Indeed the CM action over $K$ is multiplication on labels, with action on $\mu_D$ by the norm (the Weil pairing). Omitting scalar sixth roots in passing to the Weber orbit does not alter any label action on $U$; the displayed products count all labels. The norm map is surjective for the split and unramified quadratic local algebras. Conjugation sends $P_k$ to a unit associate, since $\bar\Omega/\Omega\in\mu_6$. The normalized function $U$ is rational: conjugating its two sigma lists replaces its unnormalized quotient and its value $\rho_0$ by the same sign times their originals. The defining norm condition is consequently stable under conjugation. Since $K\cap\mathbf Q(\mu_D)=\mathbf Q$ and the field fixed by $\Delta$ on the cyclotomic side is real, the real elements of $KF_D$ belong to $F_D$.

Let $\sigma_a(\zeta_D)=\zeta_D^a$, using its restriction for an action on $F_D$. For the representative $1\le a\le D$ of each unit define
$$
 K_D(a)=\sum_{i=0}^2 i\,\epsilon(a+Di),\qquad
 B_D=\sum_{a\in(\mathbf Z/D)^\times}K_D(a)\sigma_a^{-1},\qquad
 M_D=\sum_{a\in I}\sigma_{Na}-\sum_{b\in J}\sigma_{Nb}.
$$
Each $K_D(a)$ lies in $\{-2,-1,1,2\}$. The two nonzero character values in the sum over $i$ have opposite signs. In the integral group ring the group action in an exponent means multiplication of the indicated conjugates. Then the following identity holds in $F_D^\times$:
$$
              (4/3)^{5t_D}W_D^2=C_D^{-B_DM_D}.                         \tag{4}
$$
In particular the normalized left side is a global unit. The norm-one split double calibration above and this cyclotomic projection use different sets of points.

To prove (4), write $g$ for minus the logarithm of the absolute value of the reduced sigma function on $\mathbf C/\mathcal O_K$, with any constant. The mean-zero Green equation gives Fourier coefficient $\sqrt3/(4\pi Nw)$ at $\exp(2\pi i\operatorname{Tr}(wz/\delta))$ for $w\ne0$: the area is $\sqrt3/2$ and the Laplacian eigenvalue is $16\pi^2 Nw/3$. Rescaling the actual periods adds a constant only. The Gaussian corrections cancel in $\rho$ by equality of the two norm sums. With $\widehat L(\theta)=\sum_d\bar\theta(d)L(d)$ for logs of absolute values at $\sigma_d$, take a nontrivial primitive wild Dirichlet character $\theta$ of conductor $D$ and put $\kappa=\theta\epsilon$ of conductor $3D$. The Fourier sum of $\log|W_D|$ over $\operatorname{Gal}(F_D/\mathbf Q)$ expands to the original full torus sum with $\bar\theta(Nc)$. Reindexing the Green sum by the old multipliers and grouping the six unit associates in $\mathcal O_K$ gives
$$
 \widehat{\log|W_D|}(\theta)=
 -M(\theta\circ N)\frac{3\sqrt3}{2\pi}G_D(\theta)
       L(1,\theta)L(1,\kappa),\quad
 G_D(\theta)=\sum_{c\bmod D}\bar\theta(Nc)e^{2\pi i\operatorname{Tr}(c/\delta)/D}.
$$
Characters are extended by zero on nonunits. The Hecke series here is $\zeta_K$ twisted by $\theta\circ N$, including its Euler factor at $3$, and factors with the two displayed Dirichlet characters. One may first use the heat regularization of the Green sum, or $|w|^{-2s}$ for $s>1$, and then take $s\downarrow1$. At the nonzero arguments the Green sums converge under this regularization; the Hecke series for the nontrivial characters is regular at one.

Write $\tau(\theta)=\sum_t\theta(t)e^{2\pi i t/D}$. In $c=x+y\delta$, valid modulo the odd $D$, one has $Nc=x^2+3y^2$ and $\operatorname{Tr}(c/\delta)=2y$. Expand $\bar\theta(Nc)$ by the Fourier transform of $\theta(t)$ and complete the square in $y$. The product of the two quadratic sums with coefficients $t,3t$ is $(\frac{-3}{D})D$ for every unit $t$. The remaining exponential is evaluated at $-1/(3t)$. It follows, since $\theta$ is even and $\tau(\theta)\tau(\bar\theta)=D$, that
$$
       G_D(\theta)=\epsilon(D)\bar\theta(3)\tau(\bar\theta)^2 .
$$
Also
$$
 \widehat{\log C_D}(\theta)=-\tau(\bar\theta)L(1,\theta),\quad
 L(1,\kappa)=\frac{\pi i\,\tau(\kappa)}{3D}B_{1,\bar\kappa},\quad
 \tau(\kappa)=\theta(3)\epsilon(D)\tau(\theta)i\sqrt3 .
$$
The first formula follows from the Fourier series of $\log|1-e^{2\pi ix}|$. The second follows from the sine part of the same series for the odd primitive $\kappa$, equivalently from $\sum_{n\ge1}\sin(2\pi nx)/n=\pi(1/2-x)$, and the last follows by Chinese remaindering. The common quotient of logarithmic Fourier coefficients, without the multiplier $M(\theta\circ N)$, is therefore exactly $-3 B_{1,\bar\kappa}/2$. Finally
$$
 3 B_{1,\bar\kappa}=\sum_{a\bmod D}^{*}K_D(a)\bar\theta(a)
$$
by splitting the usual Bernoulli sum at modulus $3D$ into $a,a+D,a+2D$. This gives the sign and the inverse in (4), since replacing an input by its $\sigma_a$ conjugate multiplies its Fourier coefficient by $\theta(a)$.

For a nontrivial character of conductor $d=p^j$ dividing $D$, the preceding formulas still use the Fourier values at $d$. Indeed the additive sum over lifts of $c\bmod d$ forces $D/d$ to divide $w$ in $\mathcal O_K$. Its factor $(D/d)^2$ cancels the inverse norm of $D/d$ in the Green coefficient. In an $s>1$ regularization the net scalar tends to one at $s=1$. The cyclotomic norm of $1-\zeta_D$ to conductor $d$ is $1-\zeta_d$. Further, summing $K_D(a')$ over the $D/d$ lifts of each unit $a\bmod d$ gives exactly $K_d(a)$: combine the three residue classes in the expression $D^{-1}\sum_i(a'+Di)\epsilon(a'+Di)$, then separate successive blocks of three modulo $3d$. Each constant shift in such a block sums to zero. The old norm multiplier also projects exactly. Thus all nontrivial characters at level $D$ obey (4).

For the trivial character, every old multiplier permutes the entire label group, so the product of the absolute values of $\rho(cP_k)$ over all labels is one by the reduced sigma formula. The normalizing factor contributes $\log|\rho_0|$ per label. Since $|\rho_0|^2=(4/3)^5$, this gives precisely the scalar in (4). Fourier inversion proves equality of the real logarithms at every conjugate. Both sides of (4) are positive real numbers: $W_D$ is real, and the factors in $C_D$ occur in complex conjugate pairs. Thus (4) has no residual sign, root of unity, rational idempotent denominator, or restriction on the exponent of the Kummer map.

## The two augmentation orders and the split ordinary scale

Work in the cyclotomic Iwasawa algebra of the group $\Gamma=1+p\mathbf Z_p$, use $\gamma=1+p$, $X=\gamma-1$, $L=\log_p(1+p)$, and write $\ell(b)=\log_p(b)/L$ with $\log_p(p)=0$. Let $B,M$ be the two compatible integral operators in (4). Let $c$ be the norm-compatible Kummer system of the $p$-units $C_D$. Its specialization at the rational field equals $\operatorname{Kum}(C_p)=\operatorname{Kum}(p)$, of valuation one. The normalized elliptic units in (4) therefore have the exact global Kummer representative $-BM c$, at every precision. The sum of the coefficients of $M$ is zero, and
$$
       M'(0)=\ell(N\rho_0)=\ell((4/3)^5)\ne0 .
$$
The augmentation of $B$ is $3(1-\epsilon(p)) B_{1,\epsilon}=-(1-\epsilon(p))$. This is the trivial-character Bernoulli sum with $p$ omitted; the value $B_{1,\epsilon}=-1/3$ is immediate from residues $1,2$ at $3$. Hence for every sufficiently large inert $p$ the first divided class $-(BM/X)c$ specializes to
$$
               2\ell((4/3)^5)\operatorname{Kum}(p)\ne0.               \tag{5}
$$

For split $p$ let $\pi,V=\bar\pi$ generate the two places, $N\pi=p$, with $\pi$ at the marked physical place. The rank-one Gross formula over $\mathbf Q$ gives
$$
 B'(0)=-\frac{3}{L}L'_p(\epsilon\omega,0)
       =-\frac{2}{L}\log_{\mathfrak p}V .                              \tag{6}
$$
Here is the parameter and sign check. Let $\mathscr L\in\mathbf Z_p[[\Gamma]]$ be the projected Dirichlet Stickelberger measure, with $\theta(\mathscr L)=L_{(p)}(0,\epsilon\theta)$ for finite wild twists. The finite sums in (4) give $B=-3\iota\mathscr L$, where $\iota(\gamma)=\gamma^{-1}$. The standard convention is $\langle\ \rangle^{-s}(\mathscr L)=L_p(\epsilon\omega,s)$. Thus $L\mathscr L'(0)=-L'_p(\epsilon\omega,0)$. The character $\epsilon$ is odd, $p$ is split and the anticomplex $p$-unit $\pi/V$ has order $1$ at $\mathfrak p$. The Gross regulator is $-\log_{\mathfrak p}(\pi/V)/1=2\log_{\mathfrak p} V$ and $L(0,\epsilon)=1/3$, proving (6). This is the proved rational-base case of Gross's formula. See [Dasgupta–Darmon–Pollack, equations (7), (8) and Remark 6](https://services.math.duke.edu/~dasgupta/papers/Dasgupta-Darmon-Pollack.pdf), and [the finite-character and derivative conventions, §3](https://services.math.duke.edu/~dasgupta/papers/qexpansion.pdf).

Consequently the split global Kummer representative $-(BM/X^2)c$ specializes at $\mathbf Q$ to
$$
    \frac{2\ell(N\rho_0)\log_{\mathfrak p} V}{L}\operatorname{Kum}(p).
                                                                         \tag{7}
$$
This is nonzero: $N\rho_0$ is a rational unit at $p$ other than a root of unity and $V$ generates a prime distinct from $\pi$. The Iwasawa logarithm at $\mathfrak p$ can kill the algebraic unit $V$ there only if $V$ is a root of unity. Since $\bar\rho_0=-\rho_0$, one has $\ell(N\rho_0)=2\ell_V(\rho_0)$. On the original ordinary ray the right side of (7) is exactly $-4R'(0)\operatorname{Kum}(p)/L$ with the unaltered [oriented elliptic-unit measure](../notes/2026-12-11-the-nonzero-ordinary-first-derivative-of-the-oriented-elliptic-unit-of-two-rank-two-curves.md). This identifies its signed scalar in the global cyclotomic Kummer line. These divided representatives have precisely the stated orders in the cyclic $\mathbf Z_p[[\Gamma]]$-module generated by $c$: a series annihilating $c$ has zero values at all primitive finite characters by the nonzero logarithmic resolvents of $C_D$ and their unit differences, hence is zero. For the unit differences this follows from Dirichlet's unit embedding after using $(\sigma-1)C_D$ so the valuations at $p$ vanish. Equivalently the explicit nonzero specialization in (5) or (7) alone proves the particular representative is not further divisible by $X$.

The normalized elliptic units and (5)–(7) are global Tate Kummer classes. On an inert study prime a pure anticyclotomic wild character has $x=y=0$, $w=-v$ in (1), so its unrotated original multiplier vanishes identically at every depth. In the split case the norm character on the full division orbit uses both places, whereas the physical ordinary cylinder uses one. Formula (7) matches the latter's pointwise logarithm of the mass ratio. A comparison taking the two original mass-weighted Selmer derivatives to this global Tate class would decide whether they can vanish together. Such a map is still required.
