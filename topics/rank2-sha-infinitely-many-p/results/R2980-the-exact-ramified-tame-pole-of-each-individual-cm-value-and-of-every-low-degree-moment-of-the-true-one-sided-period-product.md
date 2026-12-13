# R2980 — The exact ramified tame pole of each individual CM value and of every low-degree moment of the true one-sided period product

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-ramified-tame-pole-of-each-individual-cm-value-and-of-every-low-degree-moment-of-the-true-one-sided-period-product.md)。以下保留全部证明正文。

# The exact ramified tame pole of each individual CM value and of every low-degree moment of the true one-sided period product

Take the retained split conductors $q$, prime angular orders $p=P^+(q-1)$, cyclic angular field $F/K$, and rank-zero augmentation variety $B/\mathbf Q$ of [the global norm formula](../notes/2026-12-13-an-exact-global-toric-norm-for-the-auxiliary-tate-shafarevich-group-and-three-quarters-empty-components-at-its-ramified-conductor.md). Write $M=K(\mu_p)$, $H=M^+$, $A:y^2=x^3+225$, and $n=p-1$. We now resolve one of the two individual real multiplication components in each [opposite angular pair](../notes/2026-12-13-opposite-angular-values-give-the-exact-fitting-ideal-at-every-real-cyclotomic-place-including-the-ramified-conductor.md).

Fix one of the two CM orientations on $A$, one embedding of the algebraic numbers in $\overline{\mathbf Q}_q$, and the corresponding prime $v$ of $K$ for the action on its Lie algebra. Normalize $v_q(q)=1$. The $n$ embeddings $\tau$ of $M$ above this fixed embedding of the CM endomorphisms give $n$ distinct places on $H$. View $s\in\operatorname{Gal}(F/K)$, a fixed generator, as the endomorphism of the Weil restriction induced by its action on $F$. If $t$ is a tame eigenuniformizer of $F_w/K_v$ with $s(t)=\xi t$, define
$$
       1\le d_\tau<p,\qquad \xi^{d_\tau}=\tau(s).
$$
In this expression $\tau(s)$ denotes the scalar on the angular lattice of $B$. Put $h_\tau=\operatorname{length}_{\mathbf Z_q}\Sha(B/\mathbf Q)[\tau|_H^\infty]$, where the notation denotes the primary group at that place of $H$.

Let $\Theta_\tau$ be the corresponding individual central value divided by the fixed CM period of $A$. To specify the labeling unambiguously, use $L(\bar\phi_{B,\tau},1)$ in the convention of Burungale–Flach for the endomorphism $s$ just defined. These are the $L_K(\psi_A\chi,1)$ for the nontrivial angular characters. Indeed the Tate permutation factors act by left translation by $\gamma|_F$ for $\gamma\in G_K$; the endomorphism induced by $s$ acts on the same basis by right translation by $s^{-1}$. Thus for the orientation in which the original Serre–Tate character specializes to $\psi_A$, the twist $\chi$ sends $\gamma|_F=s^a$ to $\tau(s)^{-a}$. Conjugation of ideals identifies the value of the conjugate Hecke character with this same central value. Replacing the old CM orientation exchanges the inverse labels. The fixed old CM period may be chosen from a rational Betti and a rational differential basis for $A$; changing it by a fixed algebraic factor has no effect on the stated valuations for sufficiently large $q$.

**Theorem.** One has the single-component identity
$$
                v_q(\Theta_\tau)=h_\tau-\frac{d_\tau}{p},
                    \qquad h_\tau\in2\mathbf Z_{\ge0}.                  \tag{1}
$$
The $d_\tau$ are a permutation of $1,\ldots,p-1$. For
$$
         N_0=\#\{\tau:h_\tau=0\}\ge n\left(\frac34+
                        \frac{\log\log q-O_\beta(1)}{4\log q}\right)
$$
of the individual values, (1) is an actual pole of magnitude $d_\tau/p$. On every other component the valuation is at least $2-d_\tau/p$. This distinguishes the two sides of an opposite pair.

