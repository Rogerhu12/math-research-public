# R194. The radial derivative multiplier on the complete saved M40 and M48 annuli

Let the two states be the actual last accepted positive residual-continuation checkpoints of run 46880133796, alongside the separate zero lifts of field `a253c500…` to those orders. All four are the cubic Hermite interpolants in the original log-radius, with their exact stored binary64 nodal values and derivatives. They share the same thirteen-control physical metric. On every one of the 976 radial cells and at every real angle,
$$
 1/16<S=1+p+(1+w^2)u_{\theta\theta}<2,\qquad
 D=1-w^2\{u_\theta^2+(1+p)^2/(1+w^2)\}>1/16.
$$
The original continuum multiplier, and **every** standard cosine Galerkin section of that multiplier on these fields, have inverse norm less than 16 in angular $L^2$. The projected radial derivative therefore has a unique solution at each point for every order. As that order grows, these radial derivative solutions converge uniformly in log-radius in angular $L^2$ to the literal angular solution for the same prescribed field.

| state | exact lower bound on S exceeds | exact upper bound on S below | exact lower bound on D exceeds | weakest S cell |
|---|---:|---:|---:|---:|
| M40 lift | .09490331 | 1.689821 | .07562474 | 538 |
| M40 partial, fraction .32327447143554694 | .08101100 | 1.721147 | .07562474 | 539 |
| M48 lift | .09490281 | 1.689822 | .07562474 | 538 |
| M48 partial, fraction .02480370556640625 | .07872048 | 1.691211 | .07562474 | 539 |

## Proof of the continuous bounds

The cells use the same abscissas and Fourier convention as the frozen annular collocation. Write $E=1+w^2$, $m=40,48$, $\phi=2\theta$, $u=\sum_{j=1}^m u_j\cos(j\phi)$, $p=\sum_{j=0}^m p_j\cos(j\phi)$. At log-radius $x$ the value of each coefficient vector $Y=(u,p)$ belongs to the cubic Bernstein convex combination of
$$
 Y_i,\quad Y_i+hY'_i/3,\quad Y_{i+1}-hY'_{i+1}/3,\quad Y_{i+1},\qquad h=x_{i+1}-x_i .
$$
All four vectors are computed over the rationals from the stored words, using the exact difference of the abscissas.

Here is the physical radial bound used in every cell. In the micro interval $w=r a$ and every positive degree-five Bernstein coefficient of $a$ is at most $305527513181961/125000000000000$. In the following regular interval $w_0=r K(1-2s/3+s^2/5)$, $s=(r/R)^2$, $K=15W/(8R)$. The exact $R,W$ are the specified binary64 inputs. Each of the thirteen macro windows has shape $64z^3(1-z)^3\in[0,1]$ on its material support. Upper-bound the absolute change by the sum of the absolute-window amplitudes plus $|w_0|$ times the sum of the relative-window amplitudes. Below the final log Bernstein endpoint $b$ there are no macro windows. On the saved mesh $r=r_i e^x$, with either the returned binary64 chart origin or the analytic target $r_i=(1/100000)e^{-b}$, the checker uses the larger of the binary64 origin and $(1/100000)\,\mathrm{expUpper}(-b)$ and establishes $r_i e^{x_{976}}<.3$, $r_i e^b<11\cdot 10^{-6}$, the micro upper bound $r_i e^b\max a<1/40000$, and $s<2$. It uses $e^{q/2^{20}}\le(1-q/2^{20})^{-1}$ and twenty squarings rounded upward to the $2^{-160}$ lattice. Consequently $|w|\le W_i$ with $W_i=1/40000$ on micro cells, $17/100$ on fully regular cells and $4/5$ on a cell crossing the switch. The actual regular factor lies in $[0,1]$ for these $s$.

For each of the four radial Bernstein coefficients $b=(u,p)$ in the cell and both endpoints $e\in\{1,1+W_i^2\}$, define $s_0=1+p_0$ and $s_j=p_j-4j^2 e u_j$ for $j\ge1$. The scalar polynomial $P(\phi)=\sum s_j\cos(j\phi)$ is affine in the radial vector for fixed $e$, and affine in $e$ for fixed vector. Thus bounds for these eight polynomials bound the physical $S$ everywhere in the cell, allowing even independent radial and metric interpolation weights. To bound $D$ from below at each control use
$$
 1-W_i^2\big[(\sum_{j>0}2j|u_j|)^2+
 (|1+p_0|+\sum_{j>0}|p_j|)^2\big].
$$
Convexity of the squared Euclidean norm of $(u_\theta,1+p)$ gives the minimum of the four control bounds throughout the cell.

