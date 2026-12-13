# R3318 — One fully split prime transfers the original residual Tate–Shafarevich group throughout the two-sided ray family and an Euler product counts all study primes simultaneously

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-fully-split-prime-transfers-the-original-residual-tate-shafarevich-group-throughout-the-two-sided-ray-family-and-an-euler-product-counts-all-study-primes-simultaneously.md)。以下保留全部证明正文。

# One fully split prime transfers the original residual Tate–Shafarevich group throughout the two-sided ray family and an Euler product counts all study primes simultaneously

Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and independent rational points $P,Q$ on this rank-two curve. Let $p$ be sufficiently large, including primes inert in $K$. Write $s_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ and $n_p=s_p-2=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$. A good rational prime $q\ne p$ is eligible at $p$ if it splits completely in $\mathbf Q(E[p])$. In particular $q=\mathfrak q\bar{\mathfrak q}$ splits in $K$ and $p\mid q-1$. Write $k_p=\mathbf F_p$ for split study primes and $k_p=\mathbf F_{p^2}$ for inert study primes.

**One-prime theorem.** Suppose $q$ is eligible and the reductions of $P,Q$ span $E(\mathbf F_q)/p$. For every $1\le b\le v_p(q-1)$ and every finite $p$-power ray character $\eta$ of $K$ of conductor $q\mathcal O_K$ whose two inertia characters both have exact order $p^b$, one has
$$
       G_\eta[\varpi]\ \simeq\
         k_p\otimes_{\mathbf F_p}\Sha(E/\mathbf Q)[p].
       \tag{1}
$$
Here $G_\eta$ is the entire usual discrete Selmer group over $K$ on the $\psi\eta$ CM line of the genuine Serre tensor twist, with $\psi$ the original CM character of $E$. The identification on the socle is induced by old cohomology followed by the old Kummer quotient. In particular it is the same kernel on the old Selmer space for all these ray characters. The hypothesis on $P,Q$ depends only on the original points and $q$.

For arbitrary eligible $q$, the following three conditions are equivalent.

1. The primitive central value of one such character attains $v_p(L(1,\psi\eta)/\Omega_K)=2/\phi(p^b)$.
2. Every such character, at every eligible depth, attains its corresponding minimum and every corresponding $G_\eta$ vanishes.
3. $\Sha(E/\mathbf Q)[p]=0$ and the reductions of $P,Q$ span $E(\mathbf F_q)/p$.

The ray family includes the anticyclotomic ring class characters and the base changes of primitive Dirichlet characters modulo $q$. In the latter case the centers are the usual $L(E,\chi,1)$. The two local characters may also be prescribed independently, subject only to the stated exact-order hypothesis. Thus the different complex centers can vary while the truth of attainment is identical on the whole family at this single rational conductor.

**Density for infinitely many simultaneous tests.** All densities below are relative to the rational primes $q$ split in $K$. For any sufficiently large threshold $Y$, put
$$
 \delta_p=\frac{1}{|(\mathcal O_K/p)^\times|}
   =\begin{cases}(p-1)^{-2}&p\text{ split in }K,\\
                 (p^2-1)^{-1}&p\text{ inert in }K,\end{cases}
 \qquad u_p=(1-p^{-1})(1-p^{-2}).
$$
Each $q$ is eligible at only finitely many $p$. The following events, defined using **all** $p>Y$, have natural densities
$$
\begin{aligned}
 D_0(Y)&=\prod_{p>Y}(1-\delta_p)
       &&\text{no eligible }p,\\
 D_P(Y)&=\prod_{p>Y}(1-\delta_p+\delta_p u_p)
       &&\text{the two points span at every eligible }p,\\
 D_L(Y)&=\prod_{p>Y}(1-\delta_p+
           \delta_pu_p{\bf1}_{n_p=0})
       &&\text{all the primitive centers attain their minima at every eligible }p.
\end{aligned}                                                    \tag{2}
$$
In particular $D_P-D_0\sim 1/(Y\log Y)$ and $1-D_P\sim1/(2Y^2\log Y)$ as $Y\to\infty$. The former counts a nonempty eligible tail at which (1) holds for every eligible study prime and every two-sided primitive ray character there. For each individual $p>Y$, the density of $q$ at which this is the unique eligible study prime above $Y$ and the two points span is
$$
       \delta_pu_p\prod_{\ell>Y,\ \ell\ne p}(1-\delta_\ell)>0.
       \tag{3}
$$
The analytic density difference satisfies, uniformly as $Y\to\infty$,
$$
  D_L(Y)-D_0(Y)
       =\big(1+O(1/Y)\big)
              \sum_{\substack{p>Y\\ \Sha(E/\mathbf Q)[p]=0}}p^{-2}.
       \tag{4}
