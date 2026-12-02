# R236. A closed angular development of the positive-curvature annulus with two physical boundary shapes

**Proved.** The prescribed marked metric $g_*$ of R212 restricts on $a=9/500\le r\le b=1283/5000$ to $g=E(r)dr^2+r^2d\theta^2$, for the same thirteen signed windows and $E=1+w^2$. The finite surface constructed below is a single-valued $C^2$ embedded annulus, and every material angular circle closes exactly. For the 392-cell radial, 256-point angular representation, everywhere
$$
 |\Delta g_{rr}|/E<1.091306\,10^{-7},\qquad
 |\Delta g_{r\theta}|/(r\sqrt E)<5.456530\,10^{-8},\qquad
 \Delta g_{\theta\theta}=0 .
$$
In particular the relative operator norm is less than $1.636960\,10^{-7}$. Both boundary circles still require a common Cartesian two-jet with their adjoining pieces to give a closed surface.

## Exact finite height and new rim

The design replaces fourteen of the c434b384/3fc5c41a raw vertical Fourier words, at raw frequencies $2,4,\ldots,28$. Their explicit binary64 replacements are stored in the design source. The other raw words are retained; the new raw SHA is 5b2249d6. Its source shoulder/cap keys denote its ancestry. Its speed, arclength, normalized Frenet data, shape integration and vertical Euclidean frame are evaluated for this new curve. Neither the R226 interior nor the R225 shoulder is identified with these data.

For its independent boundary-domain calculation, $P=\Gamma'\cdot\Gamma'$, $H=|\Gamma'\times\Gamma''|^2$ and $\mu=\langle\sqrt P\rangle$, with bilinear continuation of the real dot products. Write $p=P/R^2-1$. Direct rational Laurent arithmetic gives $\eta=\|p\|_{W_0}<10^{-4}$. The exact mean of $R(1+p/2-p^2/8+p^3/16)$ encloses $\mu$ within $R\eta^4/(1-\eta)$. At both boundaries of $|\operatorname{Im}\psi|\le .11$ apply the R223 half-mesh derivative argument to this new interval and the new Laurent polynomials. The 8192-angle calculation and the minimum principle give $\Re P,\Re H>0$ and
$$
 \Re(E(R)\mu^2H-P^3)>5.1225856\,10^{-7}.
$$
The R208 negative-binormal normalization is regular. The new bounds there are $|b_{\rm shape}|<2.246500$, $|v_{\rm shape}|<777.210$ and $\|c\|_{W_{.11}}<1.000014265$. This certifies the boundary. Its numerical interior Cauchy transport supplies a finite Dirichlet trace.

The inner datum uses the fully free R229 degree-ten axis with the four rational Taylor parameters in the design, $\lambda=.8383592234524315\ldots$ and an independently specified vertical translation. R229's complete Cartesian recursion gives the altered inner-disk macro and marked bounds; the marked bound is less than $5.216037\,10^{-12}$. The physical-radius derivatives, including the slopes at both ends of the annulus, are outputs of the annular calculation.

Put $x=\log r,\ z=z_0+r^2 f$, $q=rww'/E$, and
$$
 U=2f+f_x,\quad A=f_{xx}+3f_x+2f-qU,\quad B=f_{\theta\theta}+U/E,\quad C=f_{x\theta}+f_\theta,
 \quad D=1-r^2(U^2/E+f_\theta^2).
$$
The original Darboux residual is $F=AB-C^2-qD/r^2$. The source uses Newton iteration on this original equation at the inner/outer Dirichlet heights. Radial differentiation uses five nonuniform points and angular differentiation is fourth order. Every internal macro endpoint is a knot. To define the spatial trial, take the retained even cosine Fourier coefficients of the real nodal height $f$, with half the Nyquist coefficient at each of its two signed frequencies. At each radial knot the seven-point interpolation rule in the source determines the three rounded physical-radius derivatives. Interpret all these nodal words as exact. Use the exact rational macro knots and endpoints and the actual dyadic values at all other knots. The unique septic joining the four common jets on each cell defines a $C^3$ height in physical radius and a finite, exactly even and $\pi$-periodic angular series. The proofs below use this height, independently of any Newton tolerance.

## Angular closure and curvature transport

Let $h=g-dz\otimes dz$, $L=\sqrt{r^2-z_\theta^2}$, $u=-z_rz_\theta/L$, $v=-r\sqrt{ED}/L<0$. Write $T=(\cos\gamma,\sin\gamma)$ and let $J$ be counterclockwise rotation by $\pi/2$. For the formal horizontal derivatives $Y_\theta=LT$, $Y_r=uT+vJT$, equality of mixed derivatives yields
$$
 \Omega=(u_\theta-L_r)/v,\qquad H=(v_\theta+u\Omega)/L .
$$
The angular connection and its curvature are
$$
 \Omega=\frac{1+r^2U f_{\theta\theta}/(1-r^2f_\theta^2)}{\sqrt{ED}},\qquad
 \Omega_r-H_\theta=\frac{rF}{\sqrt{E}D^{3/2}}=:d .
