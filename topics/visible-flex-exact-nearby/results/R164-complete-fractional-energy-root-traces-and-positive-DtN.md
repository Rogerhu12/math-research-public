# All-frequency energy root traces and coercivity on the complete fractional root space

2026-11-30, Astra-exact-e4c2051d-20261130. At the actual selected regular positive problem let $E$ be the signed charged energy from [R156](R156-positive-root-mean-charge-and-whole-source-dual.md). Let $F$ be the raw ordinary source norm on the first $h=8.99\,10^{-6}$ units of the actual positive collar. The original true root $a$, ordinary $dr$ and the moving physical angular frequencies $M=4j$ are used. No jump is placed in this collar. For every original graph solution, with arbitrary root, outer and selected-height values, one has
$$
 \|u(a)\|_{H^{1/6}}\le498 E+.088F,\qquad
 \|v_\perp(a)\|_{H^{-1/6}}\le253 E+.0029 F.                    \tag{1}
$$
The full $j\ge97$ portions alone have constants $(168,.087)$ and $(171,.00158)$ respectively. No boundary condition on the high root is used to get (1). These are estimates on the complete original graphs with a genuine fractional gain on the odd root and a genuine finite trace cost on its dual even port. They apply also to original smooth approximations and their energy completion.

For the homogeneous original selected root graph $\mathcal D:v_\perp(a)\mapsto-u(a)$ the actual [strong realization](R150-finite-actual-two-full-root-Cauchy-charts-and-signed-positive-response.md) is a bounded isomorphism $L^2\to H^{1/3}$. On that same graph the new estimates imply
$$
 \|\mathcal D c\|_{H^{1/6}}\le (2\cdot498^2/.999)\|c\|_{H^{-1/6}},
 \qquad
 \langle\mathcal D c,c\rangle\ge
       \frac{.999}{2\cdot253^2}\|c\|_{H^{-1/6}}^2.              \tag{2}
$$
In particular its unique bounded extension $H^{-1/6}\to H^{1/6}$ is onto, is coercive on every frequency with a lower $>7.8\,10^{-6}$, and has inverse norm $<128160$. The sine/cosine pairing uses the original same-frequency real isometry. This result at fractional energy regularity is for the entire root, in addition to the separate fixed-high-stable finite square.

## Exact charged collar and dyadic transport

The [original full collar](../notes/2026-11-29-R150-finite-signed-matrix-and-infinite-physical-Schur-contract.md) and R156 yield for $t=r-a\in[0,h]$
$$
 e(t)^2\ge\sum_{j\ge1}\{.2075 M|u_j|^2+(2.04+45.5 Mt)|v_j|^2\}
                  +27|z|^2,\qquad E^2\ge\int_0^h e^2.
 \tag{3}
$$
In R156 reserve half the indicated original nonmean diagonal before paying its mean border using the other half, bounded below by $.83I$. Its independent scalar then has lower $62.40-5.363^2/.83>27$. The whole $[0,h]$ is contained in every admitted true collar. The actual first radial derivative of $K$ is $<60.466$ in physical $dr$, $K(0)=0$, $\eta<1.254$. Thus $\eta K<77t$. The scalar drift $d$ has physical frequencies $|m|\le768$ and $\|(d)_\phi\|_{A^0}<.083969$. The latter is the original bound $|\beta|(\|U\|_{A^0}^2+K\|V\|_{A^0}^2)$ for the derivative of the zero-mean angular primitive. Reaction and ordered primitive together cost $1.592128$ on the raw state, the separate rank costs $2.929323$ on the mean. The true native [collar certificate](R133-supplement-actual-full-real-delta96-root-collar-certificate.md) supplies all these coefficients.

Take $n=388\,2^k$, $k\ge0$. In absolute physical Fourier frequency use a multiplier $P_n$ equal to one on $[n,2n]$, zero outside $[15n/16,33n/16]$, and affine on the two transitions. Write $\delta=\min(h,n^{-2/3})$. For each component $y_n=P_n x_i$ the commuted true equation takes the form
$$
 y_n'=d\partial_\phi y_n+P_n A_{\mathrm{princip},i}x
       +[P_n,d]\partial_\phi x_i+P_n(Bx)_i+P_n f_i.
$$
Here $B$ is the local/primitive and mean-rank remainder as seen at nonzero frequencies. Its norm on these rows is bounded by $B_0 e$ with $B_0=1.592128/\sqrt{.83}+2.929323/\sqrt{27}<2.312$. A scalar mean overwrite outside the observed frequencies vanishes under $P_n$. All angular frequencies of $x$ are retained. In physical signed Fourier coordinates, a nonzero commutator contribution has input $|m|\le33n/16+768$. Its factor $|m||P_n(m+l)-P_n(m)|$ is bounded by $(33n/16+768)(16/n)|l|\le65|l|$. The input also satisfies $|m|\in[15n/16-768,33n/16+768]$. Young convolution bounds the commutator by $65(.083969)\|\widetilde P_n x_i\|$, where $\widetilde P_n$ denotes this enlarged input support. For $|m|<1536$ there are at most three such bands, since $n\le(16/15)(1536+768)<4\cdot 776$. For $|m|\ge1536$ their upper/lower ratio in $n$ is at most $(33/15)(|m|+768)/(|m|-768)\le6.6<8$. Thus the enlarged supports have multiplicity at most three; the $P_n$ supports have multiplicity two. In integrating the norm of $y_n$ backward to zero, scalar drift itself loses only $D=\exp(.083969 h/2)$ by integration by parts of $\Re\langle y_n,d\partial_\phi y_n\rangle$. This is valid using a regularized norm at zeros. It avoids a factor $n$ on the leading transport.

