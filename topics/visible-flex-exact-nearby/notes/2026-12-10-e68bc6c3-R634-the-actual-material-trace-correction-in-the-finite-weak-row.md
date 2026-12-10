# Joining the physical meridian to the remaining shooting row at its actual turns

Let $\mathcal L$ be the R607 type-fixed scalar weak operator augmented with the two original gauges, true phase row, and the three original parameters $16\delta\eta,\delta\kappa,\delta\xi$. Eliminate the original polar disks by their full Dirichlet maps. The field is represented on the entire cut-to-cut annulus. Let $I$ include the 355 physical cosine orders with arbitrary radial $H^1$ dependence and all three parameter coordinates. On the equation side $I^*$ includes all three observation rows. Then $B=I^*\mathcal L I$ is the actual R618 bordered meridian operator. The bounds in the larger-gap result apply to this same pair of spaces. Positive-wing coercivity makes both actual turn Dirichlet solves available. The three Euclidean test coordinates retain their observation meanings when a field is used as a test. The proof below uses the material coordinate $\theta$ to define $I$ even when the exterior matching matrix is stored in optical coordinates.

## An endpoint correction of rank at most 358

First use finite smooth physical height inputs. Form the forward shot $U_S(h,z)$ by solving the complete southern wing with turn height $h$ and parameters $z$, propagating the negative band to the north, and solving the complete northern wing at the arriving height. Conormals include the radial component of the weak parameter loads. Interface heights are continuous. The north jump $f_N$ takes the sign obtained by applying the original weak form to the joined field. Write $g\in\mathbb R^3$ for its two actual gauges and phase residual, including the direct parameter terms. For a test $v$ and auxiliary coordinates $a$,
$$
 \langle\mathcal L U_S,(v,a)\rangle=\langle f_N,v(\tau_N)\rangle+\langle g,a\rangle .
 \tag{1}
$$
The right side retains the mean. Integration by parts on both complete wings cancels the two cut terms against the full polar maps; the supplied normal conormal at the southern turn cancels the southern contribution from the negative region. The angular changes of coordinates used in an optical implementation pull the **functional** $f_N\,d\theta/(2\pi)$ back with its density. They do not assign a low optical projection to $f_N$.

Form $V_N(k,a)$ by the transposed construction from the north. The adjoint field sources consist of the actual gauges and phase functional weighted by $a$, including their cut, internal and bulk terms. Their normal-conormal contributions are retained. Its only remaining volume-test distribution is a southern turn jump $f_S^*$; its three remaining scalar rows are the adjoint parameter residual $g^*$. The same calculation, now pairing with $U_S$, gives the exact transpose reciprocity
$$
 \langle f_N,k\rangle+\langle g,a\rangle
  =\langle h,f_S^*\rangle+\langle z,g^*\rangle .
 \tag{2}
$$
Write $A:(h,z)\mapsto(f_N,g)$. Identities involving $A$ are first identities of the physical dual pairing. Norm comparisons in raw R615 variables require its stated left and right halfweights and labels. The three scalar coordinates use their original gauge and parameter units.

Let $T_e$ read the physical meridian height at the actual turn $e$ and all three scalar slots, with the appropriate domain or range interpretation. Let $\Pi_e$ extract the 355 orthonormal physical cosine components of a turn functional, along with the three scalar rows. Thus $I^*\mathcal L U_S=T_N^*\Pi_N A$ and $I^*\mathcal L^* V_N=T_S^*\Pi_S A^*$. The low corrections are
$$
 U_c=U_S-I B^{-1}T_N^*\Pi_N A,\qquad
 V_c=V_N-I B^{-*}T_S^*\Pi_S A^* .
$$
Cancelling all three low correction terms after expansion gives
$$
 V_c^*\mathcal L U_c
   = A - A\Pi_S^*\,C\,\Pi_N A,\qquad C=T_S B^{-1}T_N^* .
 \tag{3}
$$
Consequently a physical meridian solve acts on this complete family of weak residuals through one $358$-by-$358$ response. No radial profile or intervening angular order of the shots was truncated in (1)–(3). With the earlier exact exterior and two physical directions removed, compose (3) with the original right and left homogeneous reconstructions. Those two maps are generally different; their projections on either side of $A$ must be retained.

