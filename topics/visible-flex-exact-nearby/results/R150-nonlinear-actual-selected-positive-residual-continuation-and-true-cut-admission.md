# R150. Local solvability on a genuine positive residual segment at the selected far height

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved as an actual local forced positive family, with the original selected physical height.**

Fix the original positive metric, the true even nonmean moving root profile $P_{\perp} (Q_b)_2(a)$, and the true selected height as a function of the actual physical cut $c=.9$. Let $(g_b,r_{B,b},r_{C,b})$ be the three original nonlinear residuals at $Q_b$ in the conventions of [the nonlinear secant estimate](R150-nonlinear-true-positive-secant-energy-and-selected-height-uniqueness.md) (NS). In particular the volume residual is $(Q_b)_r-F(Q_b)$, and both regular data at $R$ are in the true physical angle. There exists $\varepsilon>0$ and a unique local family $T(t)$, $|t|<\varepsilon$, with
$$
 T(0)=Q_b,\qquad (g,r_B,r_C)(T(t))=(1-t)(g_b,r_{B,b},r_{C,b}).         \tag{1}
$$
The prescribed physical root does not move; its odd and mean values are outputs of the same solution. The selected nonmean $f_B$ is evaluated at each member's own admissible physical curvature cut. These are genuine entire-positive-section solutions of the displayed forced problem. There is a bound $C|t|$ on their distance from $Q_b$ in $C_r H^{11/2}_\phi$ and on the terminal $H^6$ difference. They are continuous in $C_r H^s_\phi$ for $s<11/2$ and in the raw weighted energy. The [complete original signed-moment receipt](../notes/2026-11-29-R150-complete-positive-primitive-actual-reception.md) proves $g_b\ne0$ on a strictly positive interval for the entire actual parameter bound. Hence the branch is nonconstant and strictly reduces all of its nonzero residual components for every $0<t<\min(1,\varepsilon)$. This is a local positive correction with a true infinite-dimensional boundary, not a proof that continuation reaches $t=1$. The argument below does not give a practical numerical lower for $\varepsilon$.

Use [UP](R150-nonlinear-uniform-full-positive-inverse-and-both-root-charts-on-a-true-neighbourhood.md), [SU](R150-nonlinear-subelliptic-full-positive-inverse-and-tame-angular-recovery-through-the-cut.md) and [the full regular endpoint estimate](R150-nonlinear-tame-physical-angular-inverse-through-the-regular-endpoint.md) (RE). Only the low ball, the subelliptic gain, the true physical boundary graph, and the differentiated sign RE.(2),(3),(6) are used. Applying a loss-free Banach inverse theorem in $H^6$ would not establish (1).

## A genuine nonlinear terminal chart and a temporary continuous cut extension

For an even nonmean moving terminal $y$ near $y_b=P_\perp(Q_b)_2(R)$, put $v=m+y$, $j=v/m$, $\theta=\phi+I(y/m)$, $Z=P_{\perp,\theta}[(1/v)\circ\theta^{-1}-C_{\rm ref}]$. Write $b=|D_\theta|^2 f_B$. The nonlinear terminal equation determining the independent scalar is
$$
              1/m=(C_{\rm ref})_0+c_0(Z,b)+r_C .
$$
This is the true mean relation used in NS.(2), with the fixed reference constant, including any fixed known offset in its value. At the original data it gives $m_b$. The derivative of its right-hand cap term in $m$ has absolute value $\le .00015(.03)$ by QN.23,31 on the genuine low ball; $|m_b|<7.001$. Equivalently the reciprocal fixed-point equation has local slope $<.001$. The scalar implicit function theorem, or the same contraction near $m_b$, gives a unique real $m=m(y,b,r_C)$. The actual nonmean $B$ is determined by
$$
 J_\theta B=-Q_\theta Z+d(Z,b)+r_B,\qquad U=v(B\circ\theta).
