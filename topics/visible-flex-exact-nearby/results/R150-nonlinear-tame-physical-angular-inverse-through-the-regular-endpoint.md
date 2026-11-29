# R150. Finite-order tame inversion through the full physical regular endpoint, with the selected height

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved on the stated genuine background and actual endpoint domain.**

For each even $n=2,4,\ldots,20$ the complete positive differential on the [uniform genuine background domain](R150-nonlinear-uniform-full-positive-inverse-and-both-root-charts-on-a-true-neighbourhood.md) (UP) has the following global estimate, including both endpoints. Use any one homogeneous root chart of UP, no internal jumps, the original independent physical Robin and mean data $r_B,r_C$, independent incoming height variation $\dot f_B$, and actual ordinary volume data $f$. Set
$$
 L_j=\|f\|_{L^2_rH^j_\phi}+\|r_B\|_{H^j_\theta}+|r_C|
                 +\||D_\theta|^2\dot f_B\|_{H^j_\theta},\qquad
 K_n=1+\sup_{[a,R]}\|T\|_{A^{n+2}}
                   +\||D_\theta|^2 f_B\|_{A^n_\theta}.
$$
All coefficient norms here are real, and include the original selected background. If finite, they give
$$
 \|h_1\|_{L^2H^{n+1/2}}+\|h_2\|_{L^2H^{n+1/6}}
       +\|h(R)\|_{H^n}+\sup_{a\le r\le R}\|h(r)\|_{H^{n-1/2}}
                  \ \le C_n\,[L_n+K_nL_0].                              \tag{1}
$$
The constant does not depend on any high background norm. In particular $n=6$ recovers the full supremum $A^3$ norm of a nonlinear correction from the actual strong inverse. The exterior data concern the true physical angle. For selected height the same solution is used, with the $H^{23}$ return of FHC.1 controlling every $\dot f_B$ term above. No arbitrary order beyond that paid height window is inferred. The currently known approximate forcing and (1) alone do not put a zero-residual solution in UP.

## The true principal parts of differentiated exterior data

We use [QN.22--40](R144-supplement-actual-whole-positive-high-inverse-in-a-full-tail-neighbourhood.md), their [physical-coordinate formulas N.19--29](R133-supplement-final-regular-negative-window-and-height-ports.md), and [FHC.1](R149-supplement-selected-far-height-feedback-through-the-true-physical-cut.md). At $R$ write $u=T_1,v=T_2,m=\Pi v,j=v/m=\theta_\phi$, $Cw=w\circ\theta$, $H=\partial_\phi^n h_2(R)$, $b=|D|^2f_B$, $\dot b=|D|^2\dot f_B$. The true inverse-angle differential gives
$$
 C\delta C=-h_2/v^2+(v_\phi/v^3)I(h_2-zv/m),\qquad z=\Pi h_2 .
$$
Write $\delta Z=P_{\perp,\theta}\delta C$. The full long graph and the forward angle differential give
$$
 J_\theta\delta B=(-Q_\theta+D_Zd)\delta Z+D_b d\,\dot b+r_B,\qquad
 h_1=vC\delta B-uv C\delta C-u_\phi I(v C\delta C).
$$
Here $D_b d$ includes the previously normalized two inverse height derivatives, and $\delta C_0=D_Zc_0\,\delta Z+D_b c_0\,\dot b+r_C$. The scalar $z=-m^2\delta C_0$ remains in the undifferentiated physical trace. These are the original exact rows.

In an expression of differential order $n$ in a direction, write the top-order term with all $n$ derivatives on that direction. Multiplication has its usual coefficient, $C$ contributes $M_{j^n} C$, and $C^{-1}$ contributes $C^{-1}M_{j^{-n}}$. A moving primitive costs one direction derivative less. Thus $\partial_\theta^n\delta Z$ has leading term $-P_{\perp,\theta} C^{-1}(j^{-n}v^{-2} H)$. The projection is permitted because the left side is nonmean. The long operator has leading action $D_Zd\,\partial_\theta^n\delta Z$ in its own physical angle, as proved below. With $J^*$ the inverse on the nonmean pair and zero on constants, the leading homogeneous term of $\partial_\phi^n h_1$ is therefore
$$
 B_nH=\frac1m M_{j^{n+1}} C J_\theta^*(Q_\theta-D_Zd)P_{\perp,\theta}
              C^{-1} M_{j^{-n-2}} H+(u/v)H.                             \tag{2}
$$
The component $u/v$ comes from the true $-uv C\delta C$. The projected mean and the zero-mode actions have not been identified across coordinate systems. In particular, commutation of a general conjugated long operator with a moving angular derivative has not been assumed.

