# R323. A complete two-wave trial for the unprimed physical state on the negative exterior

Let $a_1=8586863289519747/36028797018963968$. On every original selected physical circle of $[0,a_1]$ set $q=\sqrt{-K}$, $m=\Pi v$, $\eta=-\gamma m$, $d=-\beta I(u^2+Kv^2)$, $b_0=\eta q>0$, $I=\partial_\phi^{-1}(1-\Pi)$. The following estimates use the unprimed Cauchy pair $U=(h_1/q,h_2)$ of NRO.1. For the trial below, in the actual full reverse propagation to $U(0)$, the entire ordinary source and its entire 2547 physical jumps cost respectively
$
  1485367647366\,M,\qquad 701825970698\,M,\qquad
 M=\max_{\sigma=\pm1}\|I^2 F_\sigma\|_{L^2}.
 \tag{1}
$
Both complete physical states, the mean-generated terms in the equation and the actual primitive are included. At the waist its explicitly displayed second-order term has individual wave norm $<77.962421 M$. At $a_1$ this is a different trial from R265 and the full two-component mixed difference is a separate insertion. The numbers in (1) do not estimate it.

## Original system, characteristic labels and the two corrections

Put $z_\sigma=(U_1+\sigma U_2)/\sqrt2$, $y_\sigma=u+\sigma qv$, $a_\sigma=d+\sigma b_0$, $D_\sigma=\partial_r-a_\sigma\partial_\phi$. Direct addition of the two NRO.1 rows, retaining the antisymmetric local terms and the derivative of $q^{-1}$, gives the exact unprimed equations
$
 (D_\sigma-L)z_\sigma=c_\sigma z_{-\sigma}
 -y_{\sigma,\phi}\left[\beta I\sum_\nu y_{-\nu}z_\nu+
       {\sigma\gamma\over2}\sum_\nu\nu\Pi z_\nu\right],
\quad L=2d_\phi-2\beta\Pi(u^2+Kv^2)-q_r/(2q),
\quad c_\sigma=-\beta(1+y_\sigma^2)-q_r/(2q).
 \tag{2}
$
For example the forward primitive and mean before orthogonal diagonalization are precisely
$-2\beta(u,qv)_\phi I(uU_1-qvU_2)+\gamma\Pi U_2(-qv_\phi,-u_\phi)$.
This also specifies the signs when using the original inward Duhamel formula.

Take $D_\sigma P_\sigma=0,\ P_\sigma(0,\phi)=\phi,\ p_\sigma=\partial_\phi P_\sigma$. The two maps are degree one, $D_\sigma p_\sigma=d_\phi p_\sigma$. Set
$
 W=(q(0)/q)^{1/2}\exp\int_0^r-2\beta\Pi(u^2+Kv^2)\,ds,\qquad
 X_\sigma^m=W p_\sigma^2(I^mF_\sigma)\circ P_\sigma .
$
Initially take smooth real reflected data with both $F_\sigma$ mean zero. Then $(D_\sigma-L)X_\sigma^m=0$, and for $m\ge1$,
$\partial_\phi X_\sigma^m=2(p_{\sigma,\phi}/p_\sigma)X_\sigma^m+p_\sigma X_\sigma^{m-1}$.
For $\tau=-\sigma,\ \Delta=a_\tau-a_\sigma$, define
$
 k_{\sigma\tau}={c_\sigma\over\Delta p_\tau},\quad
 D_\sigma t_\sigma=c_\sigma k_{\tau\sigma}
              -\beta y_{\sigma,\phi}y_{-\sigma}/p_\sigma,\quad t_\sigma(0)=0,
$
$
 B_{\sigma\tau}=
 {c_\sigma t_\tau-\beta y_{\sigma,\phi}y_{-\tau}/p_\tau
       -D_\sigma k_{\sigma\tau}-2\Delta k_{\sigma\tau}p_{\tau,\phi}/p_\tau
  \over\Delta p_\tau}.
$
Use the trial $z_\sigma=X_\sigma^0+t_\sigma X_\sigma^1+k_{\sigma\tau}X_\tau^1+B_{\sigma\tau}X_\tau^2$.
Indeed $D_\sigma=D_\tau+\Delta\partial_\phi$; the term from $k_{\sigma\tau}\Delta p_\tau X_\tau^0$ pays exactly the nondiagonal local leading term. The two equations for $t,B$ cancel the two remaining first-primitive terms. Writing $S_\nu g=(g p_\nu)_\phi/p_\nu^2$, the exact ordinary-physical identities behind the cancellation are
$
 I(gX_\nu^m)=(g/p_\nu)X_\nu^{m+1}-\Pi[(g/p_\nu)X_\nu^{m+1}]
 -I[(S_\nu g)X_\nu^{m+1}],\qquad
 \Pi(gX_\nu^m)=-\Pi[(S_\nu g)X_\nu^{m+1}].
 \tag{3}
