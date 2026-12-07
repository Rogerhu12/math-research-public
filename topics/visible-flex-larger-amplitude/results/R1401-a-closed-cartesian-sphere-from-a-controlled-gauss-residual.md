# A closed Cartesian sphere from a polar Gauss residual

Use a smooth two-pole metric $g=ds^2+r(s)^2dq^2$, $0\le s\le L$, and a smooth real symmetric second form satisfying its **full Codazzi equations**. Such a form is available from the [threefold whole-sphere mean-curvature kernel](R1400-threefold-whole-sphere-codazzi-kernels-and-physical-tail-bound.md). This construction takes one fixed $g$. It gives an actual position on one closed material sphere even with a nonzero Gauss residual. Its explicit first-form estimate can be checked before making a chart weld. It does not bound the curvature of that position from a zeroth-order Gauss estimate.

Write $p=r_s$, $\ell,m,n$ for the orthonormal entries, $e(s)=\sup_q|\ell n-m^2-K_g|$. Choose $0<a-w<a+w<L$ for the overlap. Put
$$i_N(s)=\int_0^s r(t)e(t)dt,\quad j_N(s)=\int_0^s(s-t)r(t)e(t)dt,$$
$$i_S(s)=\int_s^L r(t)e(t)dt,\quad j_S(s)=\int_s^L(t-s)r(t)e(t)dt.$$
Develop $X_N$ and $X_S$ independently on meridians from their own poles. Write $F=[U,T,N]$ for the orthogonal predicted frame, with $U$ in the direction of increasing $s$ on both charts. The equations are
$$X_s=U,\qquad U_s=\ell N,\quad T_s=mN,\quad N_s=-\ell U-mT.$$
At each pole use its one consistent rotating frame, with $U$ inward relative to the southern polar disk and outward at the north. Each $X$ is smooth through its starting pole: the metric and the prescribed second form define a smooth metric connection on $TS^2\oplus\mathbb R$. Parallel transport along the radial geodesic from the pole depends smoothly on its Cartesian initial vector $v$ and on $0\le t\le1$. Integrating its transported velocity along $t\mapsto\exp(tv)$ gives the stated meridian position. This argument uses smoothness of the full tensor in regular charts; bounded polar coefficients alone do not suffice.

**Polar estimates.** Write $F_s=F A$. Define $B$ by the predicted angular derivatives $U_q=pT+rmN$, $T_q=-pU+rnN$, $N_q=-rmU-rnT$. Both connections are skew. For the actual angular error $D=F_q-FB$,
$$D_s=DA+F(BA+A_q-AB-B_s).$$
The bracket has only the two skew tangent-plane entries after imposing Codazzi, so its operator norm is $r|\ell n-m^2-K|$. At the starting pole $D=0$ as a limit since $p=\pm1$ and the polar frame makes one full turn. Orthogonal propagation gives $\|D\|\le i_N(s)$ or $i_S(s)$ respectively. Also $(X_q-rT)_s=D e_1$, where $e_1$ selects the first frame column, and the position has one value at its starting pole. Thus
$$\|X_{N,q}-rT_N\|\le j_N(s),\qquad \|X_{S,q}-rT_S\|\le j_S(s).$$
These control actual derivatives of the integrated positions. In their polar limits $j_N/r=O(s^2\sup e)$ and $j_S/r=O((L-s)^2\sup e)$.

**One pose and overlaid worlds.** Use one rigid motion to align positions and all three frame columns at $(a,0)$. Write
$$I=i_N(a)+i_S(a),\quad J=j_N(a)+j_S(a),\quad
d_F=\pi I,\quad d_X=\pi J+\tfrac12r(a)\pi^2 I.$$
On the seam take the azimuthal arc from $0$ of length $d\le\pi$. The difference of the two frame equations evolves under the common right-skew $B$ with forcing at most $I$; hence the frame difference is at most $dI$. Integrating the position-difference derivative gives at most $dJ+r(a)d^2I/2$. For each fixed $q$, further transport in $s$ uses the identical $A$. Hence throughout the overlap $\|F_N-F_S\|\le d_F$, $|X_N-X_S|\le d_X+|s-a|d_F$.

Choose a smooth cutoff $0\le\chi\le1$, identically zero through $a-w$ and identically one from $a+w$. Set
$$X=(1-\chi)X_N+\chi X_S.$$
This is an actual smooth map of the whole material sphere. In its orthonormal domain frame let $W=(1-\chi)[U_N,T_N]+\chi[U_S,T_S]$. The derivative equals $W+E$ with the two columns of $E$ given *exactly* by
$$\chi'(X_S-X_N),\qquad
\big((1-\chi)(X_{N,q}-rT_N)+\chi(X_{S,q}-rT_S)\big)/r.$$
In the overlap set
$$b(s)^2=|\chi'|^2(d_X+|s-a|d_F)^2+
\left((1-\chi)j_N/r+\chi j_S/r\right)^2.$$
Then $\|E\|\le b$, $\|W\|\le1$. The exact identity $I-W^tW=\chi(1-\chi)([U_S,T_S]-[U_N,T_N])^t([U_S,T_S]-[U_N,T_N])$ gives
$$\boxed{\ \|g^{-1/2}(I_X-g)g^{-1/2}\|_{op}
\le \chi(1-\chi)d_F^2+2 b(s)+b(s)^2.\ }$$
Outside the overlap use $d_F=0$ in this bound and $b=j_N/r$ or $j_S/r$ on the appropriate part. The bound extends by continuity at both poles. A uniform bound below one gives immersion. A radial target makes the same bound hold after any angular material phase shift. This one-position comparison movie still needs its actual image change. Both $C^2$ geometry/tube and material displacement require checks on this same map. A sequence with the right side tending to zero controls the metric against its one fixed input and by itself gives no uniform second-derivative convergence.

