# Two clamped bending fields on a finite-width revolving collar

The reference is an annular graph $X=(r e_r,f(r))$. It is stationary and flat on $r\le2$. Write $s=\log(r/2)$. The useful interval runs from $s=0$ to $s=1/4$, hence its physical radial width is $2(e^{1/4}-1)>0.5680$. For each dyadic $\ell=2^{-n}/8$ use $s\in[\ell,2\ell]$ and $v=(s-\ell)/\ell$. Put $q=f'(r)$, $q_H=\gamma\ell^2$, $q_L=q_H\ell^2/128$. The normalized high and low plateaus agree for two profiles. The high and low plateaus have lengths $3/8$ each in $v$. The first intervening change, of length $1/8$, goes from $q_H$ to $q_L$, and the final change of length $1/8$ goes from $q_L$ to $4q_H$, the high level of the next larger layer. Set $\gamma=1/4$ for the direct transition and $\gamma=1/8$ for the balanced transition. The direct transition interpolates the two values of $Q=q/q_H$ with the weight described below. The second transition sets $Q-h L/Q=(2w-1)(h-L)$ with its unique positive root, where $h$ is the high endpoint (1 or 4), $L=\ell^2/128$, and $w$ rises with $Q$. In this latter case $|Q_v|\le 2(15/8)h/(1/8)$. The stated value $\gamma=1/8$ compensates that factor two before the physical height is defined. The weight is $P(t)=t^3(10-15t+6t^2)$ or its reversal, $0\le t\le1$, with its endpoint derivatives of orders one and two zero. Normalize $f(2)=0$. On the whole annulus $0<q\le1/64$ and $|dq/dr|\le15/16$. Indeed $\max|dq/dv|\le(15/8)4(\ell^2/4)/(1/8)$ in either profile, and $dq/dr=(dq/dv)/(r\ell)$ with $r\ge2$. Both the height and its first and second derivatives have the flat continuous extension at $r=2$.

The planar Hessian of the height has eigenvalues $dq/dr$ and $q/r$. Constant-slope radial continuation at $r=2e^{1/4}$ and constant height at $r=2$ therefore give a complete graph with globally Lipschitz gradient of constant at most $15/16$. Taylor's inequality along the horizontal line segment between any two points bounds the signed normal component of their chord by $(15/32)$ times its full squared length. Thus both tangent balls of radius $16/15$ are free of the whole graph; this includes pairs facing either edge of the actual collar. A different surface attached beyond an edge needs its own cross-piece proof.

For $m=2,3$ seek the real Cartesian velocity
\[
 V_m=U(r)\cos(m\phi)e_r-\frac{U(r)}m\sin(m\phi)e_\phi+H(r)\cos(m\phi)e_z.
\]
The angular infinitesimal metric vanishes identically. The other two coefficients vanish exactly when
\[
 U_r+q H_r=0,\qquad rU_r+(m^2-1)U+m^2 qH=0.
\]
Writing $k=m^2-1$, the $s$-equation on $(U,H)$ has coefficient $B(q)=\left(\begin{smallmatrix}-k&-m^2q\\ k/q&m^2\end{smallmatrix}\right)$. Its trace is one and $B^2=B$. In one layer put $z=U/(\gamma\ell^3)$ and $Q=q/q_H$. In the time $v$ the coefficient becomes
\[
 \begin{pmatrix}-k\ell&-m^2Q\\ k\ell^2/Q&m^2\ell\end{pmatrix}.
\]
At the next layer $z$ is divided by eight and $H$ is unchanged. The natural incoming cone is $|z|\le(m^2/8)|H|$. At a constant plateau the exact transfer is a multiple of this matrix added to the identity, with multiplier $(e^{b\ell}-1)/\ell$ for plateau duration $b$. On a ramp the verifier evaluates the first nine terms of the ordered integral series on 64 subdivisions and bounds the remainder in a diagonally scaled maximum norm. It encloses *all* scale parameters in each certified box. For $Q=w c+(1-w)\ell^2/128$, $c=1$ or $4$, the reciprocal factor is bounded by monotonicity in $w$ and $\ell$, with its exact plateau value $128$ when $w=0$. This handles the real limiting corner where both numerator and denominator tend to zero.

