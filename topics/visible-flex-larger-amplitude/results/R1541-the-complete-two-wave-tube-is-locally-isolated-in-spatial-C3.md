# R1541. Nonlinear local isolation of the closed two-wave circular tube in spatial C³

**Status: proved in the stated spatial $C^3$ topology.** Let $X$ be any of the initial circular tubes in R1538, with $0\le\epsilon\le1/4$, $\rho=2/5$ and its fixed material metric $H^2ds^2+\rho^2dv^2$. The proper Euclidean orbit of $X$ is locally isolated among exact material isometric immersions in the spatial $C^3$ topology. Consequently a strong spatial-$C^3$ continuous exact movie through $X$ stays in that orbit. No differentiability in the movie parameter is required. The extra spatial regularity is used in a product estimate below.

Use the abbreviations of R1538, including $k=k_x\cos v+k_y\sin v$, $H=1-\rho k$, $\lambda=1/\rho$. The letter $D$ for the angular number operator in R1538 is distinguished below from the actual unit tangent $D_F=F_v/\rho$ to a meridian.

## Exact equations in the fixed material coordinates

For an exact $F$ close to $X$, write $T_F=F_s/H$, $n_F=T_F\times D_F$ and let $b,m,c$ be the $TT,TD,DD$ entries of its second fundamental form in that orthonormal pair, with normal $n_F$. The reference entries are $b_0=-k/H,\ m_0=0,\ c_0=\lambda$. The Gauss curvature of the fixed metric gives $bc-m^2=-\lambda k/H$. Set $a=c-\lambda$ and $\mathcal Q=(H m^2-(k/\lambda)a^2)/(\lambda+a)$. For sufficiently close $F$, the denominator exceeds $\lambda/2$, and
$$
 H(b-b_0)=(k/\lambda)a+\mathcal Q.
$$
The frame derivatives are
$$
 (T_F)_v=\rho m n_F,\quad (D_F)_v=\rho c n_F,\qquad
 (T_F)_s=-(H_v/\rho)D_F+H b n_F,\quad (D_F)_s=(H_v/\rho)T_F+Hm n_F .
$$
Commuting derivatives yields $\rho c_s=H m_v+2H_vm$ and $\rho m_s=(Hb)_v-H_v c$. Subtract the reference. Exactly on the material torus,
$$
 a_s=(\lambda-k)m_v-2k_v m,\qquad
 m_s=k a_v+2k_v a+\lambda \mathcal Q_v.                       \tag{1}
$$
Use the inhomogeneous Sobolev norm in $v$ (including its constant coefficient), and set
$$
 h=\|(a,m)\|_{L^2_sH^{-1}_v},\qquad
 \delta=\sup_s(\|a(s,\cdot)\|_{W^{1,\infty}_v}+\|m(s,\cdot)\|_{W^{1,\infty}_v}).
$$
A spatial $C^3$-convergent sequence $F\to X$ has $\delta\to0$. For any real scalar $f\in W^{1,\infty}(S^1)$, duality between $H^{-1}$ and $H^1$ gives
$$
 \|f^2\|_2^2=\langle f,f^3\rangle\le\|f\|_{H^{-1}}\|f^3\|_{H^1}
 \le C\|f\|_{H^{-1}}\|f\|_{W^{1,\infty}}\|f^2\|_2 .
$$
Applying this at each $s$ gives $\|\mathcal Q\|_{L^2_{s,v}}\le C\delta h$. All constants hereafter may depend on the fixed smooth $X$.

## Control of the whole high curvature chain by its first modes

