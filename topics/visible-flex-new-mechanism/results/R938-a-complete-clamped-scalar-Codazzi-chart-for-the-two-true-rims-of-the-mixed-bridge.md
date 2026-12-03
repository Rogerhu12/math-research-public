# A complete fixed-end Codazzi potential on the returned mixed meridian bridge

**Status: proved as an exact parametrization and conditional geometric reconstruction. The returned parent material is excluded from the thickness target by the separate signed-height theorem; its old fixed-parameter numerical solver is not launched.**

On the material annulus $[A,B]\times(\mathbb R/2\pi\mathbb Z)$ write $g=dt^2+p(t)^2du^2$. The lower physical shoulder and the off-axis spindle fix all three entries of the second form at both boundaries. This result parametrizes **every difference between two Codazzi fields with those six traces** in the half-turn and mirror symmetry sector used for the mild waist. It leaves one scalar strong Gauss equation. It also identifies a physical seam observable sensitive to failures of that equation on the annulus.

## The exact scalar coordinate

Take $p>0$ of class $C^4$ and put $a=p'/p$, $c=pp''-(p')^2$. Suppose $4+\min c>0$. In the ordered angular and meridian orthonormal directions $(p^{-1}\partial_u,\partial_t)$ let $(l,m,n)$ denote the entries of the second form. Put $L=pl$, $M=p^2 m$, $N=pn$. With $L,N$ even and $M$ odd in $u$, all three of period $\pi$, the two Codazzi equations and the Gauss equation are respectively
$$
 M_t=N_u,\qquad L_t=p^{-2}M_u+aN,\qquad
 F:=LN-p^{-2}M^2+pp''=0.                                    \tag{1}
$$
Indeed the two nonzero Christoffel types for this material coordinate pair are $\Gamma^u_{tu}=p'/p$ and $\Gamma^t_{uu}=-pp'$. Inserting $b_{uu}=p^2l$, $b_{tu}=pm$, $b_{tt}=n$ gives the first two equations. The intrinsic curvature is $-p''/p$.