Here $1/8<p_*<1/5$, $q_*=-mp_*<1.5$, $|m|>5.8$, $\|D_Zd\|_2<.0012$ and $\|Q_\theta-q_*P_{\perp,\theta}\|_2\le2^{-512}$. The true Hilbert conjugation differs from $J_\phi^*$ by $<6\,10^{-7}$ on $L^2$ (the inverse Hilbert multiplier on nonzero modes is its negative; both extensions kill constants). The two composition norms are $<1.000001$. [OHR](R149-supplement-strong-physical-outer-residuals-and-complete-independent-right-hand-sides.md) at the selected member, plus the actual $9\,10^{-10}$ endpoint allowance of UP, gives $\|j-1\|_\infty<2\,10^{-9}$ and $\|u/v\|_\infty<10^{-8}$. Hence $\|j^{n+1}-1\|_\infty,\|j^{-n-2}-1\|_\infty<10^{-7}$ for all stated $n$. In (2) first change $Q_\theta-D_Zd$ to $q_*P_{\perp,\theta}$, then remove the two near-unit multipliers and apply the true Hilbert conjugation estimate. With each multiplier norm at most $1+10^{-7}$ the resulting inequality is
$$
                       \|B_n+p_*J_\phi^*\|_2<.0004.                       \tag{3}
$$
The estimate uses the ordinary-size $D_Zd$ once; its $H^n$ operator norm, which may be large, is not a leading coefficient. Even $n$ preserves the original reflected sector. No positive coercivity in a separate parity sector is used.

## Lower angular terms are tame on the actual low ball

We detail the estimates since arbitrary operator-norm differentiability of a coordinate composition would be false. Put $K=K_n$. First, $\|Z\|_{A^n_\theta}\le C_n K$. Indeed each derivative through $n+1$ of the actual $C_T=1/v$ in physical angle follows by applying $(j^{-1}\partial_\phi)^k$ in moving coordinates. Multiplication, the positive lower of $j,|v|$, and interpolation $\|v\|_{A^i}\le\|v\|_{A^0}^{1-i/(n+1)}\|v\|_{A^{n+1}}^{i/(n+1)}$ bound every term with total derivative count $k\le n+1$ by $C_n K$. The change of measure is bounded. Cauchy--Schwarz with $\sum_{4\mathbb Z}\langle k\rangle^{-2}<4$ yields the claimed $A^n$ bound. The fixed rotational reference is angularly constant. Consequently each $\|\partial^i Z\|_{A^0}$ and $\|\partial^i b\|_{A^0}$ for $i\le n$ is $\le C_n K^{i/n}$ by interpolation from the actual low ball of QN.25,28. The $i$th derivatives of $u,v,j$, their invertible reciprocals, and $u_\phi,v_\phi$ likewise have $L^\infty$ bounds $C_n K^{i/n}$, using the fixed low $A^1$ for the differentiated state and $A^{n+1}$ for its high end. Products of total order $i$ have the same exponent. These statements also hold after the adjacent measure change $C,C^{-1}$.

For $U=D_Zd$ or $D_b d$ the uniform $L^2$ module bounds on the two positive parameter balls and operator holomorphy were proved on the complete signed fourfold set in QN.26--31. Real angular translation covariance is exact. Differentiating the translated operator in the *physical* coordinate yields for every $k\le n$
$$
 \partial_\theta^k(Uw)=U\partial_\theta^k w+
       \sum_{i=1}^k {k\choose i}\,U_{[i]}\partial_\theta^{k-i}w,\qquad
                      \|U_{[i]}\|_{2\to2}\le C_n K^{i/n}.                \tag{4}
$$
In detail, $U_{[i]}$ is the $i$th real translation derivative of $U(Z(\cdot+s),b(\cdot+s))$ at zero. The chain rule is a finite sum of function-parameter derivatives applied to the positive-order derivatives of $Z,b$ whose orders sum to $i$. Cauchy on the previously verified radii $5\,10^{-11}$ and $9\,10^{-12}$ bounds each multilinear factor, using smaller equal subdisks if necessary. The preceding interpolation bounds prove (4). Real difference quotients, or first smooth data then their completion, justify the identity in distributions. The same calculus is valid for the two scalar operators to the physical mean; their translated output has zero derivative. In the differentiated calculation here that mean is already represented by the undifferentiated $z$ and by (QN.23). Formula (4) has not been applied directly to a moving-coordinate long operator.