$$
Indeed the graph of $z$ in $(M,h)\times\mathbb R$ has metric $g$, vertical normal component $\sqrt D$ and second form $\nabla_g^2z/\sqrt D$. The Gauss equation, with product ambient sectional curvature $K_h\det h/\det g$, gives $K_h=-F/(ED^2)$. Cartan's equation for the oriented coframe $(u\,dr+L\,d\theta,v\,dr)$ yields $\Omega_r-H_\theta=-K_h\sqrt{\det h}$. This also follows by direct differentiation of the displayed $u,v,L$.

Set $\sigma=\langle\Omega\rangle-1$ and
$$
 \gamma=\pi/2+\theta+\int_0^\theta(\Omega-\langle\Omega\rangle)\,ds .
$$
For fixed $r$, $T(\theta+\pi)=-T(\theta)$ and $L(\theta+\pi)=L(\theta)$. Hence $\int LT=0$ around the circle. Set $Y(a,0)=(a,0)$ and $Y_r(r,0)=uT+vJT$ there. Integrating $Y_\theta=LT$ in the angle now defines a single-valued $Y$. Its second radial derivative involves at most the third radial derivative of the height since $\Omega$ uses $z_r,z_\theta,z_{\theta\theta}$. Thus $X=(Y,z)$ is $C^2$ across all radial knots.

Write $I(r,\theta)=\int_0^\theta(d-\langle d\rangle)\,ds$ and $e=Y_r-uT-vJT$. At $\theta=0$, $H=0$ by parity and $e=0$ by construction. With $\gamma_\theta=\Omega-\sigma,\gamma_r=H+I$, mixed differentiation gives
$$
 e_\theta=-v\sigma T+(LI+u\sigma)JT,\qquad \sigma'=\langle d\rangle .
$$
Periodicity and vanishing at both $0$ and $2\pi$ give $|e|\le\pi\sup|e_\theta|$. The angular Gram is exactly $r^2$. The other errors are $Le\cdot T$ and $2(uT+vJT)\cdot e+|e|^2$. Since $u^2+v^2=E-z_r^2$, their normalized upper bounds are $|e|/\sqrt E$ and $2|e|/\sqrt E+|e|^2/E$.

## Directed whole-cell calculation

Use $p=rww'$, $A_0=r^2 f_{rr}+4r f_r+2f$, $T_0=f_\theta$, $V=f_{\theta\theta}$, $U=2f+rf_r$, $C=(f+rf_r)_\theta$. Multiplication of the original equation gives the exact signed polynomial
$$
 N=E r^2F=E r^2(A_0V-C^2)+r^2A_0U+pr^2(T_0^2-UV)-p .
$$
The two $qU^2$ contributions cancel. On each cell use the actual active radial metric polynomials and all signed angular frequencies. The degree-$n$ radial power coefficients $a_j$ of each harmonic yield Bernstein coefficients $\beta_i=\sum_{j\le i}{i\choose j}a_j/{n\choose j}$. Convexity bounds the whole-cell angular Wiener norm by the largest absolute bilateral angular sum of any Bernstein row. Denote these bounds for $N$, its zero angular mode and its mean-free primitive by $B,B_0,B_{-1}$. The last weights the nonzero harmonic $k$ by $1/|k|$. The Fourier series is even; its primitive consists of sines and vanishes at the reference angle. The same Bernstein rule bounds each of $U,T_0,V$.

Let $l,h$ be the cell radii and $E_l,E_h$ its directed metric enclosure. Set $s=h^2\|T_0\|^2$ and $S=s+h^2\|U\|^2/E_l<1$. In the Wiener algebra, $\|D^{-3/2}-1\|\le(1-S)^{-3/2}-1=:\delta$. With $c_l=1/(hE_h^{3/2}),c_h=1/(lE_l^{3/2})$ one obtains
$$
 \|I\|_\infty\le c_h(B_{-1}+\delta B/2),\qquad
 |\sigma|_{\rm cell}\le|\sigma(l)|+(h-l)c_h(B_0+\delta B).
$$
The nonzero frequencies are even. At the far end, add $(c_l+c_h)\int_l^h N_0(r)\,dr/2$ to the incoming signed spin enclosure and add symmetric error $(h-l)[(c_h-c_l)B_0/2+c_h\delta B]$. The integral is exact in radial power coefficients. Initially compute $\sigma(a)+1$ as the mean of
$$
 E^{-1/2}(1-u_0)^{-1/2}\big(1+g_0/(1-s_0)\big),\quad
 u_0=a^2(U^2/E+T_0^2),\quad s_0=a^2T_0^2,\quad g_0=a^2 UV .
$$
Keep both the binomial and geometric powers through degree four, multiply before taking the mean, and use the tails $\|u_0\|^5/(1-\|u_0\|)$ and $\|s_0\|^5/(1-\|s_0\|)$ with the norms of their full factors. Finally $|v|\le\sqrt{E_h}/\sqrt{1-s}$, $|u|\le h^2\|U\|\|T_0\|/\sqrt{1-s}$ and $L\le h$ yield the announced full Gram bounds.

