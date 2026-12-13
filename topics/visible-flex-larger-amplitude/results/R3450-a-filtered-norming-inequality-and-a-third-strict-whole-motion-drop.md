# R3450. A filtered norming inequality and a third strict whole-motion drop

Keep R3438 through the unmodified 62-piece motion, then replace only the two late pieces by R3019. On the same $g_B$ the full-sphere, full-time defects in ppb satisfy
$$
 M_{62}>.78190>.7805>M_{\rm new}>.52842466.
$$
This supplies a third strict decrease after the two joint refinements, by changing the interior motion on the fine mesh. The exterior geometry is a separate check.

## Norming from four arrays

On a uniform grid of step $h$ set $Hf_j=(8f_j-f_{j-1}-f_{j+1})/6$. For any real trigonometric polynomial of degree $d$ with $dh\le B=57/40$,
$$
 .9687\|f\|_\infty\le\max_j\{|f_j|,|Hf_j|\}.
$$
Normalize a signed maximum to 1 at zero and rescale to mesh step $B$, hence spectrum in $[-1,1]$. Reflect to put the samples at $B(j-s)$ with $0\le s\le1/2$. For $s=i/384$, $0\le i\le192$, take a convex combination of the six raw and six filtered samples at $j=-2,\ldots,3$. Write $w_j$ for its expanded weights on $j=-3,\ldots,4$ and $z_j=B(j-s)$.

On $[-1,1]$ expand $\sum_j w_j(e^{iz_j\xi}-i\xi\sin z_j)$ in $e^{in\pi\xi}$. The endpoint values agree and the coefficients are absolutely summable.
$$
 c_0=\sum_j w_j\sin(z_j)/z_j,\qquad
 c_n=(-1)^n\sum_j\frac{b_j}{n\pi(z_j-n\pi)},\quad
 b_j=w_j z_j\sin z_j\quad(n\ne0)
$$
with the continuous convention at zero. Applying this series to each frequency of $f$ gives $\sum_j w_j f(z_j)=\sum_n c_n f(n\pi)$ since $f'(0)=0$. Expand one denominator term and bound the remaining sums by integrals to obtain
$$
 \sum_{|n|>N}|c_n|\le\frac{2|\sum b_j|}{\pi^2 N}
 +\frac{\sum |b_j z_j|}{\pi^3 N^2(1-5.7/(\pi(N+1)))}.
$$
At $N=28$ the [144-bit ball check](https://github.com/Rogerhu12/math-research-public/actions/runs/49141460944) proves $c_0-\sum_{n\ne0}|c_n|>.97183639$ at all 193 offsets. Take the twelve nonnegative integers per row divided by their sum. The linear program only proposes them. The nearest offset costs at most $5B/(6\cdot384)$ by Bernstein and $\sum|w_j|\le5/3$. This proves the inequality. SHA-256 of filters.json

    38bb6e4fbdb6daf3e3405f5bdcd82e04397cc7678c0e9df94b0a757d95f6ae51

## Final shoulder

Take R3438 piece 61, [part 0](https://github.com/Rogerhu12/math-research-public/actions/runs/49115856420), SURFACE_SLAB entries 7 and 11–14. Apply the inequality successively to both variables of every unit contraction of the truncated transformed difference. Radial reflection is even and longitude reflection conjugates as in R3227. The shoulder has no polar denominator. Both step products $34\pi/76,362\pi/800$ fit. All four measured maxima are below $.424875$. Include the full R3438 grid error with double filtering and the extra rounding covered by $2.779$. The extended initial defect is below $.023469$. Thus the price is bounded by
$$
 1.415\left(\frac{(.424875+2.779(.028))/.9687^2+.002}{1-.023469}+.000201\right)+.000201<.7805.
$$
Use R3438 on the disk ($<.348$) and R3446 on the other pieces, including the unchanged lower witnesses.