Fix any particular Codazzi field with the prescribed ends. For a correction, the nonconstant angular Fourier modes are given exactly by
$$
 T=-\partial_u^2+c(t),\qquad \Psi=Tz,\qquad
 V=p^2(z_t+c'T^{-1}z),\qquad
 \delta L=aV-\Psi,\quad \delta M=V_u,\quad \delta N=V_t.     \tag{2}
$$
Here $z$ is mirror-even, has mean zero and satisfies $z=z_t=z_{tt}=0$ at each end. The angular inverse is taken solely on modes $k=2,4,\ldots$, with positive denominator $k^2+c$. For smooth data each derivative needed in (1) is interpreted classically when it exists. For the exact parametrization it suffices to use smooth fields and $p$ and then the formulas also hold distributionally whenever the displayed fields and boundary traces exist. In particular $C^4$ regularity of $p$ suffices for (2) to define the continuous corrections from a smooth potential.

Since $T$ commutes with $u$ derivatives, $\Psi_t=TV/p^2$. Consequently
$$
 (aV-\Psi)_t=aV_t+(a'-c/p^2)V+p^{-2}V_{uu}=aV_t+p^{-2}V_{uu}.
$$
This proves the second Codazzi equation, and the first follows from equality of mixed derivatives. The three clamped conditions give $V=V_t=\Psi=0$ identically along both boundaries, including the tangential derivative $V_u$ there.

For the converse, start with the mean-free part of any zero-trace Codazzi correction and set $V(t,u)=\int_A^t\delta N(s,u)ds$. The first equation and the lower trace give $V_u=\delta M$. At $B$, $V_u=0$, and the angular mean of $V$ is zero, so $V(B)=0$. Write $\Psi=aV-\delta L$. The remaining Codazzi equation gives $\Psi_t=TV/p^2$. Then $z=T^{-1}\Psi$ satisfies (2) and vanishes on each circle. There $V=0$ gives $z_t=0$. Differentiating the formula for $V$ there, with $\delta N=0$, gives $z_{tt}=0$. This also proves uniqueness.

For the zero mode choose any $q(t)$ vanishing at both ends with $\int_A^B a q\,dt=0$. The whole correction is
$$
 \delta N_0=q,\qquad \delta M_0=0,\qquad \delta L_0(t)=\int_A^t aq\,ds.     \tag{3}
$$
These are precisely the two averaged Codazzi equations with the endpoint values. The construction applies even where $p'=0$ or $c=0$. If $a\equiv0$, the integral constraint is vacuous. For the actual bridge it is nontrivial. With any endpoint-zero basis $C_j$ and $\mu_j=\int a C_j$, eliminating one basis coefficient using any nonzero $\mu_j$ retains the complete admissible span.

For an even harmonic $z=f(t)\cos(ku)$, let $d=k^2+c$, $v=p^2(f'+c'f/d)$. The three orthonormal entries added in (2) are
$$
 (av-df)\cos(ku)/p,\qquad -kv\sin(ku)/p^2,\qquad v'\cos(ku)/p.
$$
In particular neither $l$ nor any principal curvature is in a denominator. Linearizing the scalar Gauss equation in this coordinate has second-order principal terms
$$
 p^2 L z_{tt}-2M z_{tu}+N z_{uu}.
$$
One verifies this from (2): $\delta L=z_{uu}$, $\delta M=p^2 z_{tu}$ and $\delta N=p^2z_{tt}$ up to lower differential order, since $T^{-1}$ gains two angular derivatives on the mean-free sector (on bounded angular modes its occurrences have at most one radial derivative). The discriminant coefficient on a true solution is $M^2-p^2LN=p^3p''$. The change of type is therefore a property of the fixed metric. Formula (2) gives no bounded inverse for the mixed-type linearized boundary value problem.

## Matching one actual disk and recovering physical positions

Transport the Euclidean frame and position on each material meridian from its own prescribed lower datum. Write $Y=(E,X;0,1)$ with $E=(e,T,N_{\rm amb})$ in its three columns. The meridian equation is $Y'=Y C$, where the only nonzero entries of the homogeneous matrix $C$ are $C_{31}=m,C_{13}=-m,C_{32}=n,C_{23}=-n,C_{24}=1$ in one-based indexing. For a fixed genuine spindle rim let $Y_*(u)$ be its material frame and position. One rigid motion aligns the complete annular end with that whole rim if and only if
$$
 Y(B,u)=Y(B,0)Y_*(0)^{-1}Y_*(u)\quad\hbox{for all }u.                        \tag{4}
$$
In exact oriented frames this follows by evaluating the proposed motion at the anchor. In numerical data an independent rotation projection and a true meridian/pole/position check measure integrator drift. Changing an anchored placement per meridian does not produce a single disk. The formula applies to all three frame columns and the position, with the variable anchor differentiated as well.

Suppose the actual lower collar and upper disk separately solve (1), have the indicated metric and second forms through their regular interfaces, and agree in all three traces with a classical solution of the strong equation in (1) in chart (2)–(3). Gauss and Codazzi make the Euclidean moving-frame and position equations flat. On the lower circle their parallel transport is the actual physical identity. The two origins on the annulus therefore develop consistently by path independence on its universal cover and trivial transport on a generator. On the upper circle, tangential frame and position transport is the same linear system as on the physical spindle, so uniqueness gives exactly (4). The spindle includes its smooth material pole. Across each interface the first tangent frame and the continuous second form (and the common first metric derivatives) give equal full position two-jets. A compatible reflected other side and actual connecting waist then yield a closed $C^2$ immersion. The tube, diameter, marked displacement and change of the unmarked image require their own global information.

## The returned fixed-material evaluation and the excluded old target

The first complete mixed computation was run 47002297778, job 143897931885. The third recorded level fixes $A=.5,B=1.4$, selects the meridian coefficients $(-.020999999999999998,.013999999999999999)$ and fixes spindle parameter $.6399999999999999$. Its physical shoulder and original bridge files have SHA-256 values `900a18cbc68050572ecd7605ebdd2c69a1d50ae06ff7c22500ac4e3496f9559b` and `e0983a7df108f5d66edc9a04553b6728c436d430bba236b0eaa863bb4e1f97a7`. The measured common-anchor position mismatch $1.34006916$ and pole spread $1.33491939$ motivate solving (4) along with the strong Gauss rows. The angular field held in the file is a finite resolved input; the independent rim read measures its difference from the actual untruncated spindle.

The corresponding solver uses clamped quintic splines in $t$, nonzero even modes through $40$, and (3) for the mean. It applies the entire new correction to the saved finite parent field. It holds the original lower material, metric polynomial, spindle, and terminal shape responses fixed at every iteration. Differentiating the actual RK4 product in (4) gives the physical seam Jacobian. The diameter objective also measures pairs from the real waist and shoulder, developed rim and one common copy of the cap, on both physical reflected halves. The lower waist has a genuine curvature $25/8$, so the eventual condition $\operatorname{reach}\ge .1D$ would require $D\le3.2$. A finite selection of chords supplies lower readings for diameter. The independent output develops all meridians and measures relative Gram errors using actual position derivatives. A fixed-coefficient check, an unresolved gap, or a small least-squares stationary value alone supplies neither exact closure nor the required global tube.

The [physical signed-height theorem](R938-the-physical-pole-height-excludes-the-returned-spindle-from-the-global-thickness-target.md) subsequently excludes the entire parent spindle interval under its imposed reflections and thickness target. Thus the exact chart above is transferred to a genuinely new geometric input; the old fixed-spindle solver and a successor varying only its spindle parameter are not executed. Changing a proposed metric in the design stage is distinct from refinement of one fixed metric after it has been selected.
