# R881. A finite-amplitude, periodically marked middle surface through the first unit-speed fold of the R877 bridge

## 1. The marked circle in the actual material

Use the fixed R877 angular-bridge material identified in R878 §6, with true meridian arclength $s$, radius $D$, $U=D_s$, $A=D_{ss}$, $dx=ds/D$ and $B=-D A$. The material radius at the hard Enneper circle is $D_h=T(1+T^2)$, $T=3/4$. On the left transition, $s\in[7/25,43/100]$, the cubic $U$ decreases from $U_->1.49$ to $-3/4$. Denote the unique point where $U=1$ by $s_*$, its radius by $D_*$, and let $\tau+\tau^3=D_*$. These are exact source parameters. A numerical bracket for either root must enclose this unique value.

The following true coarse bounds suffice. On the initial length $.28$ the actual acceleration never exceeds $.8$ in absolute value, by $4\rho/(1+\rho^2)^3\le4T/(1+T^2)^3<.8$ for $\rho\ge T$. Hence $U_-<1.95$, $D_-<1.69$, $|A_-|<.8$. On the left transition $D<1.69+.15(1.95)<2$ and $|U|<2$. Its derivative satisfies $|A|\le1.5(1.95+.75)/.15+.8<28$ from the cubic and $|(x(1-x)^2)'|\le1$. Throughout that interval $|B|<56$. The distance in $s$ from $s_*$ to the left endpoint exceeds $.49/28$ and to the right endpoint exceeds $1.75/28$. The radius has increased strictly up to $s_*$, hence $T<\tau<1$.

Take the complete marked Enneper latitude
\[
 \Gamma(\phi)=F_E(\tau e^{i\phi}),\qquad
 F_E(\zeta)=(\zeta-\bar\zeta^3/3,\Re\zeta^2).
\]
No fit, rigid displacement or angular phase is taken in this prescription. It is an actual simple regular 3D curve with $|\Gamma_\phi|=D_*$; injectivity of the horizontal map on the disk of radius $\tau<1$ follows from the perturbation of identity having Lipschitz constant $\tau^2<1$. Write $T_0=\Gamma_\phi/D_*$, $u=(1+3\tau^2)/(1+\tau^2)>43/25$, $v=2\tau/(1+\tau^2)\le1$, $e=-v\cos2\phi$, $q_E=-v\sin2\phi$. In the oriented Enneper frame $T_{0,\phi}=-uP_E+eN_E$, $P_{E,\phi}=uT_0+q_EN_E$. Thus $\kappa^2=|T_{0,\phi}|^2=u^2+e^2$. Define the Frenet vectors $n=T_{0,\phi}/\kappa$ and $b=T_0\times n$, and set
\[
 c_*=\sqrt{\kappa^2-1},\qquad
 P_*=(-n+c_* b)/\kappa,\quad N_*=(c_* n+b)/\kappa .
\]
Then $P_*\times T_0=N_*$, $T_{0,\phi}=-P_*+c_*N_*$, and $q_*=P_{*,\phi}\cdot N_*$. To evaluate this last derivative use
\[
 q_*=q_E+(e/c_*-u)e'/\kappa^2 .                                    \tag{1}
\]
Indeed writing $P=-\cos\beta\,n+\sin\beta\,b$ gives $P_\phi\cdot N=\beta'-n_\phi\cdot b$. The base angle is $\arctan(e/u)$ and the new angle is $\arctan c_*$, each using a single real branch. Their difference in derivatives gives (1). Finally $a_*=(q_*^2+B_*)/c_*$, $B_*=B(s_*)$. In our notation $a=b_{xx}/D,\ q=b_{x\phi}/D,\ c=b_{\phi\phi}/D$. In particular $c_*$ exceeds $1.39$ at every real mark; a rotational circle at $U=1$ would have $c=0$. At a curvature axis the height of the real curve is $\pm\tau^2$, and a whole revolution cannot carry its nonplanar image to a Euclidean circle.

## 2. An explicit nonzero two-sided width

Use the Fourier norm $|f|_\rho=\sum_j|\hat f_j|\exp(\rho|j|)$, with sum norms for pairs. The real positive square root in §1 has a unique analytic continuation in the strips we use. For $\rho_1=1/5$, write $c_*^2=(u^2-1+v^2/2)+(v^2/2)\cos4\phi$. In the binomial series, the ratio of the nonconstant part to the constant is at most $v^2 e^{4/5}/[2(u^2-1+v^2/2)]<.46$; use $v\le1$, $u>43/25$. The absolute sum for the positive one-half power at ratio $r$ is $2-\sqrt{1-r}$. For the inverse one-half power it is $(1-r)^{-1/2}$. The same geometric series for $\kappa^{-2}$ and $|\sin2\phi|_{\rho_1}=e^{2/5}$ give
\[
 |c_*|_{\rho_1}<3,\quad |1/c_*|_{\rho_1}<.87,\quad
 |\kappa^{-2}|_{\rho_1}<.43,\quad |q_*|_{\rho_1}<6 .
\]
For instance $|1/c_*|\le[u^2-1-(e^{4/5}-1)/2]^{-1/2}$, and $|q_*|\le e^{2/5}+(e^{2/5}\cdot .87+2)2e^{2/5}\cdot .43$. At $\rho_0=1/10$ the derivatives of $c_*,q_*$ have norms below $12,23$, respectively, since $\sup_{j\ge0}j e^{-.1j}\le10/\mathrm e$.

