# R2819. One whole-time R2151 motion passes the sparse shell systems through level 289

Use the actual dilated motion $Z=F/\sqrt{1+E_+(t)}$, initial metric $g$, and $R=.33066$ of R2811. All lower chord inequalities hold for distances $d=d_g(p,q)$ at least **.003438764, .002616714, .002376743** on the three successive native time slabs $[0,.25],[.25,.75],[.75,1]$. The same motion therefore passes every R2870 system for $3\le k\le289$, since its shortest required lower chord has material length at least $1/(k+1)-2/k^5$. All upper chords, reach and strict displacement margins are inherited from R2811.

Let $\ell\le d$ be the intrinsic distance on $Z$. Follow a unit-speed minimizing geodesic there and write $s\in[0,1]$ for normalized arclength, $w$ for its unit world tangent, and $\delta=g(v,v)-1$ for its material velocity $v$ at unit world speed. Cauchy gives $d^2\le\ell^2(1+\int\delta)$. The tangent variance obeys
$$
1-|\textstyle\int w|^2=\int_{u<v}|w(v)-w(u)|^2\,du\,dv
\le \ell^2\int_0^1 s(1-s)\kappa(s)^2/2\,ds.
$$
Indeed Cauchy bounds the squared difference by $(v-u)\int_u^v|w'|^2$, and $|w'|\le\ell\kappa$ by the normal curvature bound. Hence $1-|\Delta Z|^2/d^2\le\int[\delta+d^2s(1-s)\kappa^2/2]$.

Within $d\le H=.00375$, the required deficit $1-(L_R(d)/d)^2$ is at least $d^2 C_H$, where $C_H=1/(12R^2)-H^2/(360R^4)$ by the alternating cosine series. For each native radial interval $i$ and time bin take $p\ge E_+$, $l_i\le \lambda_{\min}(g_t-g;g)$, and unscaled absolute curvature bound $k_i$. Thus $\delta\le D_i=(p-l_i)/(1+l_i)$, $\kappa^2\le B_i=(1+p)k_i^2$. Integrate the lower singular speed of $dZ$ in the folded radial coordinate from waist to pole. This scalar is 1-Lipschitz for intrinsic arclength, including both reflections and the chart seam. With the geodesic midpoint in cell $i$, only intervals within $H/2$ of its radial interval can occur. For each such mask take $D=\max D_i,B=\max B_i$. The square root of $D/(C_H-B/12)$ suffices throughout the mask. Maximize over midpoints and time bins, replace $H$ by this smaller cutoff, and repeat five times. Larger distances hold by the preceding step, starting with R2811.

The calculation uses all 20,736 R2253 roots, 1,788 R2259 whitening cells and 3,840 R2292 continuous time bins. The radial bounds before final upward rounding are .003438763885, .002616713565, .002376742175. The executable pins every input ZIP and the input reports. [Program](https://github.com/Rogerhu12/math-research-public/blob/5f4dafe9587a2a54ad6925658231281036e7655a/.github/workflows/larger-6b811939-signed-strain-and-local-curvature-for-chord-shells.yml) · [Output](https://github.com/Rogerhu12/math-research-public/actions/runs/48991823442), SHA-256 `0f6cbb6cba85896b5c942710f328239aa9845625ab9dfbd3fdce8f86643b7bd4`.
