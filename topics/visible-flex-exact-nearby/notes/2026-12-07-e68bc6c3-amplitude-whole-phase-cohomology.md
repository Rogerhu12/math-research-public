# The complete angular cohomological change on the locked high block

Let $a$ be the actual [R524 round-trip multiplier](../results/R524-the-same-direction-first-born-coefficient-on-the-complete-locked-negative-band.md), $R$ translation by $2\pi\alpha$ in the normalized label, $\alpha=(-1114+3\sqrt3)/1693$, and $f=a-\bar a$. The real zero-mean solution of $g-g\circ R=f$ satisfies
$$
 \|g-g_3\|_\infty<1502.163,\quad \|g'-g_3'\|_\infty<45538857,
 \quad \|g''-g_3''\|_\infty<2.397\cdot10^{12}.
$$
Here $g_3$ is the prescribed odd three-mode gauge of R524. At cutoff $J=262144$, the actual self-adjoint generator on the positive high block has norm below $.005732$ in either homogeneous half-order space. Its full exponential changes the true normalized same-direction first-order row to the scalar diagonal phase with error below $.003840$ after both outer halfweights. At $J=32768,49152,65536$ the corresponding errors are below $.212832,.093388,.052645$.

## Both Fourier bounds on the same residual

Write $r=a-a_3$. Its real supremum is bounded by $\delta=.058405$ and its supremum on $|\Im u|\le b=.00075$ is bounded by $M=10^{19}$ by [R535](../results/R535-the-analytic-physical-directional-phase-and-its-complete-hankel-tail.md). Put $K_0=65500$, $W_n=1+e^{2b(|n|-K_0)}$ and $K=120000$. Parseval on the real and both displaced circles gives
$$
 \sum_n W_n|r_n|^2\le\delta^2+2M^2e^{-2bK_0}.
$$
For $s=0,1,2$ and the nonzero indices $|n|\le K$, Cauchy–Schwarz bounds the absolute sum of the $s$-th derivative of the residual gauge by the square root of this quantity times
$$
 \left(\sum_{1\le |n|\le K}
 \frac{|n|^{2s}}{W_n |1-e^{2\pi in\alpha}|^2}\right)^{1/2}.
$$
The three sums after square roots are below $25559.494$, $774849439$, $4.0770\cdot10^{13}$. The integer source encloses $\sqrt3$ at 192 fractional bits. For $d\le\operatorname{dist}(n\alpha,\mathbb Z)$ it applies $2\sin(\pi d)\ge2[\pi d-(\pi d)^3/6]$ using outward values of $\pi$ from Machin's formula. To enclose $1/W_n$ it uses $(1-2b)^k\le e^{-2bk}\le(1+2b)^{-k}$ on either side of $K_0$. For $|n|>K$ use $|r_n|\le M e^{-b|n|}$ and the R509 arithmetic $|1-e^{2\pi in\alpha}|\ge4(.09615)/|n|$. The remaining geometric majorant uses successive ratio at most $(1+1/(K+1))^{s+1}/(1+b)$. The complete Fourier series is analytic on every smaller strip. The real derivative prices above include this entire tail. [Integer reciprocal sums and conjugation price](2026-12-07-e68bc6c3-amplitude-whole-phase-cohomology.mjs) · [Directed receipt](2026-12-07-e68bc6c3-amplitude-whole-phase-cohomology-receipt.json)

## Removing the actual multiplier with its exponential

Compress to the positive space $j\ge J$, with projection $P$ and $D_j=j$. Write $T_h=PM_hP$, $A_h=D^{-1/2}T_hD^{-1/2}$, $G=A_g$, $F=A_f$, $G'=RGR^{-1}=G-F$. Constants and multipliers use the same angular variable. Give a remainder the norm $\|B\|_\#=\|D^{1/2}BD^{1/2}\|$. Both $G$ and $G'$ have norm at most $\mu=\|g\|_\infty/J$ on either half-order space; this follows from $\|T_gD^{-1}\|,\|D^{-1}T_g\|\le\mu$. Here R524 gives $\|g_3\|_\infty<.210252$, $\|g_3'\|_\infty<.590474$, $\|a_3-\bar a\|_\infty<.086471$. The three-mode residual uses the actual mean, so $\|f\|_\infty<.144876$, while $|\bar a|=2\pi |b_{\rm phase}|<4.415$.

For $E(t)=e^{-itG}e^{itG'}$, one has $E'(t)=-i e^{-itG}Fe^{itG'}$. Consequently $e^{-iG}(I+iF)e^{iG'}=E(1)-E'(1)$. Integrating $tE''(t)$ gives
$$
 \|e^{-iG}(I+iF)e^{iG'}-I\|_\#
 \le \mu\,\|f\|_\infty e^{2\mu}.
$$
Indeed the middle factor in $E''$ is $GF-FG'$ up to sign, with two-weight norm at most $2\mu\|f\|_\infty$. For the constant part,
$$
 \|e^{-iG}D^{-1}e^{iG'}-D^{-1}\|_\#
 \le e^{2\mu}\left(\frac{\|g'\|_\infty}{J^2}
                          +\frac{\|f\|_\infty}{J}\right).
$$
Differentiate the exponential product with $D^{-1}$ in the middle. After multiplication by both halfweights the commutator $[G,D^{-1}]$ is $[T_g,D^{-1}]=D^{-1}[D,T_g]D^{-1}$; the latter differentiated multiplier costs $\|g'\|_\infty$. The other term $D^{-1}F$ costs $\|f\|_\infty/J$. This cancellation keeps the actual difference $G-G'$ in the numerator.

Combining these estimates, the conjugate of $I+(I+iA_a)R$ by $e^{iG}$ differs from $I+e^{i\bar a D^{-1}}R$ by at most
$$
 e^{2\mu}\left[\mu\|f\|_\infty+
  |\bar a|\left(\|g'\|_\infty/J^2+\|f\|_\infty/J\right)\right]
    +\frac{\bar a^2}{2J}
$$
in $\|\cdot\|_\#$. The last term is the complete diagonal exponential remainder on real modes. The estimate uses all harmonics of $a$ and $g$. It applies to the given high block of the normalized first-order row. Conjugation can be extended by the identity on its complement, in which case all low-to-high and high-to-low blocks remain in the Schur problem; either half-space exponential and inverse have norm bounded by $e^\mu$. The earlier row normalizations, reflected waves, and repeated scattering in the full central return keep their own prices.