In differentiating $C,C^{-1}$ by the ordinary finite chain rule, a term with $k$ derivatives left on the input has a coefficient whose derivatives of $j$ or $j^{-1}$ have total count at most $n-k$. This follows by induction, using $\partial(f\circ\theta)=jC\partial f$ and $\partial_\theta C^{-1} g=C^{-1}(j^{-1}\partial_\phi g)$. Multipliers and the ordinary derivative rule for $I$ give the same count. At derivative zero the primitive is bounded by $1/4$; at positive order $\partial_\phi^i I=P_\perp\partial_\phi^{i-1}$. This also covers a constant $z$ multiplying an oscillatory coefficient. Apply the product rule successively to the three physical identities above and use (4). Apart from (2), the homogeneous contributions are bounded by
$$
 C_n\sum_{k=0}^{n-1} K^{(n-k)/n}\|h_2(R)\|_{H^k}.
$$
For affine terms the analogous sum includes $k=n$, with inputs $\dot b,r_B$, plus any independent scalar already in the low trace. The nonmean physical projection has norm one; undifferentiated $J,Q$ are bounded multipliers and commute with physical derivatives. This proves the bounds for smooth directions without requiring derivatives of a pullback as a map between fixed $L^2$ spaces.

Hilbert interpolation and scalar Young give, for arbitrary fixed $\epsilon>0$,
$K^{(n-k)/n}\|w\|_{H^k}\le \epsilon\|w\|_{H^n}+c_{\epsilon,n}K\|w\|_2$ if $k<n$. The high affine terms are bounded by $C_n(\|w\|_{H^n}+K\|w\|_2)$. For the homogeneous trace, $\|w\|_{H^n}\le 2^n(\|\partial^n w\|_2+\|w\|_2)$, and the high derivative of its mean vanishes. Apply Young sufficiently far to absorb a further $.009$ of $\|H\|_2$. Equations (2)--(4) now prove the actual differentiated endpoint relation
$$
 \|J_\phi\partial^n h_1(R)+p_*H\|_2
 \le .01\|H\|_2+C_n\big[\|r_B\|_{H^n}+\|\dot b\|_{H^n}
             +K(\|h_2(R)\|_2+\|r_B\|_2+\|\dot b\|_2+|r_C|)\big].        \tag{5}
$$
The high mean of $\partial^n h_2$ is exactly zero. Its original low mode is independently controlled by QN.40. Estimate (5) is a signed-compatible bound on the full trace, rather than an assumption that the unbounded angular multipliers preserve the regular graph.

## Volume estimates with the actual differentiated endpoint

We extend the estimates in [the physical subelliptic proof](R150-nonlinear-subelliptic-full-positive-inverse-and-tame-angular-recovery-through-the-cut.md) (SU). Suppose a smooth or Fourier-Galerkin field $Y$ has homogeneous root conditions, zero differentiated terminal mean and
$\|J_\phi Y_1(R)+p_*Y_{2,\perp}(R)\|_2\le .01V+b_0$,
$V=\|Y_{2,\perp}(R)\|$. Here only $b_0\ge0$ is affine. The terminal symmetric flux is at most $-.20V^2+36b_0^2$: use $2p_*>1/4$, $b(R)<1/512$, then $2Vb_0\le .028V^2+(1/.028)b_0^2$. This sign holds without any assertion of a new terminal isomorphism. Use the $X,E,F,W$ of SU for this single $Y$, including $W=605E+100X+2F$. The unchanged weighted full energy now gives
$$
 .000016w_{\min}X^2+.20w(R)V^2\le2w_{\max}WF+36w(R)b_0^2 .
$$
In particular $X^2\le3.7\,10^{17}WF+1.9\,10^8b_0^2$ and
$V^2\le3.0\,10^{13}WF+180b_0^2$. In the separate high65 test the projected terminal relation has error $\le .01V+b_0$. Against its high terminal trace reserve $.24\|Y_{2,H}\|^2$, and Young bounds the remaining upper by $.002V^2+20b_0^2$. The independent low-to-high volume receiver is still $52.11X$. It follows that
$$
 E^2\le2WF+2(9/8)(52.11)X^2+.002V^2+20b_0^2
              <5\,10^{19}(WF+b_0^2)
$$
for nonzero right side. The radial dyadic proof of SU.(1)--(3) makes no terminal hypothesis. Consequently (squaring the three terms defining $W$ and solving the scalar quadratic)
$$
 \|Y_1\|_{L^2H^{1/2}}+\|Y_2\|_{L^2H^{1/6}}+V
                                  \le10^{27}(F+b_0).                    \tag{6}
