# A full scalar Dirichlet chart on both threefold positive polar caps

Both caps of R478 admit a quantitative boundary operator for the single-valued potential $v=|X-O|^2/2$. The input is one complete even threefold function, with the angular mean removed. The output includes the complete derivative in outward conformal time and both scalar means. It also fixes the axial position of the center through the real parameter $d_0=\langle(X-O)\cdot N\rangle$. This is a local chart for the exact nonlinear caps. The middle annulus, agreement of the center and both means across the two cuts, and absorption of a grip perturbation still require a global matching argument. [Curvature-coordinate caps](R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md)

## The input norm and the size of the chart

Use the outward polar clock of R478 at either cut. Set $\rho=\sqrt{1-u^2}$, with $u=w_\tau/w$. On these two cuts $u>.9997$ and $\rho<.02$. The southern identity is $\rho=.998e^{-4}$. At the northern cut the explicit $x^{-2}(5.2)$ from R478 gives $\rho<.007$. Fix $d_0\ne0$ with $w/|d_0|\le .02$.

Use the sum of the absolute cosine or sine coefficients with weights $e^{\mu j}$ for harmonics $3j$, for any fixed $\mu>0$. The constant coefficient has weight one. Write $f^\circ=f-\langle f\rangle$, $I=\partial_\theta^{-1}$ on mean-free functions with zero-mean primitive, and $|D|\cos(n\theta)=n\cos(n\theta)$ for $n=3,6,\dots$. Given the desired $v^\circ$, put
$$
 \phi=\frac{v^\circ}{w\rho d_0},\qquad
 T=(1+u|D|^{-1})^{-1}(\partial_\theta^2+u^2)\phi .
$$
**Every $\|T\|\le .00296745$ has a unique curvature datum $\|A\|\le .003$ in the R478 chart.** The resulting genuine embedded $C^2$ cap realizes precisely the prescribed $v^\circ$. Its differential $A\mapsto T$ differs from the identity by less than $.010847$ in operator norm. The inverse Lipschitz constant is at most $1/(1-.010847)$. The physically reversed northern conformal clock changes the sign of the derivative output.

## A scalar reconstruction with one small contraction

For prescribed $A$ let $Q=\rho(1+a_0+A)$ and $P=\rho B$ be the exact curvature graph of R478. Here $A,B$ have identical coefficient coordinates in the cosine and sine bases respectively when compared by the identity operator. Write $a=a_0+A$. The R478 ball of radius $.007$ gives
$$
 \|D_A B-\mathrm{Id}\|<.0315,\qquad \|D_Aa_0\|<.013 .
$$
Indeed its nonlinear Lipschitz bound $L_G$ gives $2L_G/(1-6.42L_G)$ for the mixed correction and $.401$ times this for the mean. Both maps have zero value at $A=0$. Thus $\|B\|\le .003(1+.0315)$ and $\|a\|\le .003(1+.013)$.