Here is an independent analytic construction of the clamped line, without assuming that a particular cone remains valid all the way to the outer edge. Write $U(a)=\left(\begin{smallmatrix}1&-a\\0&1\end{smallmatrix}\right)$ and $L(c)=\left(\begin{smallmatrix}1&0\\c&1\end{smallmatrix}\right)$. As $\ell\downarrow0$, the normalized transfer tends to $\operatorname{diag}(1/8,1)U(b)L(c)U(a)$. For the direct transition the constants are $a=7m^2/16$, $b=m^2/4$, $c=3k\,128/8$. For the balanced transition they are $a=107m^2/256$, $b=11m^2/64$, $c=59k\,128/128$. To compute these, use $0\le Q\le4$ and $0\le \ell^2/Q\le128$ for dominated convergence of the normalized interval coefficients, then continuous dependence of the linear system in $L^1$. In the balanced ramp the two limiting coefficients are supported on opposite half ramps; $\int_0^{1/2}(1-2P(v))\,dv=11/32$. The temporal order of the upper, lower and final upper shears is therefore the stated one.

Set $J=m^2/8$. For $|z|\le J|H|$, the limiting outgoing height has modulus at least $[c(a-J)-1]|H|$ and the magnitude of the outgoing slope $z/H$ is at most $[b+(a+J)/(c(a-J)-1)]/8$. For both $m=2,3$ and both profiles these are strictly greater than 32 for the height factor and strictly less than $J$ for the slope. By continuity these strict bounds hold on *every sufficiently small* dyadic scale. Start successively at arbitrarily small scales inside the cone, propagate outward to one fixed scale within this regime, and normalize its output height to one. Compactness gives a nonzero genuine limiting trajectory. The associated exact projective maps are contractions there: their determinants are $e^{\ell}/8$ and their slope derivatives are the determinant divided by the squared output height (for unit incoming height). Uniqueness of this natural cone line follows. Extend it to the actual outer radius by the ordinary invertible finite-interval transfers. Its full pair $(U,H)$ remains nonzero there. Cone propagation and the normalization $H(1/4)=1$ throughout the *whole specified width* require the additional all-scale test.

The convergent trajectory satisfies $|z|+|H|=O(\ell^5)$ throughout every sufficiently small layer using bounded in-layer transfer and the normalization at one fixed inner scale. The original height derivative is $H_s=kU/q+m^2H=O(\ell^4)$; differentiating again, $Uq_s/q^2=O(\ell^{5-4})$, since $q_s=O(\ell)$, $q\gtrsim\ell^4$ and $U=O(\ell^{5+3})$. All radial derivatives through order two thus vanish at the inner edge. Angular derivatives have the same limits. These are actual $C^2$ infinitesimal isometries extending by zero on the entire flat center disk.

## The threshold in slope contrast

Put $J(s)=\int_0^s q(v)\,dv$ for a positive slope and take $m\ge2$. Variation of constants in $U_s+kU=-m^2 qH$ gives $|U(s)|\le m^2 J(s)\sup_{0\le v\le s}|H(v)|$ for zero initial data. Consequently
\[
 |H_s|\le m^2\left(1+kJ(s)/q(s)\right)\sup_{0\le v\le s}|H(v)|.
\]
If $J/q$ is integrable near zero, Gronwall gives $H=U=0$. In a dyadic layer model with $c\ell^{p+\beta}\le q\le C\ell^p$ throughout each layer and $p>-1$, the contribution of a layer to $\int J/q$ is at most a constant times $\ell^{2-\beta}$. For $\beta<2$ the sum converges. Thus, within these uniform power bounds, a clamped nonzero bending requires at least the critical contrast exponent two. Exactly at two, failure of the integral test alone gives no bending field; one must establish the expanding cone for an actual profile.

## Physical price of the clamped field