$$
The fixed reference odd component is zero. This nonlinear chart prescribes $(U,m+y)$ at the physical terminal for the stated data and includes the independent holonomy mean. The data $r_{B,b},r_{C,b}$ are exactly the values of these equations at the original selected $Q_b$.

Here and below only a neighbourhood of this original data is used. For $H^6$-near $y$, $H^9$-near $b$ and $H^8$-near $r_B$, the chart is continuous into $H^6$ at the original point, uniformly as those differences tend to zero. To verify this, the positive lower of $j$ and the identities for $1/v$ give the usual order-six chain rules for $\theta,\theta^{-1}$ with $\theta$ one derivative better than $v$. Compare composition first on fixed smooth original input, then on its $H^6$ difference with uniformly bounded coordinate changes. The true $d,c_0$ are holomorphic in their $A^0$ parameter balls with their actual one-$L^2$ direction module (QN.26--31). Up to six physical angular derivatives follow by real translation covariance and the chain rule. A product of parameter derivatives of total order at most six contains at most one order above three. Put that factor in the $L^2$ module and the others in $A^0$ by $H^4\hookrightarrow A^3$. Multilinear bounds with one $L^2$ factor and the remaining $A^0$ factors follow by Cauchy differentiation of the original bounded module operator on smaller parameter disks. This also proves the asserted continuous high dependence and all low differentiability used for finite smooth variations. The fixed $b_b$ is much smoother than $H^9$ by FHC.1, and $r_{B,b}$ has $H^8$ and higher finite regularity by the identical translation argument at the fixed smooth terminal trial. The volume $g_b$ belongs to $L^2 H^k$ for each finite $k$ by the original full support through 288. The actual radial dependence may be piecewise.

The cutoff-circle input set
$$
 {\cal K}=\{\gamma:\ \gamma\text{ even, nonmean},\
     \|\gamma/r_\gamma\|_{A^0}\le1/128,\
     \|\gamma/r_\gamma\|_{H^{8193}}\le2^{1048576}\}
$$
is closed and convex in the real even nonmean $L^2$: both bounds pass to $L^2$ limits by monotone finite-coefficient sums. Its Hilbert metric projection $P_{\cal K}$ is nonexpansive. Define the temporary return $\widetilde f(\gamma)=f_{\rm sel}(P_{\cal K}\gamma)$. FHC.1 integrated on straight physical segments in $\mathcal K$ gives $\|\Delta\widetilde f\|_{H^{23}}\le\omega\|\Delta\gamma\|_2$, $\omega=10^9 2^{-31223222}$. Every value itself is an original admitted far solution, with its original uniform $H^{2963}$ background control. This construction only provides a continuous auxiliary return for finite-dimensional homotopy. We show that the projection is the identity on all the final solutions of (1). The original $Q_b$ cut satisfies both bounds strictly by FHC.1.

## The Galerkin problems and their low a priori estimate

Let $P_N$ retain both real slots through $j=N$ and the independent even mean; take $N\ge288$. Write $h=T-Q_b$. Give the finite ODE
$$
       h_r=P_N[F(Q_b+h)-F(Q_b)-t g_b]
$$
the prescribed zero even nonmean root difference, with the $N$ odd and one mean root values free. Its smooth finite Cauchy flow is well defined up to ordinary continuation as long as the state stays bounded. At the actual cut read the full physical $\gamma(T(c))$ and use $\widetilde f(\gamma)$ in the preceding nonlinear terminal chart. Use $(1-t)r_{B,b},(1-t)r_{C,b}$. Match the terminal mean exactly and match its nonmean odd coordinates to $P_N U$. There are precisely $N+1$ remaining terminal equations. The unprojected terminal graph may have higher odd modes, while its even input and mean are precisely those of the finite flow at a zero of these equations.

Use an open neighbourhood defined by
$$
 M_6(h)=\|h\|_{L^2H^{6+1/6}}+\|h(R)\|_{H^6}
       +\sup_r\|h(r)\|_{H^{11/2}}+\|h_r\|_{L^2H^5}<\delta .