Apply [the one-sided Artin period identity](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md) on the axis with this one conductor. Let $V=P P^*$ be its actual normalized product in the cyclic group algebra, with the indicated conjugate coefficient and inverse angular labels in $P^*$. At a nontrivial character $\eta$, $V(\eta)$ is a fixed algebraic factor times $\Theta_\tau$ with $\chi=\eta^2$, and $V(1)=0$. In particular the two readings have total valuation (1) at $\eta$. For
$$
                  D=\max_{\tau:\,h_\tau=0}d_\tau\ge N_0,
$$
every individual group coefficient of $V$, every difference of two distinct coefficients, and its first ordinary group-index moment have the same valuation $-D/p$. More generally, fix index representatives $0,\ldots,p-1$ and write $V=\sum_i V_i[s]^i$. For every $f\in\mathbf Z_q[X]$ of degree $k\le N_0$ whose reduction still has degree $k\ge1$,
$$
            v_q\!\left(\sum_{i=0}^{p-1} f(i)V_i\right)
                =-\frac{D_f}{p},\qquad
                    N_0-k+1\le D_f\le D.                               \tag{2}
$$
These true moments cannot lie in a field whose ramification index at $q$ is prime to $p$. In particular a formula for all such moments by algebraic numbers in a fixed number field would miss the moving ramification. This conclusion concerns the product of the readings and their additive transforms, without identifying which of the two individual readings has the pole.

## Comparing one integral CM period at the conductor