Let $\omega_n=(n-1)n(n+1)$, and for $n\ge2$ put $U_n=m_n/\sqrt{\omega_n}, W_n=a_n/\sqrt{\omega_n}$. Use $A,B,D,K,Y_0,L_0$ from R1538. Equation (1) reads $U_s=iAW+f,\ W_s=iBU+g$. Here $f$ contains $i\lambda n\mathcal Q_n/\sqrt{\omega_n}$ and its $n=2$ coefficient also contains $3i(k_x-ik_y)a_1/(2\sqrt6)$; $g$ consists only of $-3i(k_x-ik_y)m_1/(2\sqrt6)$ at $n=2$. For example, the incoming and outgoing high coefficients in $(k a_v+2k_va)_n$ are $i(n+1)(k_x-ik_y)a_{n-1}/2$ and $i(n-1)(k_x+ik_y)a_{n+1}/2$. Hence
$$
 \|D^{1/2}(f,g)\|_{L^2_s\ell^2}
 \le C(\|\mathcal Q\|_{L^2_{s,v}}+\|(a_1,m_1)\|_{L^2_s}).
$$
Indeed $n^3/\omega_n\le4/3$ for $n\ge2$. Differentiate the same real mixed multiplier as in R1538. Reversing the signs of $iA,iB$ reverses only the homogeneous quadratic forms. The inhomogeneous terms pair $f,g$ with $Y_0$ or $I-L_0$ applied to $U,W$. The absolute values of those integrals are bounded by $C\|D^{1/2}(f,g)\|\,\|D^{1/2}(U,W)\|$ since the conjugated multipliers $D^{-1/2}Y_0D^{-1/2}$ and $D^{-1/2}(I-L_0)D^{-1/2}$ are bounded. The same Lipschitz angular cutoffs as in R1538 justify the integration. By formula (1) of R1538, $k_x$ is positive at every station; continuity on the full longitudinal circle gives a strictly positive minimum. Thus R1538 gives
$$
 \|\Pi_{|n|\ge2}(a,m)\|_{L^2_sH^{-1}_v}
 \le C\big(\|(a_1,m_1)\|_{L^2_s}+\|\mathcal Q\|_{L^2_{s,v}}\big).       \tag{2}
$$
Here $n/\omega_n=1/(n^2-1)$ is comparable to the usual $H^{-1}$ weight, and reality supplies negative modes.

Suppose there are noncongruent exact $F_j\to X$ in $C^3$. Then $h_j>0$, since equality of both fundamental forms on a connected immersion fixes it up to a proper rigid motion with the chosen orientation (also directly by the frame equations). Normalize $(a_j,m_j)$ by $h_j$. They have a subsequential weak limit $(a_*,m_*)$ in $L^2_sH^{-1}_v$. Their modes $0,\pm1$ have bounded longitudinal $H^1$ norms after normalization by (1): multiplication by $k,k_v$ touches only the adjacent Fourier coefficients, and $\mathcal Q_j/h_j\to0$ in $L^2$. The three low modes converge strongly in $L^2_s$ on a subsequence. At least one limiting low coefficient is nonzero, by (2) and the normalization.

## Recovering a genuine weak bending on the original closed surface

Write $G_F$ for the matrix with columns $(T_F,D_F,n_F)$ and $P_j=G_{F_j}G_X^\top\in SO(3)$. The frame equations imply
$$
 \partial_i P_j=P_j G_X(C_{j,i}-C_{0,i})G_X^\top,\quad
 C_{j,i}=G_{F_j}^\top\partial_iG_{F_j},\qquad i=s,v .
$$
For $v$ the entries of $C_{j,v}-C_{0,v}$ are constant linear combinations of $\rho a_j,\rho m_j$, and the two entries in its third row are exactly $\rho m_j,\rho a_j$. For $s$ the entries are fixed smooth linear combinations of $a_j,m_j,\mathcal Q_j$. Multiplication by $P_j,G_X$ is uniformly bounded on $H^{-1}$ of the two-dimensional material torus, since their full $W^{1,\infty}$ norms are bounded. The $L^2_sH^{-1}_v$ norm controls that full $H^{-1}$ norm by the rectangle Fourier series. Thus $\|\nabla P_j\|_{H^{-1}}\le Ch_j$.