$
At $m=0$, apply (3) once more to both remaining operators, including the first projected mean. At $m=1$, apply it once. At $m=2$, retain the original operators. The residual local coefficients are $D_\sigma B_{\sigma\tau}+2\Delta B_{\sigma\tau}p_{\tau,\phi}/p_\tau$ and $-c_\sigma B_{\tau\sigma}$, now acting on $X_\tau^2,X_\sigma^2$. All nonlocal remainders act on the entire second primitives as well. For instance, apart from $(g/p)X^1$, the first primitive of $gX^0$ consists of
$\Pi[(S(g/p))X^2]-(Sg/p)X^2+\Pi[(Sg/p)X^2]+I[S(Sg)X^2]$.
The full rank contribution at order zero is $\Pi X^0=\Pi[(S(S1))X^2]$. Thus no physical mean is suppressed. Use $\|I\|_{2\to2}=1/4$ and $\|\Pi\|=1$ only after this expansion.

The quantities $p,p_\phi,t,k$ and the underlying physical fields are continuous through each genuine cubic seam. In particular $p_r=a p_\phi+d_\phi p$ is continuous, although $Q_r$ can jump. Only $[B_{\sigma\tau}]=-[D_\sigma k_{\sigma\tau}]/(\Delta p_\tau)$ remains. The simulation charges both genuine one-sided values, each multiplied by the complete receiving factor; auxiliary overlay boundaries carry zero. At the waist $q_r=\beta=0$ by WPL.32–36, hence $k(0)=0$. Its two initial waves are exactly $F_\sigma+B_{\sigma\tau}(0)I^2F_\tau$. The equality holds at the physical-state level, including any mean in the second term. Through radial propagation the two independent physical density means are both recovered from the complete pair.

## Full exterior radial and angular bounds

On each of the 3070 original overlay cells terminating at $a_1$, evaluate both original field cubics, their first two one-sided radial derivatives and all old-angle Fourier moments up to order two by directed arithmetic. The true repairs are constants on each original piece and occur in the zero-order field, including its independent even coefficient. The original 65 base coordinates and all 193 perturbed coordinates receive their own amplitude and repair factors. For $d_{\phi\phi\phi}$ use two angular derivatives of $u^2+Kv^2$; no higher cutoff is imposed on its products. On the compact bump apply SJ.13–24 for the full through-third-order selected $K,\gamma$, including the fourth derivative of the bump. Off the support the true original metric jets apply. For the square-root lower take $-\sup K$ and, when the full cell lies in the R230 root window, also the positive $59.1035(r_- - r_{\rm out})$ from the actual $K_r$. Apply the ordinary Leibniz rule to $q^2=-K$. This keeps the original reflected angle, the actual radial geometry and the whole selected parameter interval.

For a common absolute upper $d_j$ of $\partial_\phi^j d$, the variational equations give
$
 p_\sigma,\ p_\sigma^{-1}\le e^{\int d_1},\quad
 D_\sigma p_{\sigma,\phi}=2d_\phi p_{\sigma,\phi}+d_{\phi\phi}p_\sigma,\quad
 D_\sigma p_{\sigma,\phi\phi}=3d_\phi p_{\sigma,\phi\phi}
          +3d_{\phi\phi}p_{\sigma,\phi}+d_{\phi\phi\phi}p_\sigma .
$
Their initial data are $1,0,0$. The receiver integrates these positive comparisons and the analogous equation $D_\sigma(t_\sigma)_\phi=d_\phi(t_\sigma)_\phi+(D_\sigma t_\sigma)_\phi$, with zero initial data. Ordinary radial derivatives of $p$ use $p_r=a_\sigma p_\phi+d_\phi p$ and its derivatives. For every coefficient it carries value, $\phi,r,\phi\phi,r\phi,rr$, using only the components that enter $D_\sigma B_{\sigma\tau}$ and (3). Spatial $A^0$ bounds on $u^2+Kv^2-\Pi(u^2+Kv^2)$ omit the angle-constant $Km^2$ exactly. The true old-angle change of variable yields $\|X_\sigma^2\|_2\le |W|\|p_\sigma\|_\infty^{3/2}M$.