Use the actual $M$-equivariant rank-zero identity of [Burungale and Flach, Theorem 1.2 and Definition 1](https://arxiv.org/pdf/2206.09874). Its period compares the integral Néron differentials, tensored with the inverse different of $K/\mathbf Q$, with the integral Betti cohomology by the trace of integration. At $\tau$ the inverse different is a unit. The two finite point groups are zero and the rational component groups have orders prime to $q$, as proved in the global norm formula.

Here are the choices needed to calculate its local period factor even when it is fractional in the split coordinates. Write $J$ for the augmentation lattice. On Betti cohomology over the chosen complex embedding of $K$ the angular lattice is $J^\vee=\mathbf Z[C_p]/\mathbf Z\sum s^i$, isomorphic to $\mathbf Z[\zeta_p]$ after a choice of cyclic basis. Choose an integral generator $b$ of this free rank-one cyclotomic module and a fixed $K$-basis $\gamma_A$ of $H^1(A(\mathbf C),\mathbf Q)$ integral and primitive away from fixed places. Then $\gamma_A\otimes b$ is a Betti generator at $\tau$. On differentials choose a fixed rational differential $\omega_A$ minimal away from fixed places. The split coordinate over $F$ has differential generator $\omega_A\otimes b$, using the same angular cohomology action. With this choice the split comparison in the $\tau$ coordinate is precisely the fixed old CM period $\Omega_A$: integration on $A^n$ is the elliptic integration map tensored with the identity on $J^\vee$. The scalar of the trace-integration convention on the chosen CM type belongs to the fixed old comparison. All Betti primitivity assertions here concern large $q$, at which both $M$ and the Fourier decomposition of the angular lattice are split integral.

Take any rational $M$-basis $\omega_B$ of $H^0(B/K,\Omega)$. In the chosen split eigenline its coefficient relative to $\omega_A\otimes b$ is an algebraic number $\alpha_\tau$. More concretely, one expands the split differential in $F\otimes_{\mathbf Q}J^\vee$, and uses the indicated evaluation of the cyclic operator and the chosen embedding of $F$. Evaluating at the complex place gives period $\alpha_\tau\Omega_A$ for $\omega_B$ relative to $\gamma_A\otimes b$. The same algebraic coefficient can then be evaluated at the specified place above $q$. Choice of a different extension to $F$ multiplies its angular eigencomponent by a root of unity.

For the integral Lie lattice at $v$, use the Weil restriction Lie lattice $\mathcal O_{F_w}$ times the good elliptic generator, as in the global norm formula. The projection to the angular nontrivial summands is an integral isomorphism at $q$ since the isogeny splitting off the diagonal has $p$-power degree. A tame eigenuniformizer exists by projecting a uniformizer onto its inertia character on the first graded quotient. The monomials $1,t,\ldots,t^{p-1}$ form an integral basis. A minimal Lie generator in the $\tau(s)$-eigenline becomes a vector of valuation $d_\tau/p$ in the split Fourier coordinate: the entries of the embedding matrix for $t^{d_\tau}$ are $t^{d_\tau}$ times roots of unity. The split primitive Fourier basis and the basis from $b$ have unit transition here. On differentials the dual lattice therefore has valuation $-d_\tau/p$ in the split coordinate. Pullback by an endomorphism is the transpose of its action on Lie, so the differential paired with this Lie line has the same eigenvalue for the endomorphism. The other base prime above $q$ belongs to the other CM orientation; it makes no additional contribution at $\tau$ in the $M$-linear determinant.

It follows that the integral order $a_\tau$ of $\omega_B$ in the local Néron differential lattice is
$$
                       a_\tau=v_q(\alpha_\tau)+d_\tau/p.
$$
With period $\alpha_\tau\Omega_A$ the fractional ideal of Definition 1 has valuation $-a_\tau$: a Néron generator is a uniformizer to the power $-a_\tau$ times the rational basis used in computing the period. The theorem of Burungale–Flach now gives
$$
 \operatorname{length}_{\mathbf Z_q}\Sha(B/K)_\tau
   =v_q\!\left(\frac{L(\bar\phi_{B,\tau},1)}
                         {\alpha_\tau\Omega_A}\right)+a_\tau
   =v_q(\Theta_\tau)+d_\tau/p.
$$
This comparison also gives the algebraicity of the individual value with the indicated old period through the coefficient $\alpha_\tau$.

Complex conjugation exchanges the distinct $M$-places $\tau$ and $c\tau$ over the single place of $H$. Restriction identifies the rational $\Sha$ on this $H$-component with the invariants in the direct sum of the two $M$-components: restriction and corestriction apply both globally and locally since the extension has degree two prime to $q$. Projection of this invariant subgroup to either of the exchanged summands is an isomorphism. This proves (1). The rational component has even length by its perfect alternating pairing under the $q$-unit polarization. The stated lower bound for $N_0$ is the true component bound of the global norm formula.

## The valuations after additive transforms

For a single marked prime the nontrivial characters all have full support, so the one-sided period identity has no missing Euler factor there. The square map is a permutation of them. The fixed reference value is nonzero and, in the chosen algebraic normalization, a $q$-unit. At the trivial character the original untwisted $L$-value is zero. Formula (1) gives pairwise distinct valuations modulo $\mathbf Z$ for all nontrivial specializations of $V$. The inverse discrete Fourier transform for $V_i$ uses weights $p^{-1}\eta(s)^{-i}$, all in $\mathbf Z_q^\times$. Consequently there is a unique term of least valuation $-D/p$. On taking a difference of distinct coefficients, the difference of the weights is also a unit at every nontrivial character, since the distinct $p$th roots have distinct reductions. No such difference can cancel the term of least valuation.

For the polynomial moment the Fourier weights, apart from the unit $1/p$, are $\sum_i f(i)x^i$ at the nontrivial roots $x^p=1$. For the binomial basis and $k\ge1$ one has
$$
  \sum_{i=0}^{p-1}\binom{i}{k}x^i
       =[T^k]\frac{1-(x(1+T))^p}{1-x(1+T)}
       =-\sum_{a=1}^k\binom pa
                 \frac{x^{k-a}}{(1-x)^{k-a+1}} .
$$
Multiplying by $(1-x)^k$ gives a polynomial of degree at most $k-1$ which at $x=1$ takes the value $-p$. The constant test contributes zero at each nontrivial character. The lower binomial tests acquire an extra factor of $1-x$ in this common denominator. Since $k<p<q$, the top binomial coefficient of $f$ is a $q$-unit. Hence the reduced numerator for $f$ is a nonzero polynomial of degree at most $k-1$. At most $k-1$ nontrivial characters lose the unit property. At every other character with $h_\tau=0$ a pole survives. At a character with nonunit weight the added integral valuation is at least one and there is no pole. All remaining valuations of nonzero summands are distinct modulo $\mathbf Z$, so the unique lowest one gives (2); among at least $N_0-k+1$ surviving distinct positive jumps the largest is at least their number. For $k=1$ the numerator is constant and nonzero at every character, giving $D_f=D$.

In particular the entire characteristic-zero first moment is nonzero even when the group-ring derivative at the augmentation is divisible by the angular prime $p$. The low-degree pole calculation uses the other prime $q$ and leaves the original $p$-adic divisibility to be controlled.