For a mean-free even function $D$ define successively
$$
 \begin{aligned}
 L&=A+D+(aD)^\circ-u I[B(1+D)],\\
 \phi&=(\partial_\theta^2+u^2)^{-1}L,\\
 h&=\frac{w/d_0+\rho(1+a_0+\langle AD\rangle)}u
        +u\rho\phi+\rho I[B(1+D)],\\
 \mathcal T(D)&=-I[\rho B h+\rho^2(1+a)\phi'] .
 \end{aligned}
$$
Both operands of $I$ are odd and have zero mean. All displayed operators preserve the weighted spaces. Since the first frequency is $3$, $\|I\|\le1/3$, $\|\phi\|\le \|L\|/8$ and $\|\phi'\|\le3\|L\|/8$.

On $\|D\|\le1.2\,10^{-6}$ the displayed formulas give
$$
 \|L\|<.004033,\quad \|h\|<.040044,\quad
 \|\mathcal T(D)\|<1.029\,10^{-6},\quad
 \|D_D\mathcal T\|<.000050410 .
$$
Consequently there is a unique fixed point there. Its derivative obeys $\|D_AD\|<.000343201$. With the usual identification of the positive sine and cosine coefficients, $-I B=|D|^{-1}B$. Subtract $(1+u|D|^{-1})A$ from $L$. The derivative of the remainder has norm bounded by
$$
 (1+\|a\|)\|D_A D\| + \|D\|(1+.013)
       +[.0315+(1+.0315)\|D\|+\|B\|\|D_A D\|]/3 < .010847.
$$
The inverse of $1+u|D|^{-1}$ has norm at most one. The curvature-to-scalar chart is therefore $A\mapsto A+E(A)$ with $E(0)=0$ and $\|DE\|<.010847$. For each input in the stated ball, $A\mapsto T-E(A)$ preserves the closed $.003$ ball and is a contraction. This proves the quantitative inverse.

The bounds above may be checked directly by product inequalities. In particular, set $x=.003$, $s=.02$, $d=.0000012$, $\beta=x(1+.0315)$, $\alpha=x(1+.013)$. For variations of $D$ alone the bounds for the variations of $L,h$ are $L_d=1+\alpha+\beta/3$, $h_d=sx/.9997+sL_d/8+s\beta/3$. Thus the contraction factor is at most $s\beta h_d/3+s^2(1+\alpha)L_d/8$. For variations of $A$ with $D$ held fixed, take $L_A=1+d(1+.013)+(1+.0315)(1+d)/3$ and $h_A=s(.013+d)/.9997+sL_A/8+s(1+.0315)(1+d)/3$. The forcing for the fixed-point derivative is bounded by $s[(1+.0315)\|h\|+\beta h_A]/3+s^2[(1+.013)\|L\|+(1+\alpha)L_A]/8$. Division by one minus the contraction factor gives the stated derivative. [Exact rational budget](../notes/2026-12-06-e68bc6c3-amplitude-threefold-scalar-port-budget.mjs)

## The true position, center and scalar derivative

Let $U,V,N$ be the R478 meridional unit tangent, circular unit tangent and normal at the cut in outward orientation. Put
$$
 Y=d_0\{hU+\rho\phi' V+(1+D)N\}.
$$
From the four defining equations we have
$$
 h'=u\rho\phi'+P(1+D),\qquad
 \rho\phi''=w/d_0-uh+Q(1+D),\qquad
 D'=-Ph-Q\rho\phi'.
$$
Using $U_\theta=uV+PN$, $V_\theta=-uU+QN$, $N_\theta=-PU-QV$ gives $Y_\theta=wV=X_\theta$. Hence $O=X-Y$ is a single constant along the full true circle. It lies on the symmetry axis because the reconstruction has the same threefold symmetries as $X$. It satisfies the chosen mean-normal gauge exactly. Also $(|Y|^2/2)'=w\rho d_0\phi'$. The constructed cap has the required scalar datum and the full outputs
$$
 \begin{aligned}
 v_\tau&=w d_0 h,\\
 \langle v\rangle&=\tfrac12 d_0^2\big\langle h^2+\rho^2(\phi')^2+(1+D)^2\big\rangle,\\
 v^\circ&=w\rho d_0\phi .
 \end{aligned}
$$
These means must enter an application to a closed sphere with one ambient center. The coefficient contraction proves uniqueness within the indicated curvature chart and center gauge.

## Inverting the scalar mean

Fix the material function $v^\circ$ and vary the real center parameter on a sign interval with $w/|d_0|\le.02$ and $\|T(d_0)\|\le.00296745$. The scalar mean also gives a coordinate on this interval. More precisely,
$$
 .99919<\frac1{d_0}\frac{d\langle v\rangle}{dd_0}<1.00081 .
$$
Each mean between the endpoint output means selects one unique center parameter. Thus the resulting graph takes the **whole scalar Dirichlet trace** as input and returns the **whole outward derivative**. The interval of admissible means is computed by the displayed mean formula at its two endpoints.

For the proof set $\xi=\log|d_0|$. At fixed $A$ the term $w/d_0$ in $h$ makes an explicit contribution. Put $c_D=.000050410$. Solving the differentiated small contraction gives
$$
 \|\partial_\xi D|_A\|\le
 \frac{.02\beta}{3(1-c_D)}\frac{.02}{.9997}<4.128\,10^{-7}.
$$
The corresponding explicit derivative of $A\mapsto T$ is bounded by $L_d$ times this quantity. When the material $v^\circ$ is fixed, $\dot\phi=-\phi$ and $\dot T=-T$, where dots denote total $\xi$ derivatives. The inverse chart estimate now gives $\|\dot A\|<.003000411$, $\|\dot D\|<.000001443$, $|\dot a_0|<.000039006$, and $\|\dot B\|<.003094925$. In $h+\dot h$ the terms $w/d_0$ and $u\rho\phi$ cancel. The product inequalities used above give $\|h+\dot h\|<.02004883$. Differentiating the true mean cancels the entire $(\phi')^2$ term and gives
$$
 d_0^{-2}\partial_\xi\langle v\rangle
 =\big\langle (1+D)^2+(1+D)\dot D+h(h+\dot h)\big\rangle .
$$
Both $D$ and $\dot D$ are mean-free. The difference from one is at most $\|D\|^2+\|D\|\|\dot D\|+\|h\|\|h+\dot h\|<.00080284$. This proves strict monotonicity on the fixed-sign interval. A global closure still has to produce consistent traces at the cuts.

## An explicit price for the principal part on all uncomputed frequencies

A partial numerical Jacobian may use exact columns at the retained input frequencies and a diagonal expression on the remaining ones. The bounds here apply simultaneously to **every** remaining input direction. They do not remove any angular mode from the nonlinear Dirichlet-to-Neumann map.

Write $n=3j$, $t_0=\delta\langle v\rangle/d_0^2$ and
$$
 U_j=\frac{(u^2-n^2)\,\delta v_j}{w\rho d_0(1+u/n)} .
$$
For the outward derivative $p=v_\tau$ the true differential satisfies
$$
 \left\|\frac{|D|(\delta p^\circ-|D|\delta v^\circ)}{w\rho d_0}\right\|
     < .0431\|U\|+.00027|t_0|,\qquad
 \left|\frac{u\,\delta\langle p\rangle}{w\rho d_0}-t_0\right|
     <.0141\|U\|+.0010|t_0|
$$
for nonzero input variations. Both left sides vanish at zero. In the northern bridge clock replace $p$ by minus its bridge-clock value. In particular these bounds also hold on any subset of high input modes. The actual nonlinear residual must still include those modes. [Finite nonlinear graph and tangent evaluator](../notes/2026-12-06-e68bc6c3-amplitude-full-threefold-scalar-polar-boundary.mjs)

To prove the estimates, identify sine and cosine coefficients by their positive frequencies. For the datum $T$ used in the theorem put $E=B(1+D)-T$, with the product understood in the sine basis. The exact angular output satisfies
$$
 p^\circ-|D|v^\circ=w\rho d_0 I E .
$$
The identity follows by substituting $T_j=(u-n)n\phi_j$ and $p^\circ/(w\rho d_0)=u\phi+I[B(1+D)]$. In the notation above let $e=.010847$, $x=.003$, $d=.0000012$, and abbreviate the rigorous bounds on $\|D_A D\|,\|\partial_\xi D|_A\|,\|\dot A\|,\|\dot D\|$ by $d_A,d_*,x_1,d_1$ respectively. We may use
$$
 E_0=(.0315+e)x+\beta d,\qquad
 E_A=.0315+e+1.0315d+\beta d_A,\qquad
 E_X=E_0+E_A x_1+(\beta+L_d)d_* .
$$
They bound $\|E\|$, $\|D_AE\|$ at fixed $d_0$, and $\|E+\dot E\|$ at fixed physical $v^\circ$. With fixed $d_0$ the map $U\mapsto\delta A$ has norm at most $(1-e)^{-1}$.

At fixed $d_0$ the response of $\langle v\rangle/d_0^2$ to $U$ has norm
$$
 m_T\le \frac{\|h\|(h_A+h_d d_A)+\rho^2(9/64)\|L\|(L_A+L_d d_A)+d\,d_A}{1-e}<.000426 .
$$
This uses $\langle\delta D\rangle=0$. Put $i_v=1/(1-.00080284)$. For a total variation, $|\delta\xi|\le i_v(|t_0|+m_T\|U\|)$ and $|\delta\xi-t_0|\le i_v(.00080284|t_0|+m_T\|U\|)$. The first claimed row follows with coefficients $E_A/(1-e)+E_X i_v m_T$ and $E_X i_v$. For the mean row use
$$
 p_0=\frac wu\big[w+d_0\rho(1+a_0+\langle AD\rangle)\big].
$$
At fixed $d_0$ its normalized response has norm at most $m_A=(.013+d+x d_A)/(1-e)$. At fixed physical $v^\circ$ its normalized $\xi$ derivative differs from one by at most $m_X=.013x+xd+.013x_1+x_1d+xd_1$. Hence the second pair of coefficients is at most $m_A+(1+m_X)i_vm_T$ and $(.00080284+m_X)i_v$. The rational budget above checks all four strict inequalities.

For a lower-cost square-block approximation, take the same physical mean, project $v^\circ$ to the first $k$ modes, evaluate that smaller full chart, and insert the resulting low-by-low correction to its principal part into the principal part at the full state. Suppose both normalized inputs lie in the chart and use the same sign of $d_0$. Their means agree. The exact identity for $2\langle v\rangle/d_0^2$ bounds this ratio between $1$ and $1+.040044^2+.02^2(3\cdot.004033/8)^2+(.0000012)^2<1.001604$. Thus the two values of $|d_0|$ have ratio (in either direction) below $1.000803$. The high-input columns of this approximation satisfy the preceding one-copy estimates. For arbitrary inputs the triangle inequality gives the same two rows with constants $.0862,.000541$ and $.0282,.002001$ respectively. Indeed on converting the lower chart to the full normalization, each angular-to-angular and angular-to-mean coefficient retains its bound, while the coefficients of $|t_0|$ acquire only the single factor $|d_{0,\mathrm{full}}/d_{0,\mathrm{low}}|$. The projection onto retained coefficient indices is contractive. This estimate concerns the Jacobian used as a preconditioner. The finite evaluator's nonlinear residual continues to use the entire specified trace.

## Exact northern scale response

Fix the dimensionless polar cap profile, a chosen sign of $d_0$, and the orientation of the conformal clock. Denote by $P_w(v)=v_\tau$ the whole scalar Dirichlet-to-normal-derivative graph at cut radius $w$. Simultaneously dilate the cap embedding and its chosen center by $c>0$. Its cut radius and signed support parameter become $cw,cd_0$, its squared-radius potential becomes $c^2v$, and its conformal derivative becomes $c^2v_\tau$. The dimensionless polar equations and the full angle period are unchanged. Uniqueness in the same R484 chart, including the recovered scalar mean, therefore gives
$$
 P_w(v)= w^2 P_1(v/w^2),\qquad
 \left.\partial_{\log w}P_w(v)\right|_v=2P_w(v)-2\,DP_w(v)[v].
$$
These identities include the constant harmonic. For the physical amplitude column in R487 the southern response is zero at fixed $v$. The northern column is the displayed derivative times $\int c_1$, since the normalized northern cap germ is fixed and $\partial_\eta\log W=\int c_1$. Thus a full Dirichlet tangent evaluation suffices without differencing two rescaled cap solves.