R611 already gives the $357$-by-$357$ true meridian response $C_4=T_S^4 B_4^{-1}(T_N^4)^*$ for the two-parameter block. Its R497/P6 center and signed meeting matrix were measured in run 48083754035, job 147550791202, artifact 16180405714. The SHA-256 of the center is `5876d560da7e4c0c1c876dc0b448f57e0a8745a661fa58024b2ad0b55db89d48`; the measured singular extrema of that reference were .001713400814 and 60.65204535. This receipt identifies the reference center only. Write $b$ for the true compact column and $d,\ell$ for the phase row. In the slots used by that same $C_4$, the **exact** update is
$$
 C=\operatorname{diag}(C_4,0)+
 \begin{pmatrix}-T_S^4B_4^{-1}b\\1\end{pmatrix}
 (d-\ell B_4^{-1}b)^{-1}
 \begin{pmatrix}-\ell B_4^{-1}(T_N^4)^*&1\end{pmatrix}.
 \tag{4}
$$
Thus the phase update uses a single southern read of the existing compact normal response and a northern read of the existing phase adjoint, with the same signed pivot. Formula (4) does not transfer the R497 coefficient error to the physical meridian. [Two actual turns and passive reads](../results/R611-material-weyl-reads-at-the-two-physical-turning-circles.md) · [Continuous physical meridian](2026-12-09-e68bc6c3-R633-a-larger-gap-for-the-original-complete-meridian-operator.md).

## An equivalent residual test for the square finite Schur problem

Let $E$ denote the original unresolved real finite coordinate space, including its prescribed recovery of all eliminated variables. With that recovery implicit, let $R=\Pi_N A|_E$. A null vector of the complete residual has $Rx=0$. On $\ker R$, the correction on the right of (3) vanishes for **every** fixed 358-square matrix $C$. This allows a numerical center to be used in a kernel test without paying its worst-case error as a separate transfer-inverse perturbation. One must enforce the true $R$, including its three scalar rows. Moreover, if a true null vector gave a physical field in the range of $I$, the invertibility of $B$ would force the field and its three parameters to vanish. Its southern height and all its reconstructed coordinates would then vanish.

In particular, on the original finite input one may test
$$
 \Re[D^* V_c^*\mathcal L U_c]+\eta R^*R \succeq m I,\qquad m>0,\ \eta\ge0 ,
 \tag{5}
$$
where $D$ selects corresponding test columns. Alternatively use any fixed center in (3). Because a null vector annihilates both terms of (5), a verified strict lower bound proves injectivity and hence invertibility of the square finite row. This is a sufficient numerical test. The known meridian inverse alone supplies no positive $m$.

More generally let a Hermitian form $H$ vanish on a null vector of the full row in the sense $x^*Hx=0$. Split the finite space orthogonally as $E_l\oplus E_h$. Suppose $H_{hh}\succeq m_h I,\ H_{ll}\succeq-K_l I,\ \|H_{hl}\|\le b_l$ with $m_h>0,\ K_l\ge0$. For any linear selection $L$ of physical endpoint rows measure
$$
 a=\sigma_{\min}(LR|_{E_l})>0,\qquad r=\|LR|_{E_h}\|/a .
$$
Then the single gate $m_h-2b_l r-K_l r^2>0$ excludes a null vector: its row equation gives $\|x_l\|\le r\|x_h\|$, after which $x^*Hx$ is positive unless both components vanish. If $L$ has $d$ rows, its entire tail acts through $d$ actual transposed launches by (2), followed by the adjoints of the original exterior and finite recoveries. Choosing the trial signs, controlling the high Hermitian form, and verifying these row norms for the remaining 37,381 coordinates is still required.

For the same graph used on trial and test sides, the complete scalar form is symmetric on the glued annulus including both polar maps. If $p_i$ is the $i$th input parameter and $c_i$ its true weak scalar column, its normal-to-normal compression after **exact** low correction has skew part $\tfrac12\sum_{i=1}^3(p_i\otimes c_i-c_i\otimes p_i)$, up to the convention for the order of the two slots. The three observation rows on these corrected fields vanish. Hence the skew rank is at most six, independently of the number of radial tests or optical coordinates. This does not make the normal-to-adjoint matrix (3) symmetric. When a single normal graph is split by an orthogonal sign involution $J$, the symmetric field cross blocks disappear in $\Re(JH)$; the skew cross blocks from these six observation functionals must still be paid.

## The original trace norm

For $H^1$ with the R608 material mass on the interval $[a,b]$, put $\lambda_j=\sqrt{1+9j^2}$. The Riesz covariance of low turn loads at $s,t$ is diagonal in orthonormal physical cosines with entries
$$
 G_j(s,t)=\frac{\cosh(\lambda_j(\min(s,t)-a))\cosh(\lambda_j(b-\max(s,t)))}
 {\lambda_j\sinh(\lambda_j(b-a))} .