With the orientation $N=(-q e_r+e_z)/a$, $a=\sqrt{1+q^2}$, use the convention $II=N\cdot X_{ij}$. At $\phi=0$ the normal component of the velocity is $(H-qU)/a$. The two diagonal entries of the first variation of the shape operator in the original orthonormal frame are
\[
 A=H_{rr}/a,\qquad B=\frac{(m^2-1)a U}{q r^2}.
\]
Indeed the material metric variation is zero, $U_r=-qH_r$ and the variation of the normal at this bearing is $-H_r(e_r+q e_z)/a$. Differentiating $rH_r=(m^2-1)U/q+m^2 H$ gives the exact relation
\[
 H_{rr}=\frac{(m^2-1)U}{r}(1/q)_r.
\]
At general bearing the variation matrix has diagonals $A\cos m\phi,B\cos m\phi$. Its mixed entry is $C\sin m\phi$ where
\[
 C=\frac{-[m+(m^2-1)q^2/m]H_r+
             [mH-(m^2-1)qU/m]/r}{a^2 r}.
\]
The verifier also bounds the full operator by $\max(|A|,|B|)+|C|$ across all layers, and retains actual interior witnesses for $|A|$ after fixing $H(1/4)=1$. This controls how representative the outer displacement is of the physical bending of the whole field.

For the balanced transition the inverse slope changes at a controlled rate along the same finite width. In scaled notation $R=\ell^2/Q$ and $d=(2w-1)(h-L)$,
\[
 Q=\frac{d+\sqrt{d^2+4h L}}2,\quad
 R=\frac{128}{2h}(\sqrt{d^2+4hL}-d),\quad
 R_v=-\frac{d_v R^2}{\ell^2+hR^2/128}.
\]
In particular $|R_v|\le(15/4)128/(1/8)$. The transformed radial curvature velocity is $(m^2-1)zR_v/(\ell^2r^2 a)$ with the layer normalization used above. The direct profile instead has $R_v=-\ell^2Q_v/Q^2$ and its elementary uniform bound loses two additional powers of $\ell$. Neither construction prescribes a nonlinear solution on a whole closed sphere. For the raw linear update $X+tV_m$, the exact metric residual is $t^2 dV_m^T dV_m$. At the outer edge $|\partial_\phi V_m|\ge m$ at $\sin(m\phi)=1$, so this uncorrected linear map alone needs $|t|\le10^{-3}r_{\rm out}/m$ to fit a one-part-per-million budget relative to the original metric.

The analytic result is a clamped infinitesimal bending on an actual annulus. It supplies a finite-width end condition for a separate global matching calculation. The earlier two-mode natural-tail construction and full-bridge matching use distinct profiles. [The two-mode bridge and its second-order tilt](R940-two-prescribed-angular-Dirichlet-modes-fit-on-a-short-physical-annulus-with-a-uniform-gap-to-every-other-mode.md) treat the matching problem on the central annulus. No same-metric closed motion or macroscopic nonlinear displacement follows from the existence of these velocity fields.

## All-scale return on the actual finite-width profiles

Run 47599040515, job 145922758114, artifact 15966580321, 2781 bytes, SHA256 `b544127f1509ae6ec27b7d7e63f6850780593f2b3122550065849b5422b0a655`, used the [directed all-scale transfer](../scripts/r940_bound_a_pair_of_clamped_infinitesimal_bendings_on_a_finite_width_thick_revolving_annulus_at_every_dyadic_scale.py). One interval in $\ell$ covered the entire $(0,1/8]$ for each row. Nine successive finite dyadic contractions enclosed the true outer slope of the infinite clamped solution. Its outer height is one. The physical radial derivative column is with respect to $r$.

| Profile | Mode | Layer height gain greater than | Outer $H_r$ | Interior $|H_{rr}|/a$ greater than |
|---|---:|---:|---:|---:|
| Direct | 2 | 154.9588 | $1.52\pm0.00349$ | 7713.59 |
| Balanced | 2 | 173.2404 | $1.53\pm0.00407$ | 664.78 |
| Direct | 3 | 718.9608 | $3.30\pm0.00762$ | 6634.50 |
| Balanced | 3 | 735.1755 | $3.36\pm0.00668$ | 635.76 |

The two balanced witnesses occur at $r\simeq2.39485566$. The direct witnesses occur near $2.52885422$ and $2.41187159$, respectively. The witnesses lower-bound the physical curvature derivative of each actual normalized field. Comparing different witnesses does not order the two unknown exact suprema. An outward whole-domain bound on those suprema, in the same row order, is $7.263\,10^9$, $326900$, $6.227\,10^{10}$, and $3135505$. These loose upper bounds include the untruncated infinite end. The Wronskian of any two physical solutions $(U,H)$ satisfies $W_s=W$; clamping both values to zero at $s=0$ forces $W=0$, so there is only one clamped line per specified mode. The normalized fields are not finite-amplitude isometries of a closed sphere.
