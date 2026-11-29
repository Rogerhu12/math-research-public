# R150. Compact Hilbert response of the actual selected tail through graph order 2204

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** On the original closed SHL.1 domain, the derivative of the same nonlinear selected tail is compact from physical $L^2$ into the common $E_{2204}^+$ graph. It varies continuously in this full operator norm for the relative $L^2$ topology of the base. The relative first-order remainder at order 2204 is uniform there. Two finite physical observations give an explicit codimension bound. They observe the propagated seed and separated slope; an input Fourier cutoff is a different operation.

Use [SRH](R119-supplement-residual-interpolation-and-order4224-selected-tail.md), [SHL](R119-supplement-L2-response-of-the-actual-selected-tail-and-physical-readouts.md), [HL](R144-supplement-complete-L2-parameter-forcing-and-actual-second-seed-response.md), [GA](R144-supplement-separated-end-A0-parameter-forcing-with-complete-mixed-height.md), [GF](R144-supplement-complete-parameter-forcing-for-the-selected-exact-tail-family.md), [E](R119-supplement-reference-graph-scale-exact-residual-and-angular-smoothing.md), [S](R119-supplement-nonlinear-far-boundary-straightening-and-complete-graph-Nash.md) and [T](R119-supplement-continuous-exact-tail-selection-and-true-second-phase-response.md). Set $X=L^2_{\perp,\mathrm{ev}}(4\mathbb Z)$, $e=\eta/r_\gamma$, $r_\gamma=10^{-9}$, $V_\gamma e=Dw_\gamma[r_\gamma e]$. Keep $B_0=0$, the physical trace and the original common graph/source units. Write $Q_\gamma e=D_\gamma\mathcal F_\gamma(w_\gamma)[r_\gamma e]$ and $P_\gamma=D_w\mathcal F_\gamma(w_\gamma)$.

## 1. Actual higher parameter forcing

By SRH.12 every selected height has common norm $<2^{-49999998}$ at 4000, so at any allowed reference its norm is $<2^{-49999997}<r=2^{-49000000}$. Segments of two such heights remain in this ball. We prove the forcing estimate through 3938 and keep the additional margin to 3998 for compactness.

HL.29–32 give the full mixed kernel at width zero and one, with $128b_0\le1/8$. For $20\le j\le3998$, the moment $j+1$ and the two additional degree moments in the difference estimate are $\le4001<4096$. Each factorial factor costs at most 12 bits per order. The exponents in HL.33 and HL.36 are at most $16\cdot3998+72=64040$ and $16\cdot3998+136=64104$, both below 65536. The input $b_{j+1}\le2^{-380}W_{j+1}$ costs the original $H^{j+4}$ trace. Thus the whole separated left slope and mean $p(e)=\mathcal A_G(U)e$ of HL.27 satisfy
$$
 \|p(e)\|_{H^{j+2}}\le 2^{65536}\epsilon_L(1+b_{j+1})\|e\|_2,
 \qquad \epsilon_L<2^{-57000000}.
$$
The actual nonmean lift costs $2^{2048}$ by S.12. The 94-step seed and genuine second parameter use HL.24–26, independent of $j$.

For the ordinary metric source use exactly GF.21. The scalar bump and its first four broken radial jets carry no angular order. Its additional narrow profile GF.22, finite prefix, shallow exceptional row, first-parameter inverse GF.15–19 and deep exponent $98-10/256$ are independent of $j$. The angular products are those of E.15–26 with one scalar insertion or one marked rational-series slot. E section 6 bounds the local products through 8192 by $2^{524288}$. A marked slot adds at most $k$ in degree $k$, and $k^j k\le2^{8192(k-1)}$ for $j\le3998$. The low factor in the E.10 geometric bound is unchanged after the distinguished factor is taken out. Equivalently the distinguished derivative of a denominator has one additional bounded inverse factor. The three radial Leibniz sums and four scalar jets have their original GF.19 bounds. Thus the extra $131072$ bits in GF section 5 for the metric insertion work in this window too. The off-shell ordinary mean is $(D\Pi_A)\mathfrak f+\Pi_A D\mathfrak f$ with the original scalar pairings. The finite connector uses its unscaled ordinary source and $2^{440}$ weight. The GF.23 ledger $655360+524288+262144+131200+1168+128<2097152$ and its full version GF.26 consequently hold through 3998. E.25–26 also furnish the full $D_u\mathfrak F$ inequality immediately before GF.29 through that order. The chart bound GF.11 follows from S.16, whose window extends to 8192.