$$
Choose a fixed positive $\delta$ small enough for UP's three actual bounds and its cut low-coordinate bounds. By the preceding chart continuity, decreasing $\delta$ and the initial $|t|$ bound if needed also places the unprojected terminal graph within the $9\,10^{-10}$ endpoint allowance of UP. Indeed $y-y_b$ is small in $H^6$, the cut map $\gamma$ is locally Lipschitz to $L^2$ with constant $.11$ by FHC.1 along the moving chord, and hence $b-b_b$ is small in $H^9$. These are choices around the actual trial with strict positive room, independent of $N$.

At any zero in this neighbourhood the proof of NS applies to the comparison with the original trial. In the bulk $wS$ preserves every retained Fourier slot, so the Galerkin projection drops out of the signed test. At the terminal apply NS.(5) first to the unprojected genuine graph and then project its odd residual; the moving $y-y_b$ and mean are already finite. At the cut the auxiliary graph has precisely the same low Lipschitz bound as the original. The local high65 cut ramp estimate remains valid after projection by the same integration-by-parts argument as RE.(6). Thus NS.(1),(6) and its retained negative terminal square give
$$
      \|h\|_{L^2}+\|h(R)\|_2+\|h_2(c)\|_2+\|b-b_b\|_{H^9}
                             \le C_b |t| .                               \tag{2}
$$
Here and below $C_b$ may depend on the fixed, known trial and the displayed order, but never on $N,t$ or the individual zero. For the terminal even norm retain $.20w_RY^2$; the attached mean and odd trace follow from NS.(5). This estimate applies equally on $M_6=\delta$ whenever the same smallness conditions hold.

## Uniform sixth-order bound on the nonlinear equation itself

Put $Y=\partial_\phi^6 h$. The finite projected equation for $Y$ has the principal full differential $P_N A_TY$ at the actual current state $T=Q_b+h$. Its remaining volume forcing satisfies
$$
               \|\mathrm{forcing}\|_{L^2}
                    \le C_b(\|h\|_{L^2H^6}+|t|).                         \tag{3}
$$
For detail, $F(T)=d_T\partial_\phi T+\gamma(\Pi T_2)J_K\partial_\phi T+
\beta\,\mathrm{diag}(-1,1)T-\beta S_T T$ with
$S_T=T_1^2+KT_2^2,\ d_T=-\beta I S_T$ and the original fixed pairing $J_K$. In $\partial^k F(T)$ the only $k+1$ state derivative is the unchanged principal acting on $\partial^k T$. Subtract $A_T\partial^k T$ and compare with the same identity at $Q_b$. The term $(A_T-A_b)\partial^k Q_b$ costs $C_{k,b}\|h\|_{H^k}$ since the latter input is known and smooth. Every remaining difference is a sum of products containing an $h$ factor, each state derivative at most $k$. If a total of $k+1$ derivatives occurs, at least two different factors have a positive derivative, or a projected primitive removes one derivative. For positive derivatives of the drift use $\partial I=P_\perp$; undifferentiated primitives and means have bounded Fourier multipliers. In the convolution put the largest frequency into $H^k$ and any one remaining derivative into its separate bounded $A^1$ factor. To justify this redistribution when the total is $k+1$, either the largest-frequency index already has a complementary differentiated factor, or it has zero assigned derivatives, in which case the original positive derivatives are already complementary; leave one of those derivatives where it is. Moving the other powers to the largest frequency only increases the product bound in inhomogeneous weights. If a largest index is from $Q_b$, all indices are bounded by its fixed finite support and one $h$ factor is put in $L^2$. This proves the claimed $C_{k,b}\|h\|_{H^k}$ for every fixed $k\ge2$, allowing coefficients from $Q_b$ at arbitrary fixed orders. The term $P_N\partial^k g_b$ costs uniformly $|t|\|g_b\|_{L^2H^k}$. This is a nonlinear estimate specific to the actual polynomial bulk; it involves no $A^{k+2}$ norm of the unknown.

