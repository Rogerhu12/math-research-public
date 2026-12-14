# R3537. A joint coefficient bound for the reduced-degree test

In the notation of R3517 replace the sum multiplying $4Bh\sin(dh)$ by
$$
 L_{n,d}=
 \left(\frac12\sum_{j=d+1}^n(j-d)^2
 \frac{\binom{2n}{n+j}}{\binom{2n}n}\right)^{1/2}.
$$
On the actual R3469 bridge this improves the full interval upper bound to $.550$ ppb. It leaves the positions unchanged.

**Joint estimate.** Use the polynomials $Q_m(i)$ of R3517. Their generating product there gives orthogonality also for distinct $m$. The square matrix
$$
 U_{mi}=2^{-n}Q_m(i)\sqrt{\binom{2n}i/\binom{2n}m}
$$
therefore has orthonormal rows. Let $c_j$ be the complex Fourier coefficients of $f$. Apply $U$ to the vector supported on even indices with entries
$$
 x_{2k}=(-1)^kb_k\binom nk/\sqrt{\binom{2n}{2k}}.
$$
Its image has entry $2^n c_j/\sqrt{\binom{2n}{n+j}}$ at $m=n+j$. Parseval in this finite orthogonal basis and R3517's central binomial identity give
$$
 \sum_{j=-n}^n\frac{|c_j|^2}{\binom{2n}{n+j}}
 =4^{-n}\sum_k b_k^2\binom nk^2/\binom{2n}{2k}
 \le\frac{B^2}{\binom{2n}n}.
$$
The two strictly positive and strictly negative frequency sums are equal. Thus Cauchy–Schwarz gives $\sum_{j>d}(j-d)|c_j|\le BL_{n,d}$. Apply the aliasing proof of R3517 unchanged. For matrices use the same scalar contraction. If $d=n$ the tail is zero.

**Thresholds.** For $n=32$, $h=\pi/160$ take $d=21$ or $24$. Bounding successive binomial ratios by $r=(31-d)/(34+d)$ and using $\sum_{k\ge1}k^2 r^{k-1}=(1+r)/(1-r)^3$ gives
$$
 L_{32,d}^2\le\frac{\binom{64}{31-d}(1+r)}{2\binom{64}{32}(1-r)^3}.
$$
For $d=21$ this gives $L_{32,21}<.000300$. With $\sin(21h)<.401,\cos(21h)>.9161$ by Taylor, R3469's $B<400$ and $A=.5$ yield
$$
 \frac{.5+4(400)(.019635)(.401)(.000300)}{.9161}<.550.
$$
For $d=24$ one obtains $L_{32,24}<.0000168$. Since $\sin(24h)<.454$ and $\cos(24h)>.891$, the same $.5$ sampled bound implies a full bound below $.565$ whenever $B\le5600$. Alternatively $d=23$ gives $L_{32,23}<.000047$ with $\sin(23h)<.437$ and $\cos(23h)>.8997$. Thus for $B\le2800$ the sampled bounds $.4$ and $.625$ give respective full bounds below $.450$ and $.700$.
