# R4615 — Private split places recover every coefficient of a finite Hecke polynomial on one native prime index

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-private-split-places-recover-every-coefficient-of-a-finite-hecke-polynomial-on-one-native-prime-index.md)。以下保留全部证明正文。

# Private split places recover every coefficient of a finite Hecke polynomial on one native prime index

Fix one of $q=19,37$ and the actual mixed product $V_q(m)$ of the [full marked construction](../notes/2026-12-14-a-common-norm-one-fermat-product-with-trivial-tame-residues-on-an-entire-interval-of-split-and-inert-primes.md), with all base depths fixed. At index $1$ its largest quaternion norm is $Q$, occurring with coefficient $+1$. Every other norm $Q_i$ is a proper divisor of $Q$. In particular $Q$ contains $q^2$ and is odd and $1\bmod3$. Fix a finite set $S$ of good split primes $r\nmid Q$ and their old cubic rotations $\kappa_r$. Fix $K_r\ge0$ and put
$$
 \mathcal I=\prod_{r\in S}\{0,\ldots,K_r\},\quad
 R_j=\prod_{r\in S}r^{j_r},\quad h_t(c)=\left|\sum_{v=0}^t c^v\right|^2 .
$$
Here $h_{-t}=0$ for $t>0$. Thus $h=(1,1,0,1,1,0,\ldots)$ for nontrivial cubic $c$; for $c=1$ it is $(t+1)^2$. Take $D$ supported on the good marked primes and large enough to include the required $11$ witness precision.

**Proved.** For almost every prime index $m\in[Y,2Y]$ in the [prescribed CM ray with $a_m(f_0)=1\bmod D$](../notes/2026-12-14-prime-hecke-indices-preserving-the-actual-fermat-readings-with-simple-denominator-primes-in-prescribed-cubic-classes.md), the following holds simultaneously for every $k\in\mathcal I$. There are $\gg_{Q,D,S,K}Y/\log^2Y$ primes $\ell$ with $QR_km/2<\ell< QR_km$ and an orientation $\lambda\mid\ell$ for which
$$
       v_\lambda V_q(R_jm)=144\prod_{r\in S} h_{j_r-k_r}(\kappa_r)
                        \qquad (j\in\mathcal I).                         \tag{1}
$$
The exceptional count is $O_{A,Q,D,S,K}(Y/\log^A Y)$ for every fixed $A$. All parameters are fixed before the limit. Each row uses an **actual place of the number field**, and it evaluates every column with its original integral weights. Thus the integral matrix of these places on the genuine $144$th roots is unipotent triangular under any linear extension of the componentwise order. The roots are defined up to $\mu_6$, which has zero valuation. Its inverse is integral. The certificate is simultaneous for all coefficient choices in this entire box, including combinations with small or vanishing leading coefficients.

The two curves $q=19,37$ can use the same prime $m$. Choose the places in (1) for each curve to have trivial cubic rotation on the other. The two old cubic extensions of $K$ ramify separately, and conjugation acts by inversion on both. Thus the maximal abelian subfield of their joint extension over $\mathbf Q$ remains $K$. The prime counts with the extra old prescription have the same local compatibility. The other curve has valuation zero at every such place by its exact trivial-rotation cancellation, also after every index shift. Taking the union of the two finite exceptional sets gives a single block diagonal certificate for the full pair of Hecke boxes.

At a marked study place the column with index $j$ carries the exact foreign multiplier $a_m(f_0)\prod_r a_{r^{j_r}}(f_0)$, with the same native coordinate, stabilization and precision as in the cited construction. In particular any integral Hecke combination whose value at the true eigenvalues is one has nonzero exterior valuation in at least one of these rows and retains the genuine original marked reading through the prescribed finite precision. The prime index $m$ remains common to every column, both old marks and all places.

## Forcing a nonmaximal shell to be visible

Fix $k$. Seek prime pairs
$$
                \ell+12b=QR_km,\qquad QR_km/2<\ell< QR_km,                \tag{2}
$$
with nontrivial cubic rotations for both $\ell$ and $b$. Impose the old orientation at $q$ as in the private-prime calculation. For all sufficiently large $Y$ the square $\ell^2$ exceeds the norm of every shell $Q_iR_jm$. Also $\ell\nmid Q_iR_jm$, after omitting equal or fixed primes. Consequently a term of nonzero $\lambda$-valuation must have one coordinate of norm $u\ell$ and the other of norm
$$
         B_{i,j,u}=Q_iR_jm-u\ell,\qquad
         1\le u\le\left\lceil2Q_iR_j/(QR_k)\right\rceil.               \tag{3}
$$
Allow $Q_i=Q$. For each triple $(i,j,u)$ in this finite list for which $Q_iR_j\ne u QR_k$, select a different inert rational prime $s>3$ coprime to
$$
  6DQ\prod_{r\in S}r\;\cdot u Q_i R_j\;\cdot (Q_iR_j-uQR_k).
$$
Take $Y$ so large that $m$ is coprime to all of them. In counting (2), impose at this $s$
$$
    u\ell=Q_iR_jm\bmod s,\qquad u\ell\ne Q_iR_jm\bmod s^2.             \tag{4}
$$
The residue for $\ell$ is a unit, and $(QR_km-\ell)/12$ is also a unit modulo $s$ by the excluded difference. There are $s-1$ allowed lifts modulo $s^2$. The other coordinate in (3) now has odd valuation exactly one at an inert prime. Hence it cannot be the norm of an Eisenstein integer. All these restrictions are compatible by CRT and require no alteration to the prescribed ray at $m$. Negative or zero values in (3) introduce no additional terms.