Solve the full real Codazzi equations (R878 §3)
\[
 c_x=q_\phi+U a,\qquad
 q_x=-(a/c)c_\phi+(2q/c)q_\phi-Uq,\qquad a=(q^2+B)/c.             \tag{2}
\]
Here it is the entire nonconstant pair $(c_*,q_*)$ that is subtracted to define the perturbation $z$. On the ball $|z|_\rho\le.18$, $\rho\le.1$, one has $|1/c|_\rho<1.1$, $|q|_\rho<6.18$, $|a|_\rho<1.1(6.18^2+56)<104$. The absolute sum of terms linear in angular derivatives of $z$ in (2) is at most $141|\,|\partial_\phi|z|_\rho$. The remaining true terms, including the derivatives of the nonconstant initial data, are bounded by
\[
 23+2(104)+1.1(104)(12)+2(1.1)(6.18)(23)+2(6.18)<1950 .
\]
Use $\rho=.1-142|x-x_*|$ on either side. The upper derivative of the norm of $z$ is at most $1950$ in either outward time. For $|x-x_*|\le h=2^{-14}$, one has $1950h<.12$ and $\rho>.091$. The intervening $s$-distance is at most $2h$, inside the actual left-transition material by the bounds of §1. No width is lost at the crossing $U=1$ itself.

One rigorous construction is Fourier Galerkin in $z$ with zero initial values, retaining the exact base $(c_*,q_*)$ in products and the two radially varying coefficients. All truncations have this same invariant ball with spare radius. The derivative is continuous in a smaller strip, uniformly bounded there by the available width, so compactness of the individual modes and the exponential tail bound produce an actual solution of (2). Differences in a strip reduced by an extra $.02$ use its reserve for the derivative of the second solution in the coefficient difference, giving an ordinary bounded zero-order Grönwall term. This also proves convergence of the approximants in the smaller strip, by bounding the omitted projected modes there, and uniqueness in the indicated bounded-strip class. The same estimates tolerate sufficiently small changes of the analytic initial loop satisfying its true periodic world constraints, with recalculated initial derivatives. The present positive width already applies to the exact displayed loop without such changes.

## 3. Exact world development, inner chords and the outstanding two joins

Starting at $x_*$ with the actual $\Gamma,P_*,T_0,N_*$, perform the periodic radial ODE of R878 §3 with these $a,q,c$. At the initial circle its three angular frame equations hold by construction, including $N_{*,\phi}=-q_*P_*-c_*T_0$. Also $\Gamma_\phi=D_*T_0$. Commutation of the frame equations is (2) and $ac-q^2=-U_x$. Orthogonality, all three periodic position components, and the exact three metric entries follow by radial uniqueness. The actual Cartesian data for a subsequent solver are
\[
 F,\;F_s=P,\;F_\phi=DT,\;
 F_{ss}=aN/D,\;
 F_{s\phi}=UT+qN,\;
 F_{\phi\phi}=D(-UP+cN).
\]
Compose these with the same true $s(t)$ when changing the positive material label. Both sides of the collar have these actual two-jets. Its principal curvatures at any point are the eigenvalues of the real symmetric matrix $D^{-1}\left(\begin{smallmatrix}a&q\\q&c\end{smallmatrix}\right)$. Its tube and outside mixed chords require a physical test. The developed surface is a smooth immersion on the whole width. The curve at its center is regular and embedded; mutual injectivity of points in an annular neighborhood follows by a tubular neighborhood of the curve and compactness, so it is embedded on some positive two-sided subwidth. A quantitative lower bound for that subwidth is a separate issue if one uses the full $h$ for an embedding certificate.

For every actual $\phi$, the curve $r\mapsto F_E(re^{i\phi})$ from $T$ to $\tau$ already joins the correct position on the hard disk to the correct position on $\Gamma$ in the same world frame. Its true length is $\sigma_E=\tau+\tau^3/3-T-T^3/3$. On the first $.28$ of the R877 material its acceleration is no larger than the true Enneper acceleration at the same arclength, with strict inequality on a positive-length subinterval. Integrating twice gives $D<D_E$ and $U<U_E$ at its right end. Thereafter up to $s_*$ actual $U$ decreases while the Enneper slope increases. Thus $D_*<D_E(s_*)$ and monotonicity of the Enneper radius gives $\sigma_E<s_*$. Every same-label inner-to-middle Euclidean chord admits a strict material length margin. The actual tangent at the new end is $P_*$ and generally differs from the Enneper transverse tangent; positional slack alone does not pay the full joining conditions.