On a flat parameter torus the Fourier series gives $\|P_j-\bar P_j\|_{L^2}\le C\|\nabla P_j\|_{H^{-1}}$ for its mean matrix $\bar P_j$. There is a point whose rotation differs from the mean by at most this RMS. Left multiply $F_j$ by the inverse of that proper rotation, then translate it so that $F_j-X$ has mean zero. Since originally $P_j\to I$ uniformly in $C^1$, these adjustments tend to the identity after translation alignment, and leave $a_j,m_j$ unchanged. Now $\|P_j-I\|_{L^2}\le Ch_j$ and $\|F_j-X\|_{H^1}\le Ch_j$ because $dF_j=P_jdX$. After further subsequence,
$$
 S_j=(P_j-I)/h_j\rightharpoonup S\quad\hbox{in }L^2,\qquad
 V_j=(F_j-X)/h_j\rightharpoonup V\quad\hbox{in }H^1,\qquad dV=S\,dX .
$$
Orthogonality gives $S_j+S_j^\top=-(P_j-I)^\top S_j\to0$ in $L^2$. Thus $S$ is cross product with an $L^2$ rotation vector $\Omega$.

The homogeneous proof of R1538 applies to this particular weak bending. In its fixed reference frame put $u=V\cdot T,\ w=V\cdot R_v$. Both are in $H^1$, and the transverse equation gives $w_v=-V\cdot R\in H^1$. The other equations of R1538 hold distributionally. Differentiating $w_s=-(\lambda-k)u_v-k_vu$ in $v$ gives $w_{vs}=-(\lambda-k)u_{vv}+ku$. On the other hand $V_s\cdot R=ku-w_{vs}=H\Omega\cdot R_v$. Thus $u_{vv}=\rho\,\Omega\cdot R_v\in L^2$. This gives exactly the angular $L^2_sH^2_v$ norm needed in the cutoff argument of R1538. Each fixed Fourier coefficient has an $L^2$ longitudinal derivative by its distributional first-order equation, so the finite cutoff can be differentiated and integrated periodically. All high modes vanish. The low-mode rigid-field conclusion uses only the finite coefficient equations, valid weakly on the longitudinal circle. Consequently $V$ is rigid and $S$ is a single constant skew matrix.

Finally divide the $v$ frame equation by $h_j$ and pass to distributions. Since $P_j\to I$ in $C^1$, multiplication by $P_j-I$ tends to zero on the bounded negative-Sobolev inputs. The left side tends to $\partial_v S=0$. Conjugation by the smooth invertible $G_X$ gives a zero limiting connection difference. Its last row yields $m_*=a_*=0$, contradicting the nonzero low coefficient. This proves local isolation. Along a continuous $C^3$ exact movie, the times when the immersion is congruent to $X$ form a nonempty open and closed set, by local isolation and closedness of the proper Euclidean orbit. Indeed rotations lie in compact $SO(3)$ and convergence of the image of one marked point bounds the translation vectors. A subsequence of the motions therefore converges to a proper motion of $X$.

Spatial $C^2$ convergence alone does not supply the small angular derivative used in the product estimate. At a single station a true length-$2\pi\rho$ closed plane meridian can have $a(v)=\eta\cos Nv$ with $N\ge2$ and $m=0$: its unit tangent turns by angle $v+(\rho\eta/N)\sin Nv$ and its cyclic symmetry closes it. Its $H^{-1}$ size is $O(\eta/N)$ while the $L^2$ size of the quadratic Gauss remainder at a station with nonzero center curvature is comparable to $\eta^2$ for small $\eta$. These single-section data are not claimed to solve the full longitudinal system. They exhibit the loss in this direct estimate under the original topology.

[R1538 full infinitesimal theorem](R1538-the-entire-periodic-infinitesimal-kernel-of-the-two-wave-tubes-is-rigid.md)