$$
This follows by solving the one-dimensional Riesz equation with natural Neumann conditions at both cut endpoints, which are unrestricted in the product norm. In particular $1/(2\lambda_j)\le G_j(t,t)\le\coth(\lambda_j(b-a))/\lambda_j$. The normalized covariance of the two turn loads is at most $\mathrm{sech}(1.55\lambda_j)$ since their actual distance exceeds 1.55 and $\cosh(u+v)\ge\cosh u\cosh v$ for $u,v\ge0$. The physical mean uses $\lambda_0=1$; the three Euclidean slots have identity covariance. These bounds convert actual low endpoint residuals to their prescribed weak dual precisely, including sources with simultaneous components at both turns.


## The physical meridian port is an isomorphism at this lock

There is a direct inverse for the 358-dimensional matrix $C=T_S B^{-1}T_N^*$ in (3). It uses the original physical cosine space, with the full radial profile at every order $0,\ldots,354$. In particular this inverse can be applied without fitting a matrix to the poles. The analogous four-border assertion at R607 in [R611](../results/R611-material-weyl-reads-at-the-two-physical-turning-circles.md) was conditional on coercivity of its two whole positive wings. The R607 zero-turn wing estimates of R614 supply that hypothesis for both true caps.

Prescribe $d=(h_S,z)$, where $h_S$ is the physical southern turning height in the 355-dimensional orthonormal cosine basis and $z=(16\delta\eta,\delta\kappa,\delta\xi)$. Solve the southern wing Dirichlet problem in that material subspace, including the sources of all three prescribed coordinates. Evaluate the polar term by extending the polar-cut trace into its complete actual disk. Restrict the form only after that evaluation. Existence and uniqueness follow by homogeneous-turn coercivity and a bounded trace lift. At finite angular cutoff the ground norm controls the radial derivative after the drift and zero-order parts have been added. The produced conormal is therefore a bounded functional of the 355 test-height values.

Use this southern height and forward conormal in the projected negative-band system (1) of R611, with the radial component of each physical load absorbed in the momentum as there. The coefficient of the radial derivative of height is invertible throughout the closed interval, including both geometric turns, by the meridional gap/localization argument of R611. Its inverse, the finite angular matrices and the two true terminal data define the unique ordinary differential evolution on the whole interval. Solve the northern wing with the arrived northern height and the same three parameters, again applying the complete polar graph before the material restriction. Return the northern conormal mismatch with the orientation of $T_N^*$, the two true gauge readings and the complete phase row on the resulting meridian and parameters. This defines a linear map $D$ on all 358 real coordinates. Boundedness follows from the two Dirichlet estimates, finite-dimensional ODE continuous dependence and boundedness of the three actual observations. No numerical value for $\|D\|$ is needed here.

For the assembled meridian $x$, integration by parts separately on both wings and the entire negative interval gives $Bx=T_N^*Dd$. All internal matching terms cancel except the displayed northern load, and the original two gauges and phase are exactly the three returned scalars. By construction $T_Sx=d$, so $CDd=d$. Conversely, given $a=(f_N,g)$ solve $Bx=T_N^*a$. Restriction of that solution to the three intervals reproduces the preceding wing/ODE/wing construction at $d=T_Sx$ by uniqueness on each interval. Its returned mismatch and observations are $a$. This proves $DCa=a$ as well.

In the four-border ordering let $g_\xi$ be the full compact column with the held-height contribution included, $\ell$ the full phase functional on that meridian and $s=d_\xi-\ell B_4^{-1}g_\xi$. The rank-one formula above gives an equivalent factorization
$$
 C=\begin{pmatrix}I&-T_S^4B_4^{-1}g_\xi\\0&1\end{pmatrix}
 \begin{pmatrix}C_4&0\\0&s^{-1}\end{pmatrix}
 \begin{pmatrix}I&0\\-\ell B_4^{-1}(T_N^4)^*&1\end{pmatrix}.
$$
Both outer factors are unitriangular. Thus the known signed phase Schur scalar enters the determinant just once. R611's stored 357-dimensional floating reference matrix uses its reference P6 body and reference polar graphs. Its measured smallest singular value pertains to that reference. The physical inverse $D$ above and the full optical shooting map solve different interior problems when physical orders beyond 354 are excited. Equation (3) keeps the two full shots, including those orders. The two previously eliminated noncoordinate directions and the complementary infinite exterior keep their reconstructions in the remaining 37,381-coordinate equation.


## The error from enforcing both low turn rows

The preceding isomorphism gives an exact comparison for the first 358 *physical* input and output coordinates. Write $t_e$ for the corresponding unrestricted physical turn read. The adjoint test and normal trial carry their respective three scalar coordinates in this notation. Introduce
$$
 X_0=IB^{-1}T_N^*,\qquad Y_0=IB^{-*}T_S^*,\qquad
 r_X=\mathcal L X_0-t_N^*\Pi_N^*,\qquad
 r_Y=\mathcal L^*Y_0-t_S^*\Pi_S^* .