At the regular end the nonlinear graph gives the sixth-derivative inequality
$$
 \|J_\phi\partial^6 h_1(R)+p_T\partial^6 h_2(R)\|_2
 \le .0004\|\partial^6 h_2(R)\|_2+
                         C_b(\|h_2(R)\|_{H^5}+|t|),                     \tag{4}
$$
where $p_T=q_*/(-m)>1/8$. We give details of the derivative loss in this claim. Differentiate the *nonlinear* chart $U=v(B\circ\theta)$, using $Z=P_{\perp,\theta}[(1/v)\circ\theta^{-1}-C_{\rm ref}]$, six times. The only homogeneous sixth derivative on $v$ is exactly $B_6(T)\partial^6 v$ of RE.(2): the product prefactor contributes $(U/v)\partial^6v$, and pullback, inverse pullback and the actual $D_Zd$ contribute the displayed conjugated term there. Terms from six derivatives of the independent $b,r_B$ are kept among the affine data. RE.(3) gives the $.0004$ sign bound uniformly at this genuine chart. Subtract the same identity of the fixed original smooth chart. The difference of leading operators, tested on the known smooth $\partial^6 v_b$, costs $C_b(\|h_2(R)\|_{H^5}+|t|)$. Indeed the multiplier differences and the difference of $D_Zd$ on its holomorphic parameter ball are Lipschitz in the low $H^5$ differences. For either varying coordinate change on a fixed smooth input, integrate its angular gradient times the coordinate displacement. If the outer composition acts on the output of $D_Zd$, its $H^1$ bound on this smooth input is uniform by QN.30--31; the $L^2$ change under the displacement is bounded by this $H^1$ norm times the supremum displacement and the bounded measure changes along the coordinate chord.

For completeness the lower terms in this nonlinear differentiated chart are locally Lipschitz to $L^2$ in the $H^5$ distance on the present bounded $H^6$ ball, with smooth independent $b,r_B$. In a sixfold product or chain derivative their differentiated factors have total order at most six, each at most five after the separated leading term. At most one has order above three. Estimate it in $L^2$ and the others in $A^0$ for long operator inputs, or $L^\infty$ for raw products. To compare along a segment, varying one coordinate composition can cost one additional derivative on that high factor, at most six on the background, times the $C^0$ displacement. The original $H^6$ ball bounds it. More explicitly, use a path of $v,b,r_B$ between the two genuine chart inputs with $v_s=(1-s)v_b+sv$ and take $Z_s$ from this $v_s$; evaluating the same $B$ formula needs no mean equation at intermediate points. Its inverse-angle differential at order five can cost $\|\partial^6v_s\|_2\|I(\dot v_s-z_s j_s)\|_\infty$ plus terms controlled by $\|\dot v_s\|_{H^5}$, from RE's exact inverse-angle identity. At orders at most three it is controlled in $A^0$ by $\|\dot v_s\|_{H^5}$ using a further derivative and one-dimensional Cauchy--Schwarz. For lower terms involving $D^l d$, differentiate them either through one parameter increment or through one direction input. Cauchy applied to the bounded one-$L^2$ module supplies $D^{l+1}d$ with the remaining inputs in $A^0$. Differentiating an outside composition in angle can distribute the additional derivative among the existing factors; among total order seven at most one factor exceeds three. If it raises the unique high factor to order six, it is an undifferentiated-background term in the variation and the direction occurs only in the coordinate displacement. Equivalently this follows from the real translation product rule for the long operator. The fixed independent graph input $b$ stays in a bounded $H^9$ ball and its difference is $O(|t|)$ by (2); the known $r_B$ inputs have the same finite-order control. These rules cover all lower terms, compare them with the fixed background, and prove (4). Projecting its odd output keeps the same inequality on the actual finite solution.