$$
For example $W^2\le 6\,10^{25}(WF+b_0^2)+12F^2$. Identical bounds hold for every finite Fourier-Galerkin projection of the volume equation. Its symmetric test commutes with the projection, and in the dyadic argument the projected transport, applied to a projected field, has the same integration-by-parts and commutator bounds.

Write $A_T$ for the actual bulk generator. For even $n$ the uncompressed constant-angle principal commutes with $\partial^n$. The elementary differentiated bulk estimate is
$$
 \|[\partial_\phi^n,A_T]h\|_{L^2}
       \le D_n(\|h\|_{L^2H^n}+K_n\|h\|_{L^2}),                         \tag{7}
$$
without a radial derivative of $T$. For $d_T\partial_\phi$, each term has $i\ge1$ derivatives on $d_T$ and $n+1-i$ on $h$. Because $\partial_\phi d_T$ is a projected product of two state factors, with uniformly bounded low $A^0$, its derivatives of order $i-1$ cost at most $C_n K_n^{(i-1)/n}$ by the same angular interpolation. All other terms of UP.(2) are products, constant-mode projections and the same order-zero bounded primitive with coefficients made from at most two copies of $T$ and one $\partial_\phi T$. Coefficient derivatives of total degree $i$ cost $C_n K_n^{i/n}$ using the uniformly bounded $A^1$ of the background. Every ordered operation, including the intermediate projected primitive, is bounded on $L^2$ in this expansion. Distribute the remaining derivatives to $h$ and apply $K^{(n-k)/n}\|h\|_{H^k}\le \|h\|_{H^n}+K\|h\|_2$. Integration proves (7).

Consider the ordinary Galerkin solution on $|j|\le N$ with the same root chart, the true projected normalized end graph, and the exact independent mean. More explicitly, with its finite supported terminal even input, solve the true full endpoint graph (including the attached scalar and affine physical data) and project only its nonmean odd output. The homogeneous flux still has UP's sign since the finite even trace pairs only with that projection. This finite first-order mixed problem has index zero by counting root and terminal rows, and its homogeneous uniqueness is the full signed estimate restricted to the cutoff. Thus its inhomogeneous solution exists. The low affine rows obey QN.37 and 40, namely normalized Robin errors at most $8(.000134\|\dot b\|+\|r_B\|)+9(.00001675\|\dot b\|+|r_C|)$ and mean error at most $.000822\|\dot b\|+49.012|r_C|$ in addition to the homogeneous true rows. The same flux/Young bound, this time retaining the independent mean with $q(R)<.081$, gives uniformly
$$
                 \|h_N\|_{L^2}+\|h_N(R)\|_2\le10^{21}L_0.               \tag{8}
$$
For instance the terminal upper is $-.2V^2+10^5(\|\dot b\|+\|r_B\|+|r_C|)^2$ using $|z|\le .000219 V+.000822\|\dot b\|+49.012|r_C|$. Combine with $.000016w_{\min}X^2$ and $2(9/8)w_{\max}X\|f\|$ to obtain (8), using $w_{\min}>3.55\,10^{-13}$, $w_{\max}<1.041$, $w(R)/w_{\min}<84$.

Now set $Y=\partial_\phi^n h_N$. Each original homogeneous root chart is diagonal by Fourier slot, including the original stable relation and its finite even coordinates, and even $n$ preserves its parity. Its terminal mean vanishes. At $R$ the derivative of the projected graph has (5) since projecting its odd output commutes with $J_\phi,\partial_\phi^n$ and is contractive. To see (5) applies before projection, the finite even trace is smooth, and the actual attached $z$ enforces that the direct inverse-angle formula reconstructs precisely the true curvature-direction profile with its correct mean. Equations (2)--(4) then give the asserted full odd regularity under the stated finite background norms. In the volume the Galerkin projection commutes with $\partial^n$ and the differentiated forcing is bounded by (7) and $\|f\|_{L^2H^n}$. Thus (5),(6),(8) show, for $U_N=\|\partial^n h_{1,N}\|_{L^2H^{1/2}}+\|\partial^n h_{2,N}\|_{L^2H^{1/6}}+\|\partial^n h_{2,N}(R)\|_2$,
$$
 U_N\le C'_n[L_n+K_nL_0+\|h_N\|_{L^2H^n}].
$$
Crucially this last same-order norm has coefficient independent of all high background norms. Angular interpolation with the extra $1/6$ gain gives for any $\varepsilon>0$
$$
 \|h_N\|_{L^2H^n}\le\varepsilon U_N+c_{n,\varepsilon}\|h_N\|_{L^2}.