Put $b_u=.2075(15/16)$ and $b_v=45.5(15/16)$. Select an at-most-average point of $\|P_nu\|^2$ in $[0,\delta]$ and of $\|P_nv\|^2$ in $[\delta/2,\delta]$. Denote the two original integrals of the right side of (3) restricted to the $P_n$ support and the relevant component by $E_{u,n}^2,E_{v,n}^2$, over the entire collar. The $u$ average, in units $n^{1/6}$, costs at most
$$
 A_u E_{u,n},\quad
 A_u=\max(388^{-1/3}/\sqrt h,1)/\sqrt{b_u}<103.68 .
$$
For its principal derivative use $77(33/16)nt\|P_nv\|$ and
$\int_0^\delta t^2/(2.04+b_vnt)\,dt\le\delta^2/(2b_v n)$. Thus it costs at most $P_u E_{v,n}$ with $P_u=77(33/16)/\sqrt{2b_v}<17.20$, since $n^{2/3}\delta\le1$. The even average, in units $n^{-1/6}$, costs
$$
 A_v E_{v,n},\quad
 A_v=\max\left\{\sqrt{\frac{2\,388^{-1/3}}{h(2.04+b_v388h/2)}},
                  \sqrt{\frac4{b_v}}\right\}<120.11 .
$$
Indeed the first expression decreases in $n$ when $\delta=h$, and the second bounds the branch $\delta=n^{-2/3}$. Its principal derivative uses $1.254(33/16)n\|P_nu\|$, at cost $P_v E_{u,n}$ with $P_v=2.587/\sqrt{b_u}<5.87$ since $n^{1/3}\sqrt\delta\le1$.

For the remaining terms time integration costs at most $a_u=h^{1/4}$ in $n^{1/6}$ units and $a_v=388^{-1/6}\sqrt h$ in $n^{-1/6}$ units. Each expression bounds the corresponding $n^{\pm1/6}\sqrt\delta$ on both branches. The two positive squares in (3) share the same total energy and the supports have multiplicity two. Consequently the combined average and principal after summing squared band observations cost $\sqrt{2(A_i^2+P_i^2)}E$. The commutator and remainder add at most
$$
 a_i\big\{\sqrt3\,65(.083969)/\sqrt{.83}+\sqrt2 B_0\big\}E .
$$
All source terms together add $\sqrt2\,a_i F$. Multiply each final bound by $D$; for $u$ also multiply by $1.123$ since $\langle M\rangle^{1/6}/n^{1/6}<1.123$ on $[n,2n]$. For $v$, $\langle M\rangle^{-1/6}\le n^{-1/6}$. Assign every boundary Fourier frequency to just one of the half-open target bands when summing. Substitution gives the stated high constants. Finite-band integration and monotone summation prove the result for original graph solutions without any uniform angular truncation of the differential equation.

## Remaining modes and full boundary graph

For $1\le j\le96$ the original complete raw observed generator has norm $<501$ on all angular inputs, including the mean and high inputs, by [the low root Cauchy port exchange](R150-finite-actual-entire-root-collar-inverse-and-low-Cauchy-port-exchange.md). For the weighted odd average over $[0,h]$, $(1+M^2)^{1/6}/M$ decreases for $M\ge4$, so (3) gives cost $17^{1/12}/\sqrt{.83h}$. The even average has cost $17^{-1/12}/\sqrt{2.04h}$. Their full projected derivative integrals cost respectively $\langle384\rangle^{1/6}\sqrt h(501E/\sqrt{.83}+F)$ and $17^{-1/12}\sqrt h(501E/\sqrt{.83}+F)$. Low and high outputs are orthogonal. Combining their separate complete estimates in Euclidean norm gives (1). A completed finite tent receipt can replace the low constants whenever it is smaller.

On the homogeneous selected strong root graph R156 gives
$$
 .999E^2+\tfrac12|z(a)|^2\le2\langle\mathcal D c,c\rangle .
$$
Here $c$ is the entire prescribed even nonmean root. The exact R156 outer Robin and scalar rows are imposed and the actual far height is selected on the physical cut of this same solution. Using (1) and the true angular duality gives both assertions of (2) directly. Continuity extends the map by density of the strong root data; the coercive bounded bilinear form on real $H^{-1/6}$ is onto its Hilbert dual by Lax–Milgram, without a symmetry assumption. Numerically $2(253)^2/.999<128160$ and $.999/[2(253)^2]>7.8\,10^{-6}$.

For completeness the extension is realized by energy Cauchy sequences of these actual solutions. The signed estimate bounds the energy of a difference by $2(498)\|\Delta c\|_{H^{-1/6}}/.999$. R156's full positive lower makes the ordinary state Cauchy in $L^2_{r,\phi}$; its radial equation passes distributionally and its finite radial observations converge in $H^1$ locally and at the true root. Formula (1) and the root charge give convergence of both fractional traces and the separate mean. ROOTCHARTS.(3) shows the same even cut is Cauchy in raw $L^2$, hence the true linear selected height converges by FHC.1. At the regular outer endpoint the original normalized Robin estimate before discarding its strictly negative square is $\operatorname{flux}(R)\le -c_R\|y(R)\|^2+C_R\|f_B\|^2$ with $c_R>0$ and all constants fixed for this member; the independent scalar is its actual bounded row on $y(R)$ and $f_B$. Inserting that estimate into the same energy identity proves $y(R)$ is Cauchy as well, since the root pair and cut height differences tend to zero. Both physical outer rows therefore pass to the limit. This completion adds energy-regular data; at every original $L^2$ root input it agrees with the original strong problem by its bounded trace estimate and uniqueness. No jump, waist Schur or homogeneous unforced nonlinear surface is concluded.