For injectivity, let $e_r,e_\theta$ be the ideal radial and angular unit vectors. The bound on the norm of the mean-free primitive of $\Omega$ is
$$
 \left[(1-S)^{-1/2}-1+(1-S)^{-1/2}h^2\|U\|\|V\|/(1-s)\right]/(2\sqrt{E_l}).
$$
This bounds $|\gamma-\pi/2-\theta|$. Adding $1-\sqrt{1-s}$ gives a bound $v_0$ on $|Y_\theta/r-e_\theta|$. The ideal-ray radial derivative is $\sqrt{E-z_r^2}$ in the radial direction. Its integrated departure from unit radial speed divided by $l$, plus $\pi v_0$, bounds $|Y/r-e_r|$ by $u_0^*$. Therefore $\det(Y/r,Y_\theta/r)\ge1-u_0^*-v_0-u_0^*v_0$ and $u_0^*<1$ implies winding one. Also $\det(Y_r,Y_\theta)/r\ge\sqrt{1-s}(\sqrt{E_l(1-S)}-|e|)$. The checker gives $\det(Y/r,Y_\theta/r)>.9867241$ and $\det(Y_r,Y_\theta)/r>.9986387$. Each horizontal angular circle is star-shaped and its radial position increases strictly with the material radius at fixed projected angle. This proves embedding.

## Executed values and reconstruction

For the 392-cell representation, the complete directed bounds are $\|F\|_\infty<3.441996\,10^{-5}$, $|\sigma|<6.596821\,10^{-9}$, $\|I\|_\infty<4.721393\,10^{-8}$, $|e|<5.466795\,10^{-8}$ and $S<.006491978$. The largest radial and mixed Gram upper bounds occur in original cell 368 (indices begin at zero). The relative horizontal position and unit tangent departures are below $.010264279$ and $.002980942$. These are whole-cell enclosures. The actual new 144-mode vertical frame and the numerical annular root previously gave sampled full slope gaps $8.970\,10^{-8}$ and $1.429\,10^{-7}$ at the inner and outer ends. The latter two values describe a numerical port test and do not certify Cartesian matching to additional annuli.

The exact geometry is member `annulus/geometry-001.json` in artifact 15604015282's `checkpoint-columns.tgz`, SHA `80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30`. Starting from the original raw `ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3`, run `keep_dirichlet_design.py --raw ORIGINAL --out WORK`. It regenerates the new raw `5b2249d6fbf1766905a940050af3993e78781f698698145f59b673695d192afa`, the free inner-axis packet `26fb79ad888f76b6afd9db4f44369edc7417a824b9e787ff9e63d8110face6da`, and the 392-level options `27a55bf7cf57039c12dc24555e13e0e0eb0d9ad53ebc4def245ca2d89be62965`. Run `keep_updated_dirichlet_rim.py --raw NEWRAW --out DOMAIN` to reproduce the new .11-strip domain `1d06f64eba998bfd08dc93c6f52462fd663ff84bee24cf4d98b0faa00e30668f`.

Run `node keep_original_dirichlet.mjs NEWRAW ANN C3 AXIS OPTIONS FIELD` using the public `parameters/null-original-returns/keep/annulus-final.json` SHA `acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5` and the R231 output `547de1aabaf8c332e9d3fb306a989948924135254bda860f63773b01b049dc99`. The input interface checks the latter original packet; the new raw integration explicitly sets `rebuildSpeed=true` and evaluates the new multiplier from the new rim. This uses 144 positive even shape modes, 2048 angular grid points and a maximum radial RK4 step .00012 to radius .2566. In the annular solve the input base radial count 384 produces 392 actual cells and the angular count is 256. The gauge is $z_0=1.2312483980491513$. The regenerated complete numerical FIELD SHA is `a32758ca50586dfaec7395f63b37c0c31475e87307546fd739ec0f780560dbb7`.

Set the import paths to the topic's `scripts`, `scripts/resume_980f70e5`, and `scripts/resume_a1252693/geometry` and use single-threaded OpenBLAS. Run `keep_dirichlet_closed_gram.py --geometry GEOMETRY --raw NEWRAW --field FIELD --jet-out JET --out GRAM` followed by `keep_dirichlet_star_bounds.py --jet JET --gram GRAM --raw NEWRAW --geometry GEOMETRY --out STAR`. The original execution used Node 24.22.3, Python 3.12.16, NumPy 2.3.5 and the R226 GMP integer product. The exact jet package SHA is `12b904a4e0a9b8643739651c0998ac7d110e286c1b0c8c21c0729f014bd5fc2b`. The complete directed Gram receipt is `b0063a4cf95c52a9ccdfed6861516b6670c1e564696b07f24d5b910cb8dc2e14`. The five new source filenames above belong under `scripts/resume_980f70e5/`; the generated large inputs and receipts are reproducible and not repository payloads.

**Source synchronization.** The five original calculation sources and all small design parameters exist in the persistent workspace. The execution host disconnected again on 2026-12-02 at 21:06 UTC. This first publication preserves the complete 392-cell proof and executed values; the original source files will be synchronized verbatim when the host is available. The 775-cell finite array has separate numerical results, and its full directed proof is outside this result.