Use interpolation at the terminal to absorb a further $.009\|\partial^6 h_2(R)\|$ from the $H^5$ term into the leading part, the remaining raw terminal norm being $O(|t|)$ by (2). Apply RE.(6) to $Y$ with (3),(4). The even derivative preserves the homogeneous root chart and has zero terminal mean. This gives
$$
 \|\partial^6 h\|_{L^2H^{1/6}}+\|\partial^6 h(R)\|_2
                \le C_b(\|h\|_{L^2H^6}+|t|).
$$
As in RE, interpolate the same-order volume term with the positive $1/6$ gain and the raw (2) to absorb it. The radial ODE bounds $\|h_r\|_{L^2H^5}$ by $C_b(\|h\|_{L^2H^6}+|t|)$ using the same product redistribution on the actual difference $F(T)-F(Q_b)$. The radial norm-square identity then gives the full supremum in the definition of $M_6$. Thus, uniformly in $N$,
$$
                              M_6(h)\le C_b'|t| .                        \tag{5}
$$

## Finite degree, all orders at the physical cut, and passage to the genuine problem

For $|t|$ sufficiently small that (5) is $<\delta/2$, no zero of the finite shooting map can reach $M_6=\delta$. For fixed $N$ the set of root coordinates and $t$ for which the flow exists to $R$ and $M_6<\delta$ is open. Its root coordinates are bounded by the norm at $a$, and a sequence in its closure cannot lose finite-time existence while its state remains bounded, by finite-dimensional ODE continuation. Thus ordinary Brouwer degree is invariant on these slices under the homotopy from $0$ to $t$ (equivalently use excision near the compact zero set in the product with the parameter interval). At $t=0$ the original finite solution $h=0$ is a zero, and (2) makes it the unique zero in the stated domain.

Its local degree is nonzero. For each fixed $N$, smooth dependence of the finite flow and smooth composition at the fixed positive Jacobian imply continuity in every finite angular norm of the cut profile near that original root datum. The strictly interior original $\gamma_b$ therefore puts those finite profiles in $\mathcal K$ on a possibly $N$-dependent neighbourhood. There the return is the actual differentiable selected graph of FHC/SHL. The differential of the square shooting map at this particular point is injective. Indeed a kernel vector gives the projected homogeneous linearized volume with zero even root data. The full normalized differential at the terminal is its original physical graph with only its odd output projected (no projection acts on the independent scalar). UP's signed energy and its finite-cut argument apply also to these Galerkin fields since their signed tests lie in the same Fourier slots. The genuine height derivative has $\||D|^2\dot f_B\|_2\le\omega(.11)\|\dot h_2(c)\|$, and the homogeneous cut inequality has $\|\dot h_2(c)\|\le115000\|\dot h\|_{L^2}$. The same strict absorption as NS gives $\dot h=0$, so all free root entries vanish. In finite equal dimension this is an invertible differential and gives local degree $+1$ or $-1$. Consequently each $N$ has a zero for every $|t|$ in the same small interval. No uniform bound on the ordinary finite Cauchy fundamental matrix is needed.

There is a separate high-order issue at the cut which $H^6$ continuation alone would leave open. Fix any even $n\ge2$ and a smooth radial $0\le\chi\le1$ supported strictly in $(a,R)$ with $\chi=1$ on a neighbourhood of $c$. Take $L=6n+1$ and test the true projected differential at $T$ on $Y=\chi^L\partial^n h$. Its two endpoint values vanish. The all-$n$ bulk product argument of (3) gives its $L^2$ source bound
$$
 C_{n,b,\chi}\bigl(\|\chi^{L-1}h\|_{L^2 H^n}+|t|\bigr).
$$
The cutoff derivative is included here: $L\chi^{L-1}\chi'$ costs only the same-order state on this window. Equation RE.(6) gives the physical $1/6$ gain for this field, uniformly in $N$. With $\vartheta=n/(n+1/6)$ one has $L\vartheta=L-1$. Fourier interpolation pointwise in $r$, then Hölder in $r$, gives
$$
 \|\chi^{L-1}h\|_{L^2H^n}
   \le \|\chi^Lh\|_{L^2H^{n+1/6}}^\vartheta
                         \|h\|_{L^2}^{1-\vartheta}.