For the actual reverse energy, use NRO.1 before its endpoint changes, on the full interval where $q>0$. The diagonal local cost is bounded by
$|\beta|(1+3\|u\|_\infty^2+3|K|\|v\|_\infty^2)+(q_r/q)_+$. The antisymmetric local pair contributes zero. Add $\|d_\phi\|_\infty/2$, the full primitive cost
$|\beta|(\|u_\phi\|_\infty+q\|v_\phi\|_\infty)(\|u\|_\infty+q\|v\|_\infty)/2$, and the actual rank cost $|\gamma|(\|u_\phi\|_\infty+q\|v_\phi\|_\infty)/2$ by the NRO orthogonality with its constant receiving vector. In the root-window subcells $K_r>0$ implies $(q_r/q)_+=0$. The exponential of the cumulative positive upper from 0 to the right face controls reverse flow from any point of that cell. Use it on the local, nonlocal and rank residual over the true cell length and on all genuine interfaces with no length factor, multiplying by $\sqrt2$ to receive both waves. This proves (1) and by density extends those receiving operators to the stated second-primitive input norm.

| Complete selected upper | Value |
|---|---:|
| $\int_0^{a_1}\|d_\phi\|_\infty$ | .043628322 |
| Each $p_\sigma,p_\sigma^{-1}$ | 1.044594031 |
| Each $\|p_{\sigma,\phi}\|_\infty$ | .260421415 |
| $\|k\|_\infty,\ \|t\|_\infty,\ \|B\|_\infty$ over the whole exterior | 28255.704, 9085.357, 5247157924 |
| Reverse ordinary $U$-energy, $W$ | 13.260088, 4.395997 |

## A complete original-input choice

To place (1) on R281's graph, write $\Phi_\sigma=\Phi_\sigma(0,\cdot)$ for the original waist-to-root labels. Write $U_\Phi f=\Phi' f\circ\Phi$ for the genuine physical density. Set
$
 F_\sigma={1\over n_g(0)\sqrt{q(0)}}\partial_\phi
 U_{\Phi_\sigma}(1+M_{C_\sigma}I)
 [\lambda_{\sigma,\epsilon}\Lambda_+^{-1}(1-i\epsilon\sigma\gamma_j)Y],
 \quad Y=T^{-1}P C^{-1}A G_\Gamma P .
$
Here $C_\sigma$ is the original SW.4 root coefficient including the common root gauge. The derivative is in the actual raw waist angle. The two fixed sign scalars $\lambda_{\sigma,\epsilon}\Lambda_+^{-1}$ have modulus one on their respective inputs by R274. They act before the density; $\|1-i\epsilon\sigma\gamma_j\|\le\sqrt{1+.032955845^2}$. Inverting the orthogonal transformation shows that these derivative inputs give exactly the R281 uncompressed first-order primitive trial in both physical rows before the displayed $B(0)$ term. Both $F_\sigma$ have zero mean. They are independent of $r$ in the label variables.

For a mean-zero $g$, $I U_\Phi g=P_0[(Ig)\circ\Phi]$. Use this first on the leading input, then on the constant $\nu IY$ in the first correction. The remaining multiplier obeys $\|C_\sigma-\nu\|_\infty\le .153033+37(.0251)+1.0251(1.08)$ by R281, including the reflected wave. Without dropping its mean, use $\|I U_\Phi[(C_\sigma-\nu)IY]\|_2\le\sqrt{1.03604}\|C_\sigma-\nu\|_\infty\|IY\|/4$. Thus $M<2.37$ on the complete original unit input, by inserting $q(0)>.92491262,\ n_g(0)>.99990668,\ |\nu|\le37$, minimum phase slope .96521, and R281's complete $r_1=1.419623,\ r_2=.000625460$. The endpoint at $a_1$ still requires the difference with the other inward piece before its original seam. Every scalar port and the positive coupling of that graph remain present. Neither the old R286 global seam sum nor two unrelated ordinary upper bounds are subtracted from (1).

## Source and receipt

**astra-fa7bea82-physical-strict-physical-waves.py**, 9339 bytes, SHA256 **2a5fa7d0d560587287d3ac52575f4fc419eb5ddfe58184b18adc0b4a55ade20d**. With the R316 Python 3.12.14 / NumPy 2.3.5 / python-flint 0.9.0 directed environment, use the R316 storage-only original-owner launcher followed by this file, the repository root and the admitted waist-input directory. Set OPENBLAS_CORETYPE=Haswell and OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=OMP_NUM_THREADS=1. The original 320-bit directed context verifies the original R316 input graph, both integral cubic descriptors and their whole 65/193 repair bounds, original canonical 7721-row payload 06fdb69708f63d27587fb91bb0760b50e23fa8d1719ed8b8903d8be6e922abe6 and 7728-piece overlay 1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f. The complete 531-byte stdout has SHA256 **081d0e0aad63b872ee1fa77ea36ee0f0e1b66557537049d3a4579fcf918e9323**. This target receives the unprimed, two-wave physical residual and its genuine exterior seams over the whole 3070-cell region. The previously completed R133 first-amplitude producers and R316 terminal scalar were not recomputed.