$$
This bounds the tail transfer error independently of the original unknown Selmer dimensions. Positivity of (4) for every $Y$ would yield infinitely many trivial entire usual primary groups. Formula (2) alone gives positivity of each full Euler product even when its intersection event is satisfied vacuously.

## The two genuine ray places

All residual and discrete local conditions are usual Kummer conditions. Discard the fixed bad primes, the finite prime divisors of the saturation index of the span of $P,Q$, and the fixed exceptions in the CM image. At $q$, choose an orientation $\mathfrak q$ and put $\pi_q=\psi(\mathfrak q)$. Then $\pi_q\overline{\pi_q}=q$, and eligibility means $\pi_q\equiv1\bmod p\mathcal O_K$. The two residue unit groups are both $\mathbf F_q^\times$. Their product modulo the image of the global units gives the ray group since $K$ has class number one. Its $p$-primary part is the direct product of the two local cyclic groups. Consequently at equal exact order on both sides there are no restrictions on the pair of tame characters.

For a chosen $b$ let $e=\phi(p^b)$, $F=K_{\mathfrak p}(\mu_{p^b})$, $\mathscr O=\mathcal O_F$, $\varpi=1-\zeta_{p^b}$, using one prime $\mathfrak p$ of $K$ above $p$. Let $M$ denote the old residual CM module on that component. Its one-dimensional coefficient field is $k_p$. The two residual Kummer structures coincide outside $\mathfrak q,\bar{\mathfrak q}$. At $p$ this follows for both ordinary and supersingular reduction by the good finite-flat model and Raynaud's full faithfulness over each unramified base $K_{\mathfrak p'}$. For split $p$ take the corresponding direct summand of the finite flat isogeny kernel. At the old bad places $2,3,5$ the old local inertia character is nontrivial of prime-to-$p$ order for large $p$, and an unramified ray twist preserves this property. The geometric component group has no $p$-part there since no inertia invariants remain on the old divisible coefficient module; the residual finite condition is zero for both. Good away places have the unramified condition. The original CM line and its Tate dual have no global invariants at large $p$. The full local and period comparisons over the unramified $p$-adic base are in [the split and supersingular single-value formula](../notes/2026-12-13-supersingular-inert-mark-minima-and-independent-exact-cm-central-values-along-the-same-prime-arithmetic-progressions-at-distinct-study-primes.md).

At either marked place $v$, the local residual module is trivial, and residue cardinality $q$ is one modulo $p$. Let $U_v$ be its one-dimensional unramified line. For any tame generator, $\eta(\tau_v)-1$ has exactly $\varpi$-valuation one. The torsion in $H^1(I_v,T_\eta)$ is therefore $\mathscr O/\varpi$. The Frobenius eigenvalue on that quotient is the original eigenvalue times the unramified twist value divided by $q$, congruent to one since $q$ is eligible. Thus the rational component group has length one at each place, even if the other local ray character contributes a nontrivial unramified multiplier. The invariants of $V_\eta/T_\eta$ are its full $\varpi$-torsion locally, and its rational finite space is zero. The residual pullback of the discrete condition is the coboundary line obtained from a lift of an invariant generator to $\varpi^2$-torsion. On $\tau_v$ its value is nonzero, so this line is transverse to $U_v$. No assumption that it is purely ramified in a chosen Frobenius coordinate is required.

The abelian variety realizing the character is the twist by $\eta$ of $E_K\otimes_{\mathcal O_K}\mathcal O_{K(\mu_{p^b})}$. The centralizer of the twisting image $\mu_{p^b}$ on the regular integral lattice is exactly $\mathcal O_{K(\mu_{p^b})}$. The period valuations use the original CM period $\Omega_K$ minimal at $p$. The trace-dual factor for tensoring occurs on both the integral Betti cohomology and the cotangent lattice, and the finite twist splits over an unramified extension at $p$. Thus its integral period changes only by a $p$-adic unit after the common trace dual cancels. These statements do not require an anticyclotomic restriction on $\eta$.

For precision with characters, choose the minimal period of this rational curve to be real up to a fixed algebraic factor prime to the study primes. Put $\eta^\dagger=(\eta^c)^{-1}$, where superscript $c$ acts on ideals of $K$. The character used in the numerator of the equivariant BSD formula is the coefficient conjugate of the Tate character. Replacing ideals by their conjugates changes $L(\overline{\psi\eta^\dagger},1)$ into $L(\psi\eta,1)$. For the anticyclotomic line $\eta^\dagger=\eta$, while a base change of a Dirichlet character is sent to the inverse. This involution preserves the full two-sided ray family and its depths. Consequently the exact equality in the selected component is
$$
         e\,v_p\big(L(\psi\eta,1)/\Omega_K\big)
          = 2+\operatorname{length}_{\mathscr O}G_{\eta^\dagger}.
         \tag{5}
