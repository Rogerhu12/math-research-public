# Private primitive reduction at the residue level inside one prescribed rational congruence class and multiplicative independence of its actual division phase

Let $P,Q\in A(\mathbf Q)$ be independent original rational points on $A:y^2=x^3+225$, and let $K=\mathbf Q(\sqrt{-3})$. At a good finite place $v$ use the nonnegative intersection depth $\ell_v$ with $(O)$ and absolute local weight $n_v$. Call $v\nmid p$ primitive for $(\pi,W)$ if the exact annihilator ideal of the reduction of $W$ is $(\pi)$, where $(\pi)$ is a degree-one prime above $p$. All primes below are sufficiently large and split in $K$.

For **every** integer $b\ge0$ the following statements hold, with absolute implied constraints on $k$ depending only on $A,P,Q$.

* On relative density one of the $p$, one can choose $1\le k\ll\sqrt p(\log p)^2$ and $W=P+[p^b k]Q$, so that
$$
 \sum_{\substack{v\ {\rm primitive\ for}\ (\pi,W)\\
                           [\pi]\widetilde Q\ne O}}
                       n_v\ell_v([\pi]W)
                  \ \ge\ (1-O(1/\log p))p\hat h_{(O)}(W).            \tag{1}
$$
* For all $p$ one can require simultaneously $[\pi]\widetilde Q\ne O$ and $[\bar\pi]\widetilde Q\ne O$ in (1), using $1\le k\ll p/\log p$. Thus the indicated places actually avoid both one-sided reduction divisors of the fixed $Q$ at the first residue level.
* In both cases one may take $k$ in $[J,2J]$ for any $J$ above a sufficiently large constant times the corresponding bound. The count of usable $k$ in that interval is $\gg J$, uniformly in $b$. In particular the congruence class $P\bmod p^b A(\mathbf Q)$ is prescribed before the choice.

The fixed-field [average gcd theorem](2026-12-13-an-unconditional-average-gcd-bound-for-cm-prime-multiples-of-independent-original-points-and-additive-height-for-their-joint-projective-readings.md) alone compares full depths at $P,Q$. Here the allowed replacement in one specified congruence class yields actual separation **of prime supports**.

## Which primes can interfere

Discard a fixed finite set of rational primes containing the old bad primes, small primes, and all reductions of $P$ or $Q$ to $O$ on a good model after fixed base change. At these places make $W$ sufficiently close to $P$ by restricting $k$ to multiples of one fixed integer $M$. Such an $M$ exists because fixed integer multiples of $Q$ approach $O$ at every one of these finitely many places. On each good model choose the disk of $P$ so its intersection depth with $O$ is constant. For $p$ outside the set the multiplier $\pi$ is a formal unit there and acts by a permutation on the finite prime-to-$p$ reduction group when $p$ is sufficiently large. Thus the total discarded-place contribution for $[\pi]W$ is bounded independently of $p,b,k$.

Outside that set, a place where $[\pi]\widetilde Q=O$ has exact annihilator $(\pi)$ for $\widetilde Q$. It must be over a rational split prime $l$. At an inert prime the residue Frobenius over $\mathbf F_l$ fixes the rational point and conjugates the two CM actions; then both $[\pi]\widetilde Q$ and $[\bar\pi]\widetilde Q$ would be zero. At a split place its residue group over $\mathbf F_l$ contains an element of order $p$, so $l\ge(\sqrt p-1)^2$ by Hasse. The same facts hold for $\bar\pi$ and for $P$. The two places above $p$ themselves introduce no nonzero reduced $p$-torsion: the fixed rational three-torsion and Hasse exclude $p\mid\#A(\mathbf F_p)$. The local contribution of $[\pi]W$ at these places is bounded by the contribution of $W$ plus $O(\log p)$, since otherwise $W$ would have to reduce to a nonzero $p$-torsion point; on the formal group the valuation shift is at most one.

For the first assertion we need only the places where both $[\pi]P$ and $[\pi]Q$ are formal. By the average gcd theorem their number is $O(\sqrt p\log p)$ on relative density one: each costs $\gg\log p$. At every such place use the isometric formal logarithm (the residue characteristic is large), and put $u=\log_A([\pi]P)$, $v_0=\log_A([\pi]Q)$. Both are nonzero. If $\operatorname{ord}(u)<\operatorname{ord}(v_0)$, its depth in $[\pi]W$ equals that of $[\pi]P$ for every $k$. Otherwise at most one residue class of the integer $k\bmod l$ can make $u+p^bk v_0$ vanish to order greater than $\operatorname{ord}(v_0)$. Delete that class when it exists. At any remaining $k$ the depth there is at most the original depth of $[\pi]P$. At places where $[\pi]Q$ is formal and $[\pi]P$ is not, the moving $[\pi]W$ never reduces to $O$.