$$
This also follows immediately by splitting at any frequency $K_*$ for which $2^n K_*^{-1/6}\le\varepsilon$. Absorption followed by (5) now bounds the full odd terminal derivative as well. This proves the claimed bulk and exterior part of (1) uniformly in every angular cutoff. No actual state has been assumed to have finite Fourier support.

For precision, one possible finite choice of constants in (1) is deliberately large. Set $c_0=10^{30}$, $c_{i+1}=(1000c_i)^{1000}$ and take $C_n=c_{2000}$ for all the ten displayed orders. Here is a counting verification of this coarse ceiling. Keep empirical low constants, scalar inverse lower bounds and the reciprocals of the two Cauchy radii $<c_0$. At a multiplier, reciprocal, measure change, or composition node, keep each of the derivative estimates of order at most 21 after factoring out the indicated power of $K$. The product derivative adds at most $2^{21}$ terms; chain and reciprocal rules at most $22^{22}$ terms of at most 43 previous factors (including reciprocal powers). Thus one update of $c_i$ bounds the whole list at that node. In the holomorphic-translation step the extra factors are bounded by $21!(42/(9\,10^{-12}))^{21}$ times the same product of at most 21 previous norms, also within one update. Giving each ordinary product, sum, projection, primitive, coordinate or long operator in (2), (4), (5), (7) its own update, even after expanding the five bulk terms of UP.(2), requires fewer than 500 nodes: the two compact angular-coordinate identities, two physical rows and each of the five bulk terms separately use fewer than 40 nodes including their constituent $T,T_\phi,j,v^{-1}$ and mean factors. The two applications of interpolation/Young at (5) cost at most the previous bound to power $2n+2$ times $(10^5\,2^{2n})^{2n+2}$, within two updates each. The $10^{27},10^{21}$ at (6),(8) are paid by the next sum and product. The last cutoff interpolation can take $K_*=(2^{n+2}(1+C'_n))^6$ and pays at most $(2K_*)^n$, within another update for $n\le20$. Fifty further updates suffice for all sums and trace bounds below. This ceiling is not intended as an entry criterion at the selected residual.

Weak compactness of these bounds gives a full solution with its true boundary and volume rows: test against each fixed Fourier/radial test, integrate by parts in the drift, and pass the bounded coefficient, finite-to-infinite mean and terminal graph operators by adjoint testing. The bounded radial derivative follows immediately from the equation in $L^2H^{n-1}$, uniformly: the transport and the constant-angle pair cost one unknown derivative, and at coefficient-derivative order $i$ all terms are bounded by $C_nK_n^{i/n}\|h_N\|_{H^{n-i}}$, hence by the already estimated $\|h_N\|_{H^n}+K_n\|h_N\|_2$. The source contributes $\|f\|_{H^{n-1}}$. This gives the actual distributional trace at both endpoints in the limit. The limit lies in the ordinary original graph realization (in particular it has higher than the required mixed trace regularity and $H^{1/3}$ forcing), and UP uniqueness identifies it with the very same strong inverse. The elementary identity for $\|h(r)\|_{H^{n-1/2}}^2$ bounds its variation by $2\|h\|_{L^2H^n}\|h_r\|_{L^2H^{n-1}}$ from any point of at-most-average norm. This finishes (1) on the closed physical interval.

Independent root profiles and displacement jumps may be restored by actual prescribed smooth lifts, adding the lift itself and its full forced equation with the same boundary data. For example, in the full even root chart a smooth radial cutoff equal to one near $a$ and zero before $R$ lifts arbitrary even nonmean input in its own component; its differentiated volume source costs at most one additional angular derivative. This does not prescribe the otherwise free root mean or the odd output of that same solution. For the selected height, first solve the complete UP return. On its actual SCAP.3 domain the true fixed background $b$ has the full required $A^n$ bounds from FHC.1's $H^{2963}$ input. The affine direction satisfies
$$
 \|\dot b\|_{H^n}\le \||D|^2s_f\|_{H^n}
       +10^9\,2^{-31223222}\,[.11\|h_2(c)\|_2+\|g_{\rm dir}\|_2],
                         \qquad n\le20 ,
$$
using $D f:L^2_{\theta,\perp}\to H^{23}$ and the actual inverse-angle/mean term in $G$. The cut on the right is precisely the already solved low return. Thus (1) is a global finite-derivative tame estimate for the selected regular problem whenever its genuine input profile is admissible. It does not replace SCAP.3's separate $H^{8193}$ condition for the unknown cut in a nonlinear iteration. The remaining actual signed correction, full waist matching and sum of nonlinear iterates remain separate.