The exact GA.13 split acts on the lifted nonmean part of $p(e)$ in the positive collar, and on $D\mathfrak q^*(a_{94})D_\gamma a_{94}[r_\gamma e]$ in the physical metric part. These are actual source terms before discarding the ordinary holonomy mean. Thus, on the above selected heights at any admitted parameter,
$$
 |D_\gamma\mathcal F_\gamma(w)[r_\gamma e]|_j
 \le[2^{8388608}\epsilon_L(1+W_{j+1})
       +2^{6291456-110000000}W_j]\|e\|_2<2^{-48000000}\|e\|_2.
 \tag{1}
$$
Here $|\cdot|_j$ is $Z_j^{[3]}$. The extended HL.36 controls the endpoint operator continuously on $E_{4000,c}^+$ backgrounds and relative $A^0$ parameters. For the metric term the finite profiles are continuous by GA section 6 and its physical-source tail tends to zero uniformly times $1+W_j$; HL.26 supplies seed-operator continuity. SHL.12 and SRH.14 imply these topologies along selected limits for the relative $L^2$ parameter norm. On the compact product of the parameter set and its $E_{4000,c}^+$ selected image the resulting source-operator modulus is uniform.

## 2. The derivative through 2204

Let $A=2^{16777216}$, $B=2^{71303172}$, $K=2^{25165824}$, $d=\|(\gamma'-\gamma)/r_\gamma\|_2$ and $h=w_{\gamma'}-w_\gamma$. Put $D_j=|\mathcal F_\gamma(w_{\gamma'})-\mathcal F_{\gamma'}(w_{\gamma'})|_j$. Integrate (1) along the convex parameter segment at fixed physical $w_{\gamma'}$ to get $D_j\le2^{-48000000}d$. At fixed $\gamma$, the S.27 remainder is bounded by $5Kr\|h\|_{20}$ through 3938, since both endpoints have norm $<r$ through 4000. Applying the actual low estimate to $h$ and using $4A(5Kr)<1$ gives $\|h\|_{20}\le2A D_{1794}$. Now apply SRH.15 to $h\in E_{4000,0}^+$ and substitute the low estimate in the high remainder:
$$
 \|h\|_s\le A D_{s+1734}+2B D_{1794},\qquad64\le s\le2204.
$$
The common bounds are $L_0 d$ at 20 and $L_1d$ at 2204, where $L_0=2^{-31222782}$, $L_1=2^{23303175}$.

At fixed base, $P_\gamma h+Q_\gamma[(\gamma'-\gamma)/r_\gamma]=E$ with $|E|_j\le d\omega(d)$ for $20\le j\le3938$, where $\omega(d)\to0$ uniformly. Indeed the S.27 height remainder divided by $d$ is bounded by a constant times $\|h\|_j+d$. SRH.14 proves uniform convergence to zero. The other part is the integral of the difference of the source operators of (1), uniformly small by section 1. For the SHL.18 inward pairs on the high unit ball, both finite differences belong to $E_{4000,0}^+$. Subtract their equations at the same base and divide by the inward step $t$. The source equals $-Q_\gamma e$ up to $5\omega(3t)$ in 3938. Two such quotients therefore form a Cauchy family by SRH.15 at 2204, uniformly in the base and on the high unit ball. Its limit equals the SHL derivative already identified at low order. For each high direction enlarge the inward coefficient as in SHL, and extend by finite Fourier density to $X$. Applying the actual estimates to the quotients before their limit gives
$$
 \|V_\gamma e\|_{s,c}\le 2A|Q_\gamma e|_{s+1734}+2B|Q_\gamma e|_{1794},\quad
 64\le s\le2204,\qquad
 \|V_\gamma e\|_{20,c}\le2A|Q_\gamma e|_{1794}. \tag{2}
$$
No inverse on arbitrary sources is required. For each admitted nonzero increment compare $h/d$ with an inward quotient in its direction, then let its inward step tend to zero. The prelimit estimate in (2) gives the uniform $o(d)$ remainder at 2204. For fixed inward step the difference of the corresponding quotients at two bases has the SHL.22 bound using the common Lipschitz estimate just proved. Uniform convergence hence gives continuity in the relative $L^2$ base topology as operators on the $H^{8193}$ direction space.

## 3. Finite observations and full Hilbert operator continuity

At a fixed selected base observe the frequencies $|m|\le4N$ of both $a'(e)=D_\gamma a_{94}[r_\gamma e]$ and $p(e)$, including the scalar mean if present. Their common nullspace $K_N\subset X$ has real codimension at most $4N+2$. Each real trigonometric observation uses at most $2N+1$ real coordinates. Put $b=4(N+1)$. On $K_N$, the change of genuine label width from 66624 to 224 in HL.24 costs $e^{-66400b}$. Compared to the original minimum frequency 4 in T.C.4 this gives the extra factor $e^{-66400(b-4)}$ in HL.25–26, hence in the complete metric-source coefficient of (1). On the slope use section 1 at 3998, restrict the remaining frequencies to $H^{j+2}$ at cost $b^{-(3998-j)}$, then apply S.12 and the original ordinary state Jacobian. Since $W_{4000}<r$, the endpoint coefficient costs at most $2^{4194304+2048+65536+5}\epsilon_L<2^{-48000000}$. The metric contribution also fits this ceiling. Thus
$$
 T_j(N)=b^{-(3998-j)}+e^{-66400(b-4)},\qquad
 |Q_\gamma e|_j\le2^{-48000000}T_j(N)\|e\|_2,\quad e\in K_N,\quad20\le j\le3938. \tag{3}
$$
Here the high factors are taken before any subsequent mixing by an ordinary Jacobian or first-principal response.

Let $\pi_N$ be the $X$-orthogonal projection onto $K_N^\perp$. Equations (2) and (3) furnish a rank-at-most $4N+2$ approximation with error
$$
 \|V_\gamma(I-\pi_N)\|_{X\to E_{2204,c}^+}
 \le2^{1-48000000}[A T_{3938}(N)+B T_{1794}(N)]. \tag{4}
$$
This proves compactness of $V_\gamma$ at the new top output, including both possibly correlated sources. Equation (3) likewise proves compactness of $Q_\gamma:X\to Z_{3938}^{[3]}$.

Use now the fixed physical **input** projection $P_N$ onto frequencies $|m|\le4N$. For a fixed compact operator $Q:X\to Z$, $\|Q(I-P_N)\|\to0$. Otherwise unit vectors in the complementary tails would converge weakly to zero while their compact images stay bounded away from zero. Section 1 gives compactness of the set $\{Q_\gamma\}$ in operator norm. A finite operator-norm net therefore gives $\sup_\gamma\|Q_\gamma(I-P_N)\|_{3938}\to0$. Equation (2) transfers this convergence uniformly to $V_\gamma(I-P_N)$ at 2204. On the fixed finite input space $P_N X$ section 2 gives operator continuity for the $X$ norm by equivalence of norms. A uniform limit proves continuity of $\gamma\mapsto V_\gamma$ in $\mathcal L(X,E_{2204,c}^+)$. The quantitative rate (4) is for the physical-observation nullspace and does not certify a rate for a fixed input Fourier truncation.

In particular $D f_B[r_\gamma e]=F_BV_\gamma e$ is compact and operator-norm continuous into $H^{2207}$, with the true trace factor $2^{-440}$. Graph interpolation gives an explicitly small stronger estimate,
$$
 \|V_\gamma e\|_{1260,c}
 \le L_0^{944/2184}L_1^{1240/2184}\|e\|_2<2^{-250000}\|e\|_2,
$$
since $-31222782\cdot944+23303175\cdot1240<-250000\cdot2184$. The selected secants satisfy the same bound with $\|e\|_2=d$. These are actual tail responses on the original value set. A second derivative of the selector requires estimates for the mixed parameter and state Taylor sources and the differentiated first-principal counterterm. The two independent physical means, phase, height, world, core and waist still require the same matched solution before freezing the metric.