$$
Both new residual operators annihilate every meridional test: $I^*r_X=I^*r_Y=0$. This includes the three independent scalar slots. Inside the annulus their field residual can thus be paired against the angular complement of the test. The polar terms in such a pairing use the true extensions of the resulting cut traces. Projecting the full-disk solution into finitely many Fourier modes would alter this identity.

Set $X=U_S\Pi_S^* C$, $Y=V_N\Pi_N^* C^*$. These full shots have the same launch data as $X_0,Y_0$, respectively. Define $G_S^0F$ by solving the unrestricted forced southern wing with zero southern turning height and zero parameter increments, propagating the resulting forced Cauchy data through the full negative interval, and solving the forced northern wing with the arrived height. Its northern jump and the three readings are free. The adjoint backward construction is denoted $G_N^0$. For sources containing a trace measure one includes its actual jump; on sources annihilating the meridian the three observation components vanish. These definitions can first be used on smooth data. In the following identities only the displayed finite sets of forced solutions are needed: equivalently $G_S^0r_X=X_0-X$ and $G_N^0r_Y=Y_0-Y$ by the open shooting equations and their uniqueness. This use needs no bound on $G_S^0$ on an arbitrary full weak dual.

Pairing $\mathcal L X_0$ with any $V_N$ gives $A\Pi_S^*C-\Pi_N^*=V_N^*r_X$. The transposed identity is $C\Pi_N A-\Pi_S=r_Y^*U_S$. In particular
$$
 C\Pi_N A\Pi_S^*C-C
  =Y^*r_X=r_Y^*X
  =-(G_N^0r_Y)^*r_X=-r_Y^*G_S^0r_X .
 \tag{6}
$$
Here $Y_0^*r_X=r_Y^*X_0=0$ because both meridian trial ranges belong to $I$. This is the reason the low-to-low comparison costs a product of two residuals. The normal and adjoint residuals may differ. A bound obtained by multiplying two unrelated pointwise maximum entries needs an operator norm estimate for their composition; the exact block in (6) is a signed $358$-square matrix.

Let $Q_e$ project away the 355 physical turning heights and the three scalar slots at $e$. The off-diagonal blocks satisfy
$$
 Q_N A\Pi_S^* C=(V_N Q_N)^*r_X,\qquad
 C\Pi_N A Q_S=r_Y^* U_S Q_S .
 \tag{7}
$$
The two one-sided terms contain one residual each. The remaining high-to-high block is $Q_N A Q_S$, still with all radial propagation and both cap maps. Equations (6) and (7) avoid applying an independently confined optical projection at intermediate times. They can be applied before the known exterior eliminations and then transferred using both actual recovery maps. Any direct application after elimination must use the row and column recoveries of that same Schur system: a physical degree bound and a flat-label frequency mask generally differ. In particular invertibility of $C$ alone does not certify another 358 directions of the remaining finite problem.


There is a directly measurable version using approximate meridian fields. Choose any legitimate joined trial and test sets $\bar X,\bar Y$ whose southern and northern launch data are $\Pi_S^*C_X,\Pi_N^*C_Y^*$; the two finite matrices can differ. Include the parameter and observation slots when enforcing these launch conditions. Put $\bar r_X=\mathcal L\bar X-t_N^*\Pi_N^*$ and $\bar r_Y=\mathcal L^*\bar Y-t_S^*\Pi_S^*$. For $X=U_S\Pi_S^*C_X,\ Y=V_N\Pi_N^*C_Y^*$, both differences $Z=\bar X-X,\ W=\bar Y-Y$ have zero respective launch. Consequently $Y^*\mathcal L Z=0,\ W^*\mathcal L X=0$. The other endpoint loads drop from $W^*\mathcal L Z=\bar r_Y^* Z=W^*\bar r_X$. Expansion gives
$$
 C_Y\Pi_N A\Pi_S^*C_X
   =\bar Y^*\mathcal L\bar X-\bar r_Y^*G_S^0\bar r_X.
 \tag{8}
$$
This permits trial columns obtained by back substitution in the original finite P6 reference factors, with their complete actual polar Dirichlet extensions. The center must pair the two sets with the actual weak form. Both residuals include the ordinary meridional equation error as well as the omitted angular modes and the three scalar equations. In $G_S^0$ the observation equations are free output rows; the southern parameter increments for this error evolution are zero. Formula (8) needs no replacement of the actual meridian inverse by a numerical inverse. A quantitative use still needs bounds for the *joint* defects against the complete open evolution, and invertible changes of finite coordinates whenever the two launch sets serve as bases.
