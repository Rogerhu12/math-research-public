# R2304. Whole-movie geometric descent above .1123779035 ppb on the original marked sphere

Let $F,g_*,D_0,E$ be the R2151 position, its fixed initial metric, its initial diameter, and the all-time, all-material relative squared-length error in ppb, as in [R2300](R2300-a-whole-movie-decrease-on-the-same-marked-R2151-sphere.md). One continuous motion $Z$, spatially $C^2$, has the same two endpoints and material labels, reach $>.330655>D_0/10$, and
$
 E(Z)<2.8482766210,\qquad E(F)-E(Z)>.1123779035 .
$
Both bounds hold for the same 393 pairs of weights. The target remains .01 ppb.

For each of the 20,736 native roots write $P=F+V$ for the candidate position on a knot interval. It uses the R2300 seven-position time polynomial on the supported early intervals and the original rational-time position elsewhere, with the same frozen material corrections at knots. Let $c\ge\|dV\|_{g_F}$, $h\ge\|\nabla^2_{g_F}V\|_{g_F}$, and $k\ge\max|\kappa(F)|$ on the root. The measured relative errors of $g_F$ and $g_P$ against $g_*$ are at most $e_F=7.40085\,10^{-9}$ and $e_P$. Thus $g_P\ge(1-\eta)g_F$ for $\eta=(e_F+e_P)/(1+e_F)$. Expanding the actual Gram of $F+vV$ gives the lower bound $g_{F+vV}\ge[1-v\eta-v(1-v)c^2]g_F$. For all $0\le v\le s$, put $m_s=s(1-s)$ when $s\le1/2$ and $m_s=1/4$ otherwise. Bisect $s\in 2^{-30}\mathbb Z\cap[0,1]$ subject to
$
 k+s h<3.02424\,\max\{(1-sc)^2,1-s\eta-m_s c^2\},\quad
 sc<1,\quad s\|V\|<.001,\quad s\|dV\|_{\rm flat}<.008 .
$
The numerator follows by projecting $\nabla^2_{g_F}(F+vV)$ onto its actual unit normal. The positive metric denominator bounds every tangent direction. The rootwise native-time steps are all at least $683233653/2^{30}$. For the polynomial body add its certified first- and second-derivative remainders before the same tests. R2300's factor for the preliminary scalar, weighted support surplus, and two-sided offset argument then give the stated reach.

Take the first record with $\texttt{baseline}=1$, $\texttt{criterion}=\texttt{absolute}$ from $\texttt{signed_scale_after_physical_step}$. The material weight $s$ and final squared-scale increment $d$ interpolate linearly between knots with denominators $2^{30},2^{55}$. Both vanish at the two terminal clocks. In each interval let $a_\pm,p_\pm$ be the signed input prices and $J$ the upper bound in ppb for the squared differential of the position difference. The unscaled blend costs $(1-s)a_\pm+sp_\pm$, with the extra $s(1-s)J$ on contraction. Add the signed scale term $\pm10^9d$, test both endpoints and the interior quadratic maximum, and charge $|d|$ times the absolute residual for the product. The absolute pass gives $2.8482766209970407$. In the relative pass R2300's clip at $B=2.6171193955<E(F)$ reserves the same $E(F)-B$ on every interval. The resulting lower bound for the decrease is $0.11237790354128399$.

[Exact program](https://github.com/Rogerhu12/math-research-public/blob/9637746ffc666b7d7e4f1ca27342a45647b87e38/.github/workflows/larger-6b811939-osc-frozen-metric.yml) and [public run 49007821063, job 150739474791](https://github.com/Rogerhu12/math-research-public/actions/runs/49007821063/job/150739474791). The SHA-256 of $\texttt{rootwise-physical-393-safety.json}$ is `585f8fadbbb77a067b422e7247ffee3cca8690db2b9ac30db00b801af5fbc076`. The SHA-256 of $\texttt{whole-time-genuine-393-position-descent.json}$ is `3837d09c65c8d72de46f52d7952bdb5ee865afd4165480f93345377605b4a430`.