The R871 genuine perturbed inner disk on the R877 Enneper interval retains the inner marked Cauchy datum for its next exterior. R878 gives the other genuine nonaxisymmetric component up to the marked outer holding rim and a more distant outer cut with arclength slack. The present central solution is available as a third, finite-amplitude physical starting field in that same material. To obtain a single closed realization one must still continue or solve the intervening material while matching the complete periodic position and transverse frame in one world registration, then verify the full-shell metric, reach and displacement throughout the prescribed interval. A deformation obtained by changing these radial coefficients would be a different input.

## 4. The natural middle curve fails the required tube; a different exact family of middle data

The material-only R877 native gives $1.67<D_-<1.68$, $1.75<U_-<1.77$, $-.60<A_-<-.58$, by comparing its recorded integer endpoints to these rationals with denominator $2^{88}$. In the left cubic, $U_L(.34)>1>U_L(.40)$. On this subinterval $H'=6x(1-x)\ge6(.34)(.66)$ and $|A_-(1-x)(1-3x)|<.12$, so $-A_*>22.3$. Also $D_*>1.67+.15(.34)> .92+.92^3$ and $D_*<1.68+.15(.40)(1.77)<.95+.95^3$, hence $.92<\tau<.95$ and $D_*<1.79$.

At $\phi=\pi/4$ one has $e=0$, $c_*=\sqrt{u^2-1}<1.68$ and $|q_*|=v(1+2/u)>1.98$. The maximum principal curvature is at least its radial diagonal
\[
 {a_*\over D_*}={-A_*+q_*^2/D_*\over c_*}
  > {22.3+1.98^2/1.79\over 1.68}>14.57.
\]
The two actual, opposite labelled diagonal points of $\Gamma$ have distance $2(\tau+\tau^3/3)>2.35$. Therefore even before adding the stationary body an admissible curvature would have to be smaller than $1/(.03\cdot2.35)<14.19$. Here the displayed diameter belongs to the actual shell containing this particular circle as its reference configuration $F_0$. Its lower bound gives the preceding exclusion for the requested relative tube of that reference shell. A later configuration would require its own comparison with the fixed $D=\operatorname{diam}F_0$. There is also a fixed-radius conclusion independent of that comparison. Indeed $U_L(.35)\ge1.75-2.50H(.35)-.09(.35)(.65)^2>1.032$, so $.35<y_*<.40$, $6y_*(1-y_*)\ge1.365$ and $|A_-(1-y_*)(1-3y_*)|<.078$. Thus $-A_*>2.50(1.365)/.15-.078=22.672$ and $(22.672+1.98^2/1.79)/1.68>14.79>1/.068$. The same prescribed circle consequently fails a fixed tube of radius $.068$ in any configuration that contains it. It remains an exact local isometric immersion. The local existence conclusion and the physical obstruction apply simultaneously.

Here is a family of alternative exact Cauchy data on the **same** R877 metric. It keeps the low spatial harmonics of the hard Enneper edge while supplying the extra circumference by controlled, integral-frequency changes in its tangent. In the original world frame let $(P_h,T_h,N_h)$ be the hard orthonormal frame, $T_h=F_{h,\phi}/D_h$. For $0<\lambda<1$ set $\delta=\sqrt{1-\lambda^2}$, take an integer $m>3$, and choose a true phase $\beta$. Set
\[
 S=\lambda T_h+\delta\{\cos(m\phi+\beta)P_h+\sin(m\phi+\beta)N_h\},
 \quad \widetilde\Gamma=C+D_*\partial_\phi^{-1}S.                  \tag{3}
\]
The primitive has zero angular mean, and $C$ is an actual world translation to be kept in every mixed test. All three base-frame columns have frequencies at most three, the hard tangent has zero mean, and therefore the vector $S$ has zero mean. Its length equals one exactly by orthogonality. Thus the circle in (3) is genuinely periodic with material speed $D_*$ for every parameter choice, not just on a sample grid. At $\lambda=D_h/D_*$ the primitive of the low term equals the hard edge itself. The true differences in position then consist of the explicitly integrated higher terms and $C$.

With $k^2=S'\cdot S'>1$ pointwise let $n=S'/k$, $b=S\times n$, $c=\sqrt{k^2-1}$, $P=(-n+cb)/k,\ N=(cn+b)/k$. The actual angle derivative of the Frenet plane and the derivative of the prescribed tangent split give
\[
 q={S'\cdot S''/c-(S\times S')\cdot S''\over k^2},\qquad
 a=(q^2-D_* A_*)/c.                                                \tag{4}
\]
Where the minimum of $k^2-1$ is positive the analytic $c,q$ have a common positive strip. The proof of §2 with their actual strip norms gives a positive two-sided annulus. Each alternative needs its own simple-loop check, curvature eigenvalues, inner material chord lengths, actual stationary-bottom clearance, and the ordered normal-ball tests. An a priori upper bound on all three Gram entries is not a consequence of checking only the arclength of a trial connector.