$$
Adding the bounded zero/low frequencies to the differentiated estimate and using Young absorbs the higher weighted norm. From (2) it follows that $\|h\|_{L^2H^{n+1/6}}\le C_{n,b,\chi}|t|$ wherever $\chi=1$. The local equation bounds $h_r$ in $L^2H^{n-1}$ on that same interval by $C_{n,b,\chi}|t|$: distribute at most $n$ angular derivatives in the full polynomial difference $F(Q_b+h)-F(Q_b)$ as in (3). The radial trace identity gives
$$
                           \|h(c)\|_{H^{n-1/2}}\le C_{n,b,\chi}' |t| .  \tag{6}
$$
There are finitely many states per Galerkin cutoff, but the constants in (6) are independent of that cutoff. No high Sobolev estimate at the remote height is used for this local step.

Take $n=8196$. The low Jacobian on the actual cut is bounded below by $.986$ on UP and $v$ stays away from zero. By the finite chain and product rules the reciprocal and inverse-coordinate formula $\gamma=P_{\perp,\theta}[(1/v)\circ\theta^{-1}-\widehat C]$ is continuous into $H^{8193}$ at the fixed smooth cut when the input tends to it in $H^{8195}$. For example form all derivatives through 8193 with $(j^{-1}\partial_\phi)^k(1/v)$, compare to the fixed smooth original functions in moving coordinate, then change variable; the extra two derivatives dominate the $L^\infty$ factors and the moving-coordinate shift of every fixed test function. The same argument gives convergence in $A^0$. The original strict $A^0,H^{8193}$ margins of FHC.1 therefore give, after a further fixed shrink of $\varepsilon>0$, both original strict admissions on *every* finite solution just obtained. Thus $P_{\cal K}\gamma=\gamma$ there. There is no unknown high regularity condition imposed on the resulting branch.

For each such $t$, (5) gives subsequential convergence in $C([a,R];H^s)$ for all $s<11/2$: use the uniform $H^{11/2}$ supremum, the $L^2H^5$ radial derivative for equicontinuity, and compact angular embedding. Weak convergence supplies the remaining bounds of (5), including the terminal $H^6$ and bulk $H^{6+1/6}$. The same argument on the cut neighbourhood, or lower semicontinuity of the finite high norms in (6), places the limit strictly in $\mathcal K$ by the preceding chosen margins. The cap return converges in $H^{23}$ by its true low Lipschitz property, the nonlinear terminal scalar and odd graph converge at least in $L^2$, and their finite odd projections converge to this same full graph by strong convergence and density. Products, the two projections and the ordered primitive in the bulk converge distributionally by the strong angular convergence, giving the exact unprojected forced equation and the original root profile. The full-domain UP bounds hold by (5) and by shrinking the local interval once more if necessary. This proves (1) with precisely the original selected height.

NS uniqueness identifies all subsequential limits and gives continuity in $E_b$ as $t$ varies by its signed difference estimate on the actual returned data. Compactness of the above uniform $M_6$ bounds then gives the asserted strong lower-order continuity. The same proof, replacing $-tg_b$ by $-tg_b+s\,e_2$ with a fixed unit independent mean bulk direction, gives a local two-parameter family about the same original member; use $|t|+|s|$ in (2)--(6) and the straight finite-dimensional parameter homotopy. The $s$-curve is strictly nonconstant since its exact ordinary forcing differs. Along $s=0$ all three original residuals have exactly factor $1-t$. These statements concern true positive states with the original cut/outer feedback and an actual forced bulk. A numerical continuation radius reaching the unforced member, the correct full negative root data, two physical means and the single absolute world-frame/closure conditions remain necessary for the closed-surface problem.