$$
For nonzero center this is the rank-zero equivariant theorem of Burungale and Flach, including both of the component terms computed above. Nonvanishing of all algebraic conjugate primitive central values in applying the theorem follows from equivariance of the critical weight-two values, with their periods. For zero center take both sides infinite, by Burungale and Tian's rank-zero converse for every even-weight CM newform, applied to the induction and using Shapiro for finite local conditions. The unit ambiguity in the CM period, and the Gauss sum at $q$ in the Dirichlet period convention, do not change the valuation at $p\ne q$. [Burungale–Flach, Theorem 1.2](https://arxiv.org/pdf/2206.09874#page=6) and [Burungale–Tian, Theorem 3.1](https://arxiv.org/pdf/2506.03465v2#page=5).

## One rational Frobenius supplies both old rows

Put $S=\operatorname{Sel}_p(E/\mathbf Q)$ and let $S_K$ be the old residual Selmer on the component $M$ over $K$. Restriction and projection in the split case, and semilinear descent in the inert case, identify $S_K$ with $k_p\otimes_{\mathbf F_p} S$. Choose a rational cocycle basis of $S$. The unramified Frobenius translations $v_j\in E[p]$ at a place over $q$ can be treated as actual vectors since the linear Frobenius is identity. At the conjugate place the vectors are $cv_j$: the conjugation formula for a rational cocycle has no coboundary term on an element acting trivially on $E[p]$.

At split $p$, projecting the two sets of values onto $M$ gives the two ordinary coordinates of the same $v_j$, up to a fixed unit in one row after choosing a compatible basis of $E[p]$. At inert $p$ identify $E[p]$ with $k_p$. Then the two finite evaluations are $v_j$ and $t v_j^p$ for a common nonzero $t$ since $c$ acts semilinearly. In a fixed basis $1,\omega$ of $k_p/\mathbf F_p$ the change from the two underlying rational coordinates to the two CM rows has determinant $t(\omega^p-\omega)\ne0$. In both cases the rank of the two old CM localizations over $k_p$ is the rank, over $\mathbf F_p$, of the $2$ by $s_p$ matrix of the rational $v_j$. Its restriction to the old rational points $P,Q$ has rank two precisely when their reductions span $E(\mathbf F_q)/p$: at this good prime local Kummer identifies the latter with the unramified degree-one cohomology $E[p]/(\operatorname{Fr}_q-1)E[p]=E[p]$.

Let $r_q$ be the rank of the two old localizations on all of $S_K$. All old classes in their common kernel survive in $G_\eta[\varpi]$, so this socle has dimension at least $s_p-r_q$. If $r_q=2$, the common kernel is the entire socle. Indeed the old dual finite localization is onto the direct sum of the two dual unramified lines. In the split case the dual CM component is the conjugate component, with the two marked primes interchanged; in the inert case the principal polarization gives duality on the underlying $\mathbf F_p$-spaces. Poitou–Tate therefore identifies the relaxed two-place group with the old group, and intersecting with the transverse new lines imposes zero old localization at both places. The absence of global residual invariants identifies this residual group with the socle of the entire discrete Selmer group.

When the rank is already two on the old rational point plane, that plane maps isomorphically onto the two local lines after coefficient extension. The projection of the common kernel to the old Selmer quotient by the point plane is then an isomorphism. Explicitly, from any lift of an old Sha class subtract the unique rational-point-plane vector with the same two localizations. The resulting element is independent of the lift and belongs to the common kernel. The original Kummer sequence and saturation at $p$ identify the quotient with the right side of (1). This proves (1), also when the original or a new usual primary group has positive corank. In general a zero socle forces $s_p\le r_q\le2$ and hence $s_p=2$, with full rank on the original points. Conversely those two conditions give a zero socle, and a discrete primary group with zero socle vanishes. Together with (5) this proves all three equivalences.

The [arbitrary-character theorem at inert study primes](../notes/2026-12-10-a-common-valuation-bound-for-every-prime-to-p-character-of-p-power-order.md) already proves a uniform lower bound by the old Selmer dimension, the finite-flat comparison and general component-length corrections. The two-place exact socle transfer here also identifies the point quotient and determines the full family of attaining characters. The earlier [one-prime realization on both tame directions](../notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md) uses Frobenius $-I$, for which the old local cohomology vanishes, and controls secondary lifting pairings. Here the Frobenius is $+I$, there are two actual component lengths, and the two primary finite localizations cut out the original point space directly.