For clarity put $L=\prod s^2$ for the fixed row. Separate the finitely many invertible classes of $m\bmod L$. For each such class choose any permissible lift for $\ell\bmod L$ and adjoin $\mu_L$ to $H_q/\mathbf Q$ in the Frobenius constraint on $\ell$. Its maximal abelian subextension is $K(\mu_L)$, since the $s$ avoid the old ramification and the cubic subgroup is inverted by conjugation. Put $b$ in the nontrivial three-cycle of $H_q$, with abelian condition $b=1\bmod3$. Extra fixed disjoint old cubic conditions, such as trivial rotation at the other Fermat curve for $\ell$, can likewise be included. At the primes of $L$ the simultaneous unit check is (4). At $2,3$ and the old conductor the original prime-pair argument is unchanged. Away from the fixed data the lower local factor is at least $1-1/(v-1)^2$ at each rational prime $v>3$, and improves when $v$ divides the target.

Apply [D. M. Kane, *An asymptotic for the number of solutions to linear equations in prime numbers from specified Chebotarev classes* (2013), Theorem 2, two-prime conclusion](https://cseweb.ucsd.edu/~dakane/chebGold.pdf), with coefficients $1,12$. For example on $Y\le m\le1.1Y$ use upper cutoffs $0.8QR_kY$ and $0.6QR_kY$ for both variables. The bound on $b$ is automatic in the difference and the permitted real interval for $\ell$ has length $0.2QR_kY$. The cutoffs give identical finite factors. The exceptional count in the theorem is on all integer targets; passage to $QR_km$ and to the marked ray of prime $m$ only discards candidates. There are finitely many residue classes, $k$ and subintervals. Their exceptional sets can be discarded together and the resulting $\gg Y/\log^2Y$ prime pairs for each $k$ are genuine. If desired, summing over all $s-1$ lifts at each $s$ shows the loss at that local congruence, relative to unrestricted prime pairs for the same $m$, is comparable to $1/s$, with the exact elementary factor obtained by deleting the two forbidden prime-zero classes. No uniform error in a growing collection of fields is used.

## The surviving old color

The equality $Q_iR_j=u QR_k$ implies $Q_i=Q$ since $Q/Q_i$ divides $Q$ and is coprime to every $r\in S$. Then $j\ge k$ componentwise and $u=R_j/R_k$. For such a $j$ the only surviving coordinate norms involving $\ell$ are
$$
                 \{R_{j-k}\ell,\quad 12R_{j-k}b\}.                     \tag{5}
$$
At the base $j=k$ the two unscaled possibilities for the other coordinate are $2\sqrt{-3}\,\tau$ and $2\sqrt{-3}\,\bar\tau$, $N\tau=b$. For a fixed oriented coordinate $\pi\mid\ell$, the two colors have nontrivial ratio $\kappa_\tau$ and nontrivial product $\kappa_\pi^{-1}$. Exactly one is nontrivial. Its two independent unit orbits and its four swaps and simultaneous conjugates give $\pm144$ in the original normalization. This is precisely the single-orbit calculation of the cited paper, with $QR_k$ in place of $Q$. All these coordinates pass the old bi-unit cuts: the primes in $S$ avoid $Q$, and $\ell,b$ avoid $6Q R_j$.

At a prime $r$ appearing with exponent $t=j_r-k_r$, the two norms in (5) have the same $r$-adic exponent $t$. Choose the allocations of $\pi_r$ between $0$ and $t$ independently in the two coordinates. The complete complex cubic weight acquires $\kappa_r^{v-w}$, and its conjugate acquires the reciprocal. Their sums both equal the real integer $h_t(\kappa_r)$. Allocations do not change the $\lambda$-valuation of the angle, the unit coefficient at three, or any old mask. Common multiplication by $\bar\pi_r^t$ leaves the kernel slope unchanged. This calculation factors at all $r\in S$. Choosing $\lambda$ or its conjugate to make the base value $+144$ proves (1). At each $k$ one can choose distinct places even where intervals overlap by discarding the finitely many earlier choices.

For example, for a single auxiliary $r$ and nontrivial rotation, if $\sum_{j=0}^K c_jA_j(T_r)$ is any rational filter, its exact divided valuation at the $k$th place is $\sum_{j\ge k}c_jh_{j-k}$. The inverse convolution has generating series $(1-Z^3)/(1+Z)$, with coefficient magnitudes at most two. Impose the two [exterior-place deletion conditions](../notes/2026-12-14-hecke-contractions-at-unshifted-indices-remove-the-actual-exterior-valuations-and-converge-to-the-original-fermat-eigenspace.md), namely $\sum_{j\equiv0\bmod3}c_j=\sum_{j\equiv1\bmod3}c_j=0$. These sums involve the coefficients of the filter. The quantities measured at the private places are instead $w_k=\sum_{j\ge k}c_j h_{j-k}$. If $\sum c_j a_{r^j}=1$, then $\max_{k\ge2}r^k|\sum_{j\ge k}c_jh_{j-k}|\gg r$, with an absolute constant. Indeed $c_0$ and $c_1$ are the negatives of the sums of the later coefficients in their respective residue classes. The bound $|a_{r^j}|\le(j+1)r^{j/2}$ gives $\max_{j\ge2}r^j|c_j|\gg r$, and the inverse convolution transfers this bound. Thus the true tests detect an interior coefficient with sizable weight even when a leading coefficient has been made very small. Their Chebotarev densities still depend on the finite selection of inert primes in (4), so this estimate does not assert uniform total height for growing filter degree or give a bound on the original usual primary part.