For completeness the angular certificate uses no floating-point evaluations of trigonometric functions. Put $n=128, Q=2^{24}$. On $0\le\phi\le\pi/2$ sample $\phi_l=2\arctan(l/n)$, $0\le l\le n$, and reflect to the second quadrant. The maximum gap is at most $2/n$. The cosine data $c_{lj}=T_j((n^2-l^2)/(n^2+l^2))$ are rational. In the reflected half multiply by $(-1)^j$. Put $a_j=\lfloor Qs_j\rfloor$, $d_{lj}=\lfloor Qc_{lj}\rfloor$. For the sampled polynomial the fixed-point sum $Q^{-2}\sum a_jd_{lj}$ has absolute error at most $((m+1)Q+\sum|a_j|)/Q^2$. Linear interpolation contributes at most $\|P''\|_\infty(2/n)^2/8\le\sum j^2(|a_j|+1)/(2n^2 Q)$. Adding both allowances to the integer extrema gives outward rational bounds for every angle; the code checks signed 64-bit integer range before multiplying. It repeats this computation for all 7,808 polynomial/metric endpoint combinations at each of the four states. Their exact output ratios and digests of all 976 per-cell interval pairs accompany this result. This proves the table.

## Radial derivative equation and angular convergence at a fixed state

In the original undivided determinant the only radial derivative of $p$ enters as $S p_x$. The remaining source is
$$
 N=A[2p+p^2+(1+p)u_{\theta\theta}+w^2u_\theta^2]
       -(1+w^2)(p_\theta-u_\theta)^2 .
$$
Thus $z=-N/S$ is its unique unrestricted even-angular solution for $p_x$ at fixed $x,Y$. The original unforced kinematic equations determine $u_{j,x}=p_j-(1+A)u_j$. For the real orthogonal projection $P_l$ onto $1,\cos\phi,\ldots,\cos(l\phi)$,
$$
 \langle v,P_l(Sv)\rangle=\int S|v|^2\,d\phi>(1/16)\|v\|_2^2
$$
for every nonzero vector in that subspace. The infimum in the table is strictly larger than $1/16$ uniformly. This yields the stated inverse bound, and the continuous multiplier has the same bound. For the saved orders the 512-angle original trapezoidal projection integrates each polynomial product in these equations exactly in real arithmetic (no constant alias at frequencies up to $6m<512$). In a neighborhood where the lower bound persists this gives the regular finite-dimensional first-order vector field in $Y$, smoothly depending on the state. The original near/far boundary equations remain necessary.

The angular convergence assertion fixes each of the four full Hermite $Y(x)$ and the physical metric when deriving its complete source $N$. The numerator and denominator are trigonometric polynomials of uniformly bounded degree. Their coefficient vectors range in a bounded finite-dimensional set because the saved Hermite fields and the physical metric coefficients are bounded. The closure of this set is compact and its denominators retain the uniform positive lower bound. Division therefore takes this compact set continuously into angular $L^2$. Fourier projection tails tend uniformly to zero on a compact subset of $L^2$, by a finite-net argument and the contraction estimate for the complementary orthogonal projections. The metric is regular throughout: on the micro interval all original $a$ coefficients are positive. In the outer interval, on macro supports $r\le .285<R$, the regular factor is at least $8/15$; the relative amplitude is less than .019. On each interval $[l,h]$ between adjacent support endpoints the sum of absolute-window amplitudes of the active supports divided by $l$ is less than .141, as the checker verifies by substitution of the thirteen saved rational amplitudes (maximum on $[.05,.065]$). Thus $w/r\ge K(8/15)(1-.019)-.141>0$ there. Outside the macro supports the regular factor is strictly positive. The coefficient $A=r w_r/w$ is bounded on the compact saved radial interval: its finite piecewise polynomial derivatives stay bounded and the positive $w$ has a positive lower bound on that interval. The angular convergence argument needs only bounded coefficients at a radial switch. For $z_l=-(P_l S|_{P_l})^{-1}P_l N$, Galerkin orthogonality and the coercivity and upper bounds just proved give $\|z-z_l\|_2\le 32\inf_{v\in P_l}\|z-v\|_2$, uniformly in $x$. This proves convergence of the radial graph evaluated on these very fields.

These interpolants provide the states in this certificate. Agreement between their saved radial derivatives and the derived unforced graph at every point, or satisfaction of the original global two-end boundary problem, requires separate evidence.

## Reproduction

Run `scripts/resume_a1252693/geometry/fixed_native_annulus_multiplier.py` with the two original partial directories, the field and geometry of the a253 center, and the previously revalidated `true-angular-ring-partials.json`. Source SHA-256 `ee0c61c0f64c4ecaaf05b0c1421ccbf5b1adb77dd05934d388175e184cf051dc`. The small output `true-angular-complete-multiplier.json` has SHA-256 `1cd14f6e8b594f347a9d6c8739e99950228d4185111125200d004142488f27d6`. It separately re-evaluates the original binary64 Jacobian at all 977 nodes and 976 Hermite midpoints. Those numerical weighted spectra are diagnostics. The proof uses the rational intervals above.