For the second assertion take all places of the two one-sided divisors of $Q$. Their total number is $O(p/\log p)$ unconditionally: for either side their local heights sum to at most $p\hat h_{(O)}(Q)+O(1)$ and each costs $\gg\log p$. When $b\ge1$, $[\pi p^b]Q$ is formal at every one of them, so the same one-residue argument, using its actual formal logarithm, bounds the resulting depth by that of $[\pi]P$. If $b=0$, apply the preceding argument on the $\pi$ side. At a place on the other side $[\pi]\widetilde Q$ has exact additive order $p$. Hence at most one class $k\bmod p$ can make $[\pi]W$ reduce to $O$ there; delete this class entirely. All residue exclusions, now including the ones modulo $p$, have modulus $\gg p$.

For $J\le k\le2J$, a single excluded class costs $O(1+J/p)$ integers. In each assertion the total cost is less than half the number of multiples of $M$ in the interval once $p$ and the fixed constant in the lower bound for $J$ are sufficiently large. The sum of local depths at the interfering places for any surviving $k$ is at most the full finite-place height of $[\pi]P$, hence $O(p)$, independently of $b,J$.

## Relative size of the remaining primitive divisor

The complex contribution can also be controlled on all but $O(\sqrt{\log p})$ choices in the interval. Under each complex embedding, if $[\pi]W_k$ and $[\pi]W_{k'}$ are both within $e^{-u}$ of $O$, their difference is $[\pi p^b(k-k')]Q$. Its complex distance from $O$ has negative logarithm at most $C(1+p^{2b+1}|k-k'|^2)$ by the fixed-field height of its $x$-coordinate, as in the packing proof of the average gcd theorem. Take $u=p^{2b+1}J^2/\log p$. The close indices are separated by $\gg J/\sqrt{\log p}$. Only finitely many embeddings occur and their union costs $O(\sqrt{\log p})$ choices. For every other choice the archimedean height contribution is $O(p^{2b+1}J^2/\log p)$, which is $O(p\hat h_{(O)}(W)/\log p)$ by positive definiteness of the height form on $P,Q$.

At all remaining places where $W$ already reduces to $O$, the finite-place depth of $[\pi]W$ equals that of $W$ away from $p$. Their sum is at most $\hat h_{(O)}(W)+O(1)$ by the lower bounds on the archimedean Green functions. The study-place estimate, the $O(p)$ at the excluded divisors, and the fixed-place constants may all be subtracted from $p\hat h_{(O)}(W)$. Since $\hat h_{(O)}(W)\gg (p^bJ)^2$, the resulting lower bound is (1) in either case. Every counted place has a nonzero reduction of $W$ killed by $\pi$, which is equivalent to the claimed exact annihilator.

## Application to the division-function phase

Let $\Psi_\pi$ and $\Psi_{\bar\pi}$ be the standard odd-degree CM division functions in the original equation with divisors $[\pi]^*(O)-p(O)$ and $[\bar\pi]^*(O)-p(O)$, and with their usual leading coefficients $\pi,\bar\pi$ in the formal parameter. For a rational point $S$ put $B_\pi(S)=\Psi_\pi(S)/\Psi_{\bar\pi}(S)$. At a good exterior place of residue characteristic prime to $p$ where $S$ reduces to a nonidentity point, the division function has strictly positive valuation precisely at the corresponding nontrivial kernel and its depth there equals $\ell_v([\pi]S)$ in local log units. Indeed the isogeny is étale there, the distinct pole/zero sections are integral, and the normalized leading coefficient is a unit. The two primitive geometric supports at the same point are disjoint because $(\pi,\bar\pi)=1$. Where $S$ is formal the pole terms cancel in the ratio and their leading coefficients are units.

Consequently the second choice of $W$ supplies exterior positive valuations of $B_\pi(W)$, of the full size in (1), where $B_\pi(Q)$ is a unit. Conjugation supplies the opposite valuations as $W,Q$ are rational. In particular, for all integers $j,k'$,
$$
 h\big(B_\pi(W)^j B_\pi(Q)^{k'}\big)
                   \ge |j|\,(1-O(1/\log p))p\hat h_{(O)}(W).         \tag{2}
$$
For all sufficiently large $p$, $B_\pi(Q)$ itself has a nonempty exterior divisor. Otherwise $[\pi]Q$ would be integral away from a fixed finite set: a nonzero exterior pole of its $x$-coordinate must be a primitive $\pi$-reduction or a place where $Q$ already reduces to $O$, and the two study places have no nontrivial reduced $p$-torsion. Siegel's theorem on integral points excludes infinitely many such $[\pi]Q$, which are distinct since $Q$ is nontorsion. A primitive exterior place survives in the phase by the disjointness just proved. Thus $B_\pi(W)$ and $B_\pi(Q)$ are multiplicatively independent modulo roots of unity. Formula (2) also measures the cost after multiplying by any integral power of the reference phase.

The residue separation concerns a specified congruence class of a rational point and a fixed independent reference. Even the private exterior places in (1) could split in a prescribed higher CM division field. Their existence alone does not settle the separate Frobenius condition for the unshifted Heegner numerator or its usual primary.
