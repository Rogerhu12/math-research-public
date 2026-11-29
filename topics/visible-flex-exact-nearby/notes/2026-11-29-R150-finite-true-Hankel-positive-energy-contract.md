# R150 finite. Signed reflection terms for a true infinite-band reduction starting at mode 33

The [first reader](../scripts/fourfold_codazzi_finite_signed_sub97_positive_energy.py) tests $n=33,49,65,81,96,97,129,160,192$ on the actual real degree96 family. The [previous whole positive energy](../results/R150-finite-actual-signed-full-positive-high-energy.md) already covers $n\ge193$. None of its successful targets is reevaluated. The new calculation can retain the nonzero reflected Hankel terms throughout the original $4650$ cells and the true root collar. It does not assume they vanish because $n<97$.

## Correlated high matrix, including the reflected coefficients

Use the same raw sine/cosine coordinates as in the [signed positive-body contract](2026-11-29-R150-finite-unbounded-positive-signed-energy-contract.md). For $k,j\ge n$, write $l=k-j$, $h=k+j$. The repaired degree32 centre has lower-coefficient degree at most64. Since $h\ge66$, every reflected coefficient at $h$ is an increment in the true degree96 family. Let $\delta L,\delta A,\delta E,\delta D_1$ be the saved full-family error bounds for the respective local off-diagonal and two diagonal multipliers and angular drift derivative. The angularly odd coefficients obey $\ell_{-l}=-\ell_l$ and $d_{-l}=-d_l$.

In the ordinary signed generator the drift has respective sine and cosine entries $-4j(d_l+d_h)$ and $-4j(d_l-d_h)$. Consequently its two contributions to the symmetric energy derivative are
$$
 (H_d)_{uv,kj}=4l(d_l-d_h),\qquad
 (H_d)_{vv,kj}=4b(l d_l+h d_h),\qquad H_{d,uu}=0 .
$$
Because $|l|\le h$, Schur's row and column test bounds the reflected part of the first entry by $\delta D_1$. The second is the usual even compression of the derivative multiplier, with norm at most $bD_1$. Thus the whole drift costs at most $(1+b)D_1+\delta D_1$ in a raw absolute estimate even when both frequency signs interact.

For the local terms the signed diagonal contributions are exactly $-2\ell_h$ and $2bE_{vv}-2K\ell_h$, bounded as defects by $2\delta L$ and $2bE+2K_+\delta L$. Here $E$ is the full pointwise supremum of the local even diagonal multiplier. The off-diagonal local-plus-drift term costs at most
$$
 O=bL+\delta D_1+\min\{A+E+D_1,\
  4|\beta||S_0|+3D_1+\delta A+\delta E\} . \tag{1}
$$
For the second alternative, on the non-reflected convolution coefficients the true local diagonal sum is $a+e=-4\beta S$, where $S=u_{\rm bg}^2+Kv_{\rm bg}^2$ is the background quadratic scalar. For $l\ne0$, $4l d_l=\beta S_l$, while $d_0=0$. Their exact sum therefore has diagonal $-4\beta S_0$ and off-diagonal $-3\beta S_l$. The sum of the latter's absolute Fourier coefficients is at most $3D_1$. The reflected local $e-a$ contribution costs $\delta E+\delta A$, and the two remaining terms in (1) are the genuine mixed multiplier and reflected drift. These formulas follow entry by entry from the original signed definition; the interval of $a+e$ has not been obtained by subtracting independent positive upper bounds.

Let $P_0$ be the original repaired raw $L^2$ primitive product bound; let $P$ be its actual full-family counterpart. The first multiplier on the repaired input changes the angular index by at most32, so that ordered repaired primitive costs $P_0/(n-32)$. The difference of the two original ordered products costs at most
$$
 \Delta P={|\beta|\over2}
 \left[2e_1\{U+e_0+K_+(V+e_0)\}
       +(U_1+V_1)(1+K_+)e_0\right] .
$$
Here the four $U,V,U_1,V_1$ are the saved repaired-centre norms. $e_0,e_1$ are the complete degree96 family differences on the same cell. Expand the difference as $(\Delta A)I(B_0+\Delta B)+A_0 I\Delta B$ and use the ordinary nonzero-frequency primitive bound $1/4$ on both error legs. No error leg inherits the repaired lower intermediate index. The symmetric primitive loss is therefore
$P_2=2(1+b_+)\min(P,P_0/(n-32)+\Delta P)$.

