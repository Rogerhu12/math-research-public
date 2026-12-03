# The two original Euler factors of the fixed residue array and its full ordinary divisibility grid

Use the definitions and normalization of [R68](R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md). In particular $P_m,Q_m$ are in the common formal and étale frames there, and $f_d=\partial\log R_d$ in the individual untwisted model. Let $p=\pi\bar\pi$ be a sufficiently large split prime in the embedding at $\bar\pi$, $\epsilon=\chi_d(p)$, $\iota^*\omega=\Omega\,d\log(1+T)$. The identities below are for a single original row and hold for either sign; the combined R68 trace uses each common row divided by $d$ as specified in R46. Put $\delta_d=\mathrm{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$.

For $k\ge1,l\ge0$, let
$$
 P_{d,p}(k,l)=\lim_{m\to\infty}(\epsilon/\pi)^m
       \sum_{v\in(\mathbf Z/p^m)^\times} v^k
                 \int_{\mathbf Z_p^\times}x^l\,d\mu_{d,v,m}(x).
 \tag{1}
$$
Here $\mu_{d,v,m}$ is the actual R46 bounded measure with Amice transform $f_d([v]Q_m+[\pi^{-m}]\iota(T))$. Integral representatives can be chosen arbitrarily in each term: the ambiguity tends uniformly to zero. The weighted measures give one bounded two-variable measure on $\mathbf Z_p^\times\times\mathbf Z_p$ via their étale cylinders. Indeed summing the Amice transforms over a fiber of $[\pi]$ gives $\epsilon\pi$ times its parent, and $\epsilon/\pi$ cancels this factor. This proves existence of (1), including all choices of the representatives. Its normalization omits the formal tame sum $p-1$ of R46, a unit.

Let $W_m^\vee$ be the exact original Cartier-dual étale frame defined by $e_{p^m}(\iota(\zeta_{p^m}-1),W_m^\vee)=\zeta_{p^m}$. There is a fixed $\lambda_p\in\mathbf Z_p^\times$ for the chosen pair of bases such that
$$
 \boxed{\qquad P_{d,p}(k,l)=(-\lambda_p)^{-k}\Omega^{k+l}
 \left(1-\epsilon\,\bar\pi^l/\pi^{k+1}\right)
 \left(1-\epsilon\,\bar\pi^k/\pi^{l+1}\right) S_{k,l,d}.\qquad}       \tag{2}
$$
Both Euler factors are units for $k,l>0$. When $k>0,l=0$, the first factor is $1-\epsilon/\pi^{k+1}$; for the distinguished tame character $(p-1)\mid k$ it too is a unit, since $\pi\bmod\bar\pi=a_p(E_1)\ne\epsilon$ at all sufficiently large split primes, by Hasse and rational full $2$-torsion as in R40. The second factor is still a unit. Formula (2) is an integral biweight interpolation on the original Katz/Robert measure; the fixed residue theorem constructs its characteristic-zero coefficients. It supplies no independent nonvanishing estimate for the resulting special values.

### Frame and the formal omission

$[p]W_{m+1}^\vee=W_m^\vee$ follows from compatibility of the Weil pairing, the same $[p]$ compatibility of the formal Igusa basis, and nondegeneracy on the opposite line. Write $Q_m=[c_m]W_m^\vee$. On the étale line $[\bar\pi]$ acts by the scalar $\pi$ in the selected $\bar\pi$-adic coordinate: the embeddings of the two Gaussian factors are conjugate. Thus $[\pi]W_{m+1}^\vee=[\pi^{-1}]W_m^\vee$ when the bracket on the right denotes the rational $p$-adic scalar. As $[\pi]Q_{m+1}=Q_m$, $c_{m+1}\equiv\pi c_m\bmod p^m$. The compatible units $\pi^{-m}c_m$ specify $\lambda_p$. R49 (1),(4) gives, uniformly for unit integer representatives $v$,
$$
     V_m(vQ_m)=p^m U(vQ_m)
            \equiv-\lambda_p\pi^m\Omega^{-1}v \pmod {p^m}.           \tag{3}
$$

For clarity put
$$
 M(k,l)=\lim_m(\epsilon/\pi)^m
       \sum_v v^k\int_{\mathbf Z_p}x^l\,d\mu_{d,v,m}(x).
$$
This limit exists by the same two-variable measure argument. Differentiating the Amice transform gives
$$
 M(k,l)=\Omega^l\lim_m(\epsilon/\pi^{l+1})^m
                        \sum_v v^k \partial^l f_d(vQ_m).             \tag{4}
$$
To omit $p\mathbf Z_p$ average the integrand's Fourier transform over all the translated $p$-th roots. Its $l$th moment on that part is
$$
 (\pi^{-m}\Omega)^l\frac1p\sum_{B\in E[\bar\pi]}
          \partial^l f_d(vQ_m+[\pi^{-m}]B)
  =(\pi^{-m}\Omega)^l\,\epsilon\,\bar\pi^l/\pi\,
                      \partial^l f_d([\bar\pi]vQ_m).
$$
The equality follows by differentiating the actual $[\bar\pi]$ norm identity: the undepleted kernel-sum multiplier for $\partial^l f_d$ is $\epsilon\bar\pi^{l+1}$. The kernel permutation by $[\pi^{-m}]$ does not change that sum. In the outer weighted trace $[\bar\pi]vQ_m=[\pi v]Q_m$. Changing from $v$ to a representative of $\pi v$ multiplies the limiting weight by $\pi^{-k}$, with an error $O(p^m)$ uniformly. Therefore
$$
               P_{d,p}(k,l)=(1-\epsilon\bar\pi^l/\pi^{k+1})M(k,l).
                                                                    \tag{5}
$$
For $l=0$ this is the omitted *mass*, with the same change of the étale argument; it has not been treated as the unweighted single-prime Euler factor at an unrelated character.

### Exact-depth splitting of the full étale kernel

Use the subsequence of R68 so $\pi^m\to1$, $\epsilon^m=1$, and all tame marks are fixed by $[\pi^m]$. For $k>0$, decompose the nonzero kernel sum in R68 (10) by exact orders $p^{m-j}$, $0\le j<m$. On that stratum $V_m=p^j V_{m-j}$. The sums of $V_{m-j}^k\partial^l f_d$ on the primitive stratum are integral, uniformly in the depth. Hence the tail at $j\ge J$ is in $p^{Jk}$, with no multiplicity loss. At fixed $j$ put $s=m-j$. By (3)–(4) its primitive sum, without $p^{jk}$, tends along the chosen subsequence to
$$
  (-\lambda_p)^k\Omega^{-k-l}M(k,l)
                          (\epsilon \pi^{k+l+1})^{-j}.
$$
This follows since the error in (3) tends uniformly to zero at fixed $k$ and the prefactor before taking the limit is $(\epsilon\pi^{k+l+1})^s$. The geometric ratio after restoring $p^{jk}$ is $\epsilon\bar\pi^k/\pi^{l+1}$, of valuation $k>0$. Summing and combining with (5) proves (2). This argument makes no division by the possibly exceptional first factor for other finite tame characters when $l=0$.

### The full original grid

If $k\ge1,l\ge0$ are each multiples of $(p-1)p^{h-1}$ (zero is allowed only for $l$), then
$$
                    v_{\bar\pi}(S_{k,l,d})\ \ge\ (2+\delta_d)h.      \tag{6}
$$
In particular simultaneous infinitude of the two usual primary groups forces $p^{4h}$ at *each entry* for both curves. The evenness of a positive $\delta_d$ here is the previously verified $p$-parity statement for these rank-two curves. This bound also holds on the other split sign progressions, row by row.

Here are details tracing the integral augmentation input into (1). [R40 (3)](../../Astra-2Sha-a091f83b-20261203/results/R40-the-ordinary-whole-curve-robert-character-and-its-etale-isogeny-eigencondition.md) proves $\operatorname{loc}_{\bar\pi} Z_d^R\in(X,Y)^{2+\delta_d}H^1_{\mathrm{Iw,loc}}$ for the full integral two-variable class, using the augmented square localization matrix. For any class in this local module the formal primitive Mellin readout of R46 is integral after unramified restriction; its principal $Y$ action is multiplication by the Mellin group parameter, as shown there by the actual inverse Tate twist. At each finite opposite principal level, sum its conjugates with the weight $v^k$, including the unnormalized opposite tame orbit prescribed in R46, restrict to an unramified splitting field, and apply the formal primitive readout at $(1+p)^l-1$. On the original class the resulting arithmetic value modulo any required precision is $(p-1)$ times (1) in the limit, by the R46 rectangular formula with the original factors $(\epsilon/\pi)^m$. The extra $p-1$ arises from the formal tame orbit on the distinguished tame branch. Changing from the original $d$-dependent generator to the common one translates the two group variables and multiplies by a unit, as computed in R46; this preserves augmentation powers and (6).

More explicitly, work modulo any $p^N$ with $m>N$, choosing $m$ deeper if necessary. Since $k,l$ are multiples of $p-1$, their powers on units factor through the two principal coordinates modulo $p^N$, with trivial residual tame factors *after* the R46 untwisting and invariant derivative. In the opposite group algebra the weighted orbit array for $v^k$ is an eigenvector for the principal group scalar $1+p$, with eigenvalue $(1+p)^{-k}$ when the group shifts a term from $v$ to $(1+p)v$. Any representative change modulo $p^m$ is invisible. Accordingly an $X$ factor multiplies its readout by $(1+p)^{-k}-1$. In the formal variable the integral primitive Mellin readout makes a $Y$ factor multiply it by $(1+p)^l-1$. These claims follow respectively by reindexing the finite sum and by the twisted pushforward $x\mapsto(1+p)x$ of R46. In particular neither procedure divides by a wild orbit length. The finite weighted sum and formal readout are integral on every preimage class, and restriction followed by selecting a completion is integral. For $l>0$ both factors are in $p^h$, and applying each monomial of total degree $2+\delta_d$ to its preimage proves $P_{d,p}(k,l)\in p^{(2+\delta_d)h}$ by taking $N\ge(2+\delta_d)h$. If $l=0$ the formal readout is its primitive mass; every monomial containing $Y$ gives exactly zero, while each $X$ still supplies $p^h$. Formula (5) and the unit check following (2) retain the genuine omitted Euler factor on this axis. All remaining factors in (2), including $\lambda_p$ and $\Omega$, are units. This proves (6).

For completeness the $k=0$ column of the fixed array has different behavior and is excluded from the geometric sum argument. R68 (10) with $k=0$ is simply the whole étale norm minus the origin:
$$
 \sum_{0\ne W\in E[\pi^m]}\partial^l f_d(W)
       =\big(\epsilon^m\pi^{m(l+1)}-1\big)\partial^l f_d(O).
$$
Along the defining subsequence the limit is zero, so $S_{0,l,d}=0$ for every $l\ge0$. At $k=l=0$ the original primitive measure also has zero total mass by $I^2$, but no nonzero multiple of this zero column is used to compute formal-axis values: when $k=0$ the depth ratio is a unit and the depth-series proof no longer converges. In particular (6) concerns the actual positive étale weights, including the stated $l=0$ axis. It leaves the horizontal nonvanishing at the original center open.