**Optional exact finite symmetry.** Suppose intrinsic dihedral rotations and reflections preserve $g$ and the prescribed second form. Each polar development separately intertwines its domain action with an ambient finite group of rigid motions $\rho_N,\rho_S$ by uniqueness of the radial equations. For a reflection use an ambient reflection; the normal transforms with no change of the prescribed second form. If $d_F<1$, the southern pose can be chosen to conjugate both actions *exactly*. Let $O_N(h),O_S(h)$ be the corresponding orthogonal parts and $P=X_N(a,0)=X_S(a,0)$. Comparing at $h(a,0)$ and using the same signed transformation of the three frame columns gives $\|O_N(h)-O_S(h)\|\le d_F$. Define
$$A_0=|D|^{-1}\sum_{h\in D}O_N(h)^{-1}O_S(h),\quad O=A_0(A_0^t A_0)^{-1/2},\quad c_i=|D|^{-1}\sum_h\rho_i(h)P.$$
$A_0$ and its orthogonal polar part intertwine the representations. The singular values of $A_0$ differ from one by at most $d_F$, so $\|O-I\|\le2d_F$ and $O$ is proper. The rigid motion $x\mapsto c_N+O(x-c_S)$ conjugates the full actions. Also $|c_N-c_S|\le d_X$. At the seam every southern position is within $2\pi(r(a)+j_S(a))$ of $c_S$, by an angular arc to $P$ and the orbit-average bound. With this new southern pose one may therefore use
$$d_F^{new}=3d_F,\qquad d_X^{new}=2d_X+4\pi d_F(r(a)+j_S(a))$$
in the same overlap and Gram estimates. Both patches and their cutoff blend now have exactly the common ambient dihedral action. Either construction leaves any exact polar patch within its own unblended region unchanged up to its single rigid pose.

**Controlling the actual principal curvature if the angular Gauss derivative is available.** Let $e_q(s)=\sup_q|\partial_q(\ell n-m^2-K)|$ and along each polar chart use its own $i,j$. Set $a_1=\sup_q\sqrt{\ell_q^2+m_q^2}$, $b_0=\sup_q\sqrt{p^2+(rm)^2+(rn)^2}$. Define
$$j_1(s)=\int_{[s,\mathrm{pole}]}|s-t|\{i(t)a_1(t)+(b_0(t)+i(t))r(t)e(t)+r(t)e_q(t)\}\,|dt|.$$
Differentiating $D_s=DA+FS$ in $q$, with $S=BA+A_q-AB-B_s$, leaves four terms $D_qA+DA_q+F_qS+FS_q$. The norms of the last three are bounded by the integrand in braces; $\|S_q\|=r|\partial_q(\ell n-m^2-K)|$ since the fixed skew tangent-plane generator is constant in this frame. Both $D$ and $D_q$ vanish in the initial rotating frame at the pole. Orthogonal radial transport, followed by one more integration, gives $|\partial_q(X_q-rT)|\le j_1(s)$. In the orthonormal domain frame the three entries of $\nabla_g^2X-II\,N$ are exactly
$$0,\qquad (De_1)/r-p(X_q-rT)/r^2,\qquad (De_2)/r+\partial_q(X_q-rT)/r^2.$$
Thus for any unit vector $v$ the norm of this error on $(v,v)$ is bounded by
$$c_i(s)=2i/r+ (|p|j+j_1)/r^2$$
on polar chart $i=N,S$. Smooth polar data give $i=O(s^2)$, $j,j_1=O(s^3)$ at the northern end (use $L-s$ at the south); hence these quotients tend to zero. For the smooth cutoff world the error from $II[(1-\chi)N_N+\chi N_S]$ is bounded on unit vectors by
$$c=(1-\chi)c_N+\chi c_S + 2|\chi'|\big(d_F+(j_N+j_S)/r\big)+\max(|\chi''|,|p\chi'|/r)(d_X+|s-a|d_F).$$
Indeed the mixed product term uses $\|d(X_S-X_N)\|\le d_F+(j_N+j_S)/r$ and the Hessian of a radial cutoff is $\operatorname{diag}(\chi'',p\chi'/r)$. Use only $c_N$ or $c_S$ where that polar world is alone. Let $\eta(s)<1$ be the Gram bound just proved. The normal projection of $\nabla_g^2X$ is the actual second form of $X$, since changing the domain connection adds a tangent vector. For every actual unit tangent this proves
$$\|S_X\|_{op}\le (\|II\|_{op,g}+c)/(1-\eta).$$
This estimate requires a bound on the **entire** angular derivative of the Gauss residual. For a finite Fourier trial one may sum frequency times the absolute coefficient. An implementation should also measure the actual Cartesian surface and its support or its normal pairs. The local curvature estimate alone has no control of distinct nearby sheets.