## From finitely many study primes to all of them

For each large $p$ the division field over $K$ has Galois group $C_p=(\mathcal O_K/p)^\times$, and on any finite set of these primes the image is the product of the Cartans by the idelic CM formula. Conditional on $q$ split in $K$, the probability of eligibility is thus $\delta_p$. In the simultaneous Kummer extension of the two points over any prescribed finite old division compositum, the translations are the whole product of $E[p]^2$: the scalar $-I$ kills the inflation term, the rational residual normalizer module is simple with endomorphism ring $\mathbf F_p$, and the restrictions of $P,Q$ are independent at large $p$. Distinct prime translation subgroups have coprime orders. This is also a consequence of the [full residual compositum](../notes/2026-12-13-supersingular-inert-mark-minima-and-independent-exact-cm-central-values-along-the-same-prime-arithmetic-progressions-at-distinct-study-primes.md). Chebotarev therefore gives an independent product model for any finite set of study primes. Given eligibility at $p$, the two rational Kummer vectors are independently uniform in $E[p]$, whose basis probability is $u_p$. The one-prime theorem says that conditional on eligibility the probability of analytic attainment is $u_p{\bf1}_{n_p=0}$.

For the passage to an infinite set an analytic tail bound is required. For split rational $q\le X$, eligibility at $p$ implies $\pi_q=1+p\alpha$ for some $\alpha\in\mathcal O_K$ and $N(\pi_q)=q$. If $Y<p\le X^{1/4}$, then the prime ideal $(\pi_q)$ lies in the identity ray class modulo $p\mathcal O_K$. The modulus has norm $p^2\le \sqrt X$. Since $K$ has class number one and fixed finite unit group, its ray class number is $|C_p|/[\mathcal O_K^\times:\mathcal O_{K,p\mathcal O_K}^\times]\gg p^2$, with the denominator the size of the image of the global units. The number-field Brun–Titchmarsh inequality for this single ray class gives
$$
       \#\{q\le X:q\text{ eligible at }p\}
           \ll_K\frac{X}{p^2\log X}\qquad (p\le X^{1/4}).
$$
For $p>X^{1/4}$, the disk $|1+p\alpha|\le\sqrt X$ contains $O_K((\sqrt X/p+1)^2)$ lattice points. Eligibility implies $p\le\sqrt X+1$ by Hasse and $p^2\mid\#E(\mathbf F_q)$. In this range the lattice bound is $O_K(X/p^2)$ uniformly. Summing over the integers $p>X^{1/4}$ gives $O_K(X^{3/4})$. Thus uniformly for any fixed large threshold $Z$,
$$
 \limsup_{X\to\infty}
 \frac{\#\{q\le X:q\text{ eligible at some }p>Z\}}
      {\#\{q\le X:q\text{ splits in }K\}}
          \ll_K\sum_{p>Z}p^{-2}\ll_K (Z\log Z)^{-1}.
 \tag{6}
$$
This counts the larger eligibility event, independent of point translations and Selmer conditions. [Hinz–Lodemann, *On Siegel zeros of Hecke–Landau zeta-functions*, Theorem 4](https://doi.org/10.1007/BF01301691) and [Akbary–Murty, *An analogue of the Siegel–Walfisz theorem for the cyclicity of CM elliptic curves mod $p$*, Lemmas 2.4–2.5](https://www.cs.uleth.ca/~akbary/cyclic-IJPAM.pdf#page=5).

Truncate all tests at $Z$, apply finite independence, and let $Z\to\infty$ in (6). This gives all three natural densities in (2) and the individually prescribed event (3). For their asymptotics use $\delta_p=p^{-2}(1+O(1/p))$ and $1-u_p=p^{-1}+O(p^{-2})$. Partial summation and the prime number theorem yield $\sum_{p>Y}p^{-2}\sim1/(Y\log Y)$ and $\sum_{p>Y}p^{-3}\sim1/(2Y^2\log Y)$. Expanding the absolutely convergent products gives the two claims about $D_P$ and $D_0$. Finally
$$
 D_L-D_0=D_0\left(\prod_{\substack{p>Y\\n_p=0}}
             \left(1+\frac{\delta_pu_p}{1-\delta_p}\right)-1\right).
$$
The sum of the nonnegative factors minus one is $O(1/(Y\log Y))$, and each individual increment is $p^{-2}(1+O(1/Y))$. Expansion gives (4), including the case where the sum is empty. The densities isolate the additional analytic input the original problem still needs: an estimate proving that the attainment event on at least one eligible prime exceeds the contribution of empty support on every tail.
