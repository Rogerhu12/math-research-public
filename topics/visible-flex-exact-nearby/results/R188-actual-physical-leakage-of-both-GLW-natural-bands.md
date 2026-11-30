# Genuine low physical leakage of the two already computed GLW natural bands

For the actual terminal Ai source, the two complete local right actions on natural inputs $1024{:}4096$ and $4097{:}2^{20}$ are bounded above by $2.001640345$ and $.617242262$, respectively. The unchanged separate infinite-natural fee $.015$ gives a total $<2.633882607$ before the finite natural rows $97{:}1023$. The proof reuses the two complete original pre-$J$ source integrals and right-action factors. It controls the actual old physical Fourier leakage from the unbounded Laurent remainder at every radial slab; no finite symbol center is used in its place.

Use the [complete physical Laurent proof](R149-supplement-signed-Laurent-terminal-column-and-physical-shift-reception.md), the [exact historical scalar weight and budget operations](../scripts/fourfold_codazzi_collar_laurent_receiver.py) and the [first natural-band implementation](../scripts/fourfold_codazzi_r150_natural_frequency_reception.py). For each of its 16 radial slabs and each of the two complete natural bands with lower endpoint $L$, let $B$ be the original pre-$J$ source bound W.full_cost. It bounds the normalized map to the entire physical $H^{-5/3}$ space. Every one of the $257$ signed finite Laurent lags has old physical $|k|=|\epsilon j+h|\ge896$, since $|\epsilon|=1$, $|h|\le128$ and $j\ge1024$. The remainder has no such support restriction.

## Separate control of every physical output below 896

In original subband $i=[l_i,u_i]$, let $e_i$ be its maximum directed terminal-Ai symbol error for the two signs. Its coefficients are bounded by $e_i e^{-|k-\epsilon j|/128}$. The full physical weighting multiplier of GLW is
$$
 (4j)^{1/6}(1+16j^2)^{2/3}(1+16k^2)^{-5/6}.
$$
The zero output is projected by the actual scalar source. Define $S=\sum_{1\le |k|\le895} e^{|k|/64}(1+16k^2)^{-5/3}$. The squared Hilbert--Schmidt norm of the complete low physical remainder is at most
$$
 X^2=2S\sum_i e_i^2\sum_{j=l_i}^{u_i}(4j)^{1/3}(1+16j^2)^{4/3} e^{-j/64}.
$$
This uses the same two input signs as the original receiver. The removed angular phase on each input has modulus one on the true real slice and preserves this bound. At fixed radial point, suppressing physical output rows is an orthogonal projection before $J$ and before the negative flow.

In the original implementation, $t\in\{1/8,1/4,1/2,3/4\}$ and the slab majorant $B$ contains $\min_t(N_t+F_t)$ in addition to its $257$ nonnegative core-lag bounds. Here $N_t$ is the diagonal strip contribution and $F_t$ is the aggregated square root of the near-zero Hilbert--Schmidt sum. They are directed scalar majorants chosen by that implementation. Since $\coth(1/256)>256$, on each subband
$$
 N_t\ge 256e_i(4l_i)^{-1/6}t^{-5/3}.
$$
Consequently $X\le a_t N_t$, with
$$
 a_t=\frac{t^{5/3}}{256}\sqrt{2S Z_L},\qquad
 Z_L=\sum_{j\ge L}(4j)^{2/3}(1+16j^2)^{4/3} e^{-j/64}.
$$
Indeed $(4l_i)^{1/3}\le(4j)^{1/3}$, and the different subbands are disjoint. The logarithmic derivative of the increasing prefactor in $Z_L$ is at most $10/(3j)$, so with $d=1/64-10/(3L)>0$ the first term times $(1+d)/d$ bounds the full infinite sum.

The actual $F_t^2$ bound is at least the sum, over $i$, of
$$
 2e_i^2\,64(1+(4l_i)^{-2})^{4/3}
 \sum_{j=l_i}^{u_i}j^3 e^{-(1-t)j/64}\,\{2\,4^{-10/3}(10/7)\}.
$$
Both of the original scalar bounds for its geometric sum enclose the displayed positive sum. The squared low-weight expression above is bounded term by term by this scalar times $w e^{-tL/64}$, with $w=S/[2\,4^{-10/3}(10/7)]$. This comparison uses the numerical positive majorants themselves. It remains valid if some of the low output entries belong to the other region of the original diagonal/near-zero split. Thus $X\le f_t F_t$ with $f_t=\sqrt{w e^{-tL/64}}$. Combining the two independent inequalities gives
$$
 X\le \frac{a_t f_t}{a_t+f_t}\,(N_t+F_t).
$$
Since this holds for each of the four $t$, the maximum of their four coefficients times $B$ bounds the entire low physical part, regardless of which $t$ produced the old minimum. In particular the unbounded Laurent remainder is fully retained.

The [integer scalar checker](../scripts/fourfold_codazzi_glw_low_physical_leak.py) bounds the 895 positive output magnitudes, their negative copies and the complete input tail by directed fixed-point integer arithmetic with scale $2^{128}$. It gives $S<.021347536$ and $w<.759072$. The independent upward calculation gives the following strict upper bounds for $a_t f_t/(a_t+f_t)$.

| Natural $L$ | $1/8$ | $1/4$ | $1/2$ | $3/4$ |
|---|---:|---:|---:|---:|
| 1024 | .064191 | .080612 | .015649 | .002157 |
| 4097 | 2.775e-11 | 8.808e-11 | 2.79e-10 | 3.105e-11 |

## Actual right action including both original input windows

The high physical projection of the entire source is bounded by $B$ by contraction. Apply [R182](R182-high-physical-scalar-negative-turning-receiver.md) to that projection, then [R187](R187-unrestricted-pre-J-negative-physical-receiver.md) to the above low part. This gives each slab the total negative physical WPL fee $(4.028027+8.553825\,r_L)B$, with $r_{1024}=.080612$ and $r_{4097}=2.79\,10^{-10}$. The two estimates act on the two actual physical projections of the same scalar source before the full ordered $J$, propagation and final waist read. The free even mean evolves under that flow; independent mean forcing remains separate.

The [complete successful original natural receiver](../notes/2026-11-29-R150-ASQ28-complete-actual-reception-and-false-gate.md), run 46269908633/1, job 141368259393, has whole actual SHA256 5ac93d5d0b4c808f586cae098b48ad8eff9e3a1cb56c44ce4e50dbb574d009ff. It contains the genuine pre-$J$ integrals $<.85397203137024$ and $<.42812090371085$ and the upper right fees $34.1896886074491,12.3478272048024$ at scalar gain $80.58$. For each respective band the actual right factor is $10.611\sqrt{t_m^2+t_h^2}$ times its slab integral and scalar gain. Both $t_m,t_h$, including their distinct original input windows and denominator weights, stay in that same formula. Its outward old right endpoint divided by $80.58$, multiplied by the new corresponding scalar gain, yields the opening two bounds. No already completed GLW target or phase matrix is recalculated.

The genuine finite natural row account can be added after its own full receipt. As a sufficient scalar threshold, if the entire R177 finite row computed with $15.50$ is $<5.19356$, replacing the pre-$J$ gain by the unrestricted $8.553825$ and keeping both original high bands and the $.015$ tail gives total $<5.5$. In this comparison the cap on the natural-low joint term is also available from $2.936765$ times the new source gain. Every independent positive, nonlocal, endpoint, mean and matched high Schur obligation retains its original definition.