## A single radial profile and simultaneous bounds

Use profiles
$$
 b(t)={Ct\over C/8+t}\,{1\over1+\lambda t},\qquad
 C\in\{1/64,1/128,1/256,1/512\},\quad\lambda\in\{0,4,16\},
 \qquad t=r-r_* .
$$
The same profile is fixed across the entire interval for each reported result. True radial cell extrema (both root endpoints) bound $b,b'$ by the displayed elementary formula in the reader. A negative lower for $b'$ is retained. On the true collar $b\le8t$. The full raw drift loss is at most $(2+8h)D_1$, even without using the small family part there. Altogether the original actual collar fees bound the nonprincipal loss by $3.3524293122$. The worst allowed $b'$ is bounded from below by
$8/[(1+4096h)^2(1+16h)]-128h$. The original principal lower then gives simultaneously $1.228 M$ and $4.08(1+Mt)$ on the complete true root collar, since $M\ge132$.

On the body let $M=4n$. For each of $(\alpha,\varepsilon)=(1,1/4),(1/4,3/2),(1,3/4)$, pay the principal $b$ off diagonal by $\alpha\eta M_j|u_j|^2+\eta M_j b^2|v_j|^2/\alpha$. Pay the remaining off-diagonal bound (1) by $\varepsilon\eta_-M\|u\|^2+O^2\|v\|^2/(\varepsilon\eta_-M)$. A simultaneous pair is
$$
 c_u=(2-\alpha-\varepsilon)\eta_--(P_2+2\delta L)/M,\qquad
 d=m_b-2K_+\delta L-b_+(2E+D_1)-P_2-O^2/(\varepsilon\eta_-M)
$$
with raw even coefficient $d+cM_j$, $c=\eta_-(2K_--b_+^2/\alpha)>0$. The whole raw alternative for $\alpha=1$ pays the reaction supremum and the complete drift/primitive losses from above. The previous contract's monotone ratio gives the global same-profile $c_v(1+M_jt)$ on every infinite ray. The reader selects an entire simultaneous pair before combining different radii. All scientific output uses exact fractions and downward-rounded lower bounds after the same immutable historical restoration. The original $j\ge97$ failed sufficient gates for the earlier four profiles remain unchanged.

The complementary forcing upper is $4(n-1)\|d\|_\infty+A+E+(1+K_+)L+P$ plus $\|\gamma_{\rm phys}\|(1+K_+)e_1$ for $n\le96$. The latter is the genuine independent mean-input rank: the degree32 centre derivative cannot reach $j\ge33$, while the family increment can reach $j\le96$. On the collar the complete actual rank fee $2.929323$ is available. It is absent only for $n\ge97$, where its output support is exhausted. This crossing is for the full actual raw source and is distinct from the sharpening of the high-to-high primitive.

## Original mixed root data below the old high split

At the outer endpoint the [actual Robin estimate](../results/R150-finite-actual-physical-Robin-and-root-signed-flux.md) uses the complete nonmean chart, so applies verbatim at any $n\ge33$; the complementary nonmean term contains all $1\le j<n$. At the root the prescribed stable Riccati coordinates remain exactly those for $j\ge97$. The additional finite modes $n\le j\le96$ retain their raw physical root-even data $g=(v_j(a))$. For homogeneous such data their contribution to the root quadratic flux is exactly zero.

For general $g$ set $\ell=89/10^7$ and $w_v(t)=\max(0,1-t/\ell)g$, $w_u=0$ on these finite modes only. This entire lift is inside the true original collar. It changes no outer state, high stable input, or mean row. By the original raw collar bounds $\|A_{LL}\|<500$, $\|A_{HL}\|<23/2$ at the original split, $\|A w\|<501\|w\|$. Thus the additional ordinary source in the projected equation for $Y-w$ is at most
$$
 \|w'-P_{\ge n}A w\|\le (\ell^{-1/2}+501\sqrt{\ell/3})\|g\|<337\,\|g\|.
$$
In reconstructing the original integrated weighted state the lift costs at most $\sqrt{c_v(1+384\ell)\ell/3}\,\|g\|$. The root/exterior receiver applies to the lifted state, with its free root trace $M^{-1/6}v(a)$ only on $j\ge97$. Independent root-even finite inputs, exterior low data, global mean and interior affine jumps are retained. A whole-profile positive result would directly eliminate this projected actual differential block in the corresponding energy argument; the remaining physical complement and its feedback are separate obligations.
