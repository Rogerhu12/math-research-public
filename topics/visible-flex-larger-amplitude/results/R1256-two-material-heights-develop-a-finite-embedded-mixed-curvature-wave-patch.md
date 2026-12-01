# R1256. Two material heights give a finite family of embedded mixed-curvature patches with the same three metric coefficients

**Proved.** One explicit characteristic problem on the entire material square below gives embedded $C^2$ patches for every phase $\pi/4\le t\le3\pi/4$. All three Cartesian coordinates develop from the same data. All three coefficients of a single metric, all world periods on the square and its punctured subdomains, and every boundary two-jet follow from exact integrals. Curvature takes both signs on open sets of this very patch. The material normal curvature in a specified coordinate direction changes at a specified point. The four corner neighborhoods are flat. The four intervening edge strips each carry one traveling wave. The unfilled edges matter. A closed surface, closed-surface reach, and macroscopic quotient displacement remain open.

## 1. Which height equations hold for a whole phase interval?

Let $g$ be a positive two-dimensional metric, $K$ its Gaussian curvature, and $H_U=\nabla_g^2 U$. Determinants and cofactor pairings of Hessians use a $g$-orthonormal basis unless stated otherwise. If $F$ is an isometric immersion with height $h=F\cdot e_3$, its normal $n$ and second form $\mathrm{II}_{ij}=n\cdot(F_{ij}-\Gamma^k_{ij}F_k)$ give
$$
 H_h=(n\cdot e_3)\mathrm{II},\qquad
 (n\cdot e_3)^2=1-|dh|_g^2,\qquad
 \det_g H_h+K|dh|_g^2=K.
$$
For $h_t=U\cos t+V\sin t$ the last identity on any open interval of phases is equivalent, by the three Fourier coefficients, to
$$
 \det_g H_U+K|dU|^2=\det_g H_V+K|dV|^2=K,\qquad
 \operatorname{cof}_g H_U:H_V+2K\langle dU,dV\rangle=0.       \tag{1}
$$
The phases actually used must satisfy $1-|dh_t|^2\ge0$. If the matrix $I-(\langle dU_i,dU_j\rangle)_{ij}$ is positive definite, (1) excludes positive $K$ at that point: take a nonzero real combination of the two Hessians with trace zero. Our actual finite interval admits an indefinite matrix and includes both signs of $K$. We explicitly develop both horizontal coordinates. The sign at a vertical tangent and the position period require more than the three height determinants.

## 2. A scalar hyperbolic equation and all three world coordinates

Use height coordinates $U=x$, $V=y$ on a plane domain. Fix $c=1/2$, $\lambda=-c^2$, and, for $|p|<1$, set
$$
 A=(1-\lambda p^2)^{-1/2},\quad B=(1-p^2)^{-1/2},\quad
 g=A^2dx^2+B^2dy^2,\quad
 {\cal L}(p)=\partial_x[(B^3/A)p_x]+\lambda\partial_y[(A^3/B)p_y].
$$
These functions are independent of phase. Put $\alpha=\log A$, $\beta=\log B$. The coordinate matrices before division by the metric determinant in a determinant pairing are
$$
 H_x=\begin{pmatrix}-\alpha_x&-\alpha_y\\-\alpha_y&(B/A)^2\beta_x\end{pmatrix},\qquad
 H_y=\begin{pmatrix}(A/B)^2\alpha_y&-\beta_x\\-\beta_x&-\beta_y\end{pmatrix}.
$$
Their mixed determinant is $\alpha_x\beta_y-\alpha_y\beta_x=0$. Since $\alpha_i=\lambda p A^2p_i$, $\beta_i=pB^2p_i$, the two diagonal equations at $p\ne0$ both give
$$
 K=-(B/A)^2 p_x^2-\lambda(A/B)^2p_y^2.                       \tag{2}
$$
The intrinsic curvature is $K=-(\partial_x(B_x/A)+\partial_y(A_y/B))/(AB)$. Inserting $B_x=p B^3p_x$ and $A_y=\lambda p A^3p_y$ gives the right side of (2) minus $p\mathcal L(p)/(AB)$. Thus away from the zero set (1) is precisely $\mathcal L(p)=0$. We solve this last equation everywhere, including its zero set. Equation (2) then remains valid there. The determinant identities alone would not force $\mathcal L(p)=0$ at an arbitrary zero.

Use the stream function
$$
 z_x=c^2 A^3p_y/B,\qquad z_y=B^3p_x/A.                        \tag{3}
$$
Its integrability is exactly $\mathcal L(p)=0$. Let $C=\cos t$, $S=\sin t$, $d=(S^2-c^2 C^2)^{1/2}$. On the declared interval $S\ge1/\sqrt2$ and $d\ge\sqrt{3/8}$. Put
$$
 P=(A^2-C^2)^{1/2},\quad Q=-CS/P,\quad R=ABp\,d/P,\quad
 L_t(0)=0,\quad L'_t(p)=\lambda CS A^3/(B d P^2).
$$
The data below keep $P>.70$. With $\varphi=z/d+L_t(p)$ the full position is the primitive of
$$
 d(F^1+iF^2)= e^{i\varphi}\{P\,dx+(Q+iR)\,dy\},\qquad
 dF^3=C\,dx+S\,dy.                                            \tag{4}
$$
Take the position to be zero at the lower left material corner. The horizontal rotation in (4) is part of the varying world field.

The identity $Q^2+R^2=B^2-S^2$ follows from $1-C^2/A^2-S^2/B^2=p^2d^2$. For $p\ne0$,
$$
 Q_p/R=L'_t(p),\qquad (R_p+Q L'_t)/P=B B_p/(RP)=B^3/(Ad).
$$
In fact $P_p=\lambda p A^4/P$ and $-P_y/R=-\lambda A^3p_y/(Bd)=z_x/d$. Hence
$$
 Q_x-R\varphi_x=P_y,\qquad R_x+Q\varphi_x=P\varphi_y .
$$
These are the real and imaginary closure equations for (4). The apparent divisions by $R$ are removable identities in $p$. Formula (4) contains no such division. When $p$ vanishes identically on an open set, $p_x=p_y=z_x=z_y=0$ there and both equations also hold directly. Across a sign change one keeps the signed $R$. The Cartesian derivatives have squared lengths $P^2+C^2=A^2$ and $Q^2+R^2+S^2=B^2$, and scalar product $P Q+CS=0$. The oriented unit normal has true third component $PR/(AB)=p d$. Since $A B>0$, all these positions are immersions, including at the vertical tangencies. Differentiating (4) gives each of the three second derivatives from the same field and yields compatible two-jets across those tangencies. The dependence on phase of these expressions is smooth on the compact interval.

## 3. One fixed full input containing both curvature signs

Here are explicit material data, a fixed nonlinear change of scalar, and an everywhere convergent linear integral equation. They determine the full metric *before* choosing a phase. Use $(\xi,\eta)\in[0,1]^2$, $a=1/50$, and the single $C^3$ pulse
$$
 w(v)=
 \begin{cases}
 a\sin^4(2\pi(v-1/4)),& 1/4<v<3/4,\\
 0,&\text{otherwise}.
 \end{cases}
$$
Set $r=w(\xi)$, $\ell=w(\eta)$, $z=(r+\ell)/2$. Define $J(0)=0$, $J'(p)=cAB$, and set $p=J^{-1}((r-\ell)/2)$. On $|p|<1$ the positive derivative is at least $c$ because $(1+c^2p^2)(1-p^2)\le1$. Thus $|p|\le a$. Put $C_0(p)=B^2/(cA^2)$. The symbol $C_0$ denotes a characteristic speed and is independent of the phase cosine $C$. Determine $y$ by the linear equation
$$
 y_{\xi\eta}= -\tfrac12\big[(\log C_0)_\eta y_\xi+(\log C_0)_\xi y_\eta\big],
 \qquad y(\xi,0)=\xi,\quad y(0,\eta)=\eta.                    \tag{5}
$$
Then define $x(0,0)=0$, $x_\xi=C_0 y_\xi$, $x_\eta=-C_0 y_\eta$. Their integrability condition is precisely (5).

For details of the full-domain existence bound, $|w'|\le8\pi a(3\sqrt3/16)<.17$. Even on $|p|\le .05$,
$$
 2\le C_0<2.007,\qquad
 |(\log C_0)'|\le 2c^2|p|/(1+c^2p^2)+2|p|/(1-p^2)<.126 .
$$
Both $|p_\xi|$ and $|p_\eta|$ are bounded by $.17/(2c)=.17$. For unknowns $v_1=y_\xi,v_2=y_\eta$ take $H=-((\log C_0)_\eta v_1+(\log C_0)_\xi v_2)/2$ and use the integral equations
$$
 v_1(\xi,\eta)=1+\int_0^\eta H(\xi,b)\,db,\qquad
 v_2(\xi,\eta)=1+\int_0^\xi H(b,\eta)\,db .
$$
On the whole square the linear part has vector supremum norm less than $.022$. The constant term is $(1,1)$, hence $|v_i-1|\le .022/(1-.022)<.023$. The equations give $\partial_\eta v_1=\partial_\xi v_2$. To see the needed regularity explicitly, differentiate the first integral in $\xi$. The term containing $\partial_\xi v_1$ has scalar Volterra coefficient of norm less than $.011$; $\partial_\xi v_2=H$ and the remaining terms involve only derivatives of the known coefficients and the continuous solution. The $\eta$ derivative of the second equation works likewise. Difference quotients give these continuous derivatives up to the boundary. A second differentiation uses the same scalar Volterra equation for the pure derivatives, while derivatives involving the other coordinate follow by differentiating $H$. All coefficients have two continuous derivatives because $w$ is $C^3$. Consequently $x,y$ are $C^3$. Their Jacobian is $2C_0 v_1v_2>0$. Both $x_\xi$ and $y_\xi$ are positive, $y_\eta>0$, and $x_\eta<0$. Two different points comparable in the coordinatewise order have different $y$. For points whose coordinates have opposite order, $x$ is strictly monotone in those two changes. Thus $(x,y)$ is globally one-to-one on the closed square.

In the actual coordinates $(x,y)$, the relations for the characteristic variables are $r_y=C_0r_x$ and $\ell_y=-C_0\ell_x$, including where their derivatives vanish. Inserting $z=(r+\ell)/2$ and $J(p)=(r-\ell)/2$ gives (3), since $C_0J'=B^3/A$ and $J'/C_0=c^2 A^3/B$. This proves $\mathcal L(p)=0$ on the whole square without any division by a pulse derivative. A useful exact curvature formula results by writing
$$
 p_x=\frac{r'/v_1+\ell'/v_2}{4 C_0 J'},\qquad
 p_y=\frac{r'/v_1-\ell'/v_2}{4J'},\qquad
 K=-\frac{r'\ell'}{4B^4 v_1v_2}.                             \tag{6}
$$
Here $r'=w'(\xi)$ and $\ell'=w'(\eta)$. For example the same field has $K<0$ at $(3/8,3/8)$, $K>0$ at $(3/8,5/8)$, and a true simple-wave developable strip wherever just one derivative is nonzero and the other pulse vanishes. Near each corner both pulses vanish, so that (4) is an affine isometric plane there.

The change in shape can already be detected at a labelled interior point. Symmetry in $\xi,\eta$ in (5) follows from the evenness of $C_0(p)$ and uniqueness. Thus at $(3/8,3/8)$ one has $p=p_y=0$, $p_x>0$. The $yy$ entry of the true second form follows from the Hessian above and (4):
$$
 \mathrm{II}_{yy}
   =\frac{C (B^4/A^2)p_x-S B^2p_y}{d}.
$$
The right side is continuous at $p=0$ by the directly developed frame. Here it is zero at phase $\pi/2$ and nonzero at phase $\pi/4$. Its absolute value is independent of a choice of normal sign. Consequently there cannot be one ambient rigid motion taking all labelled positions of this patch at one of these phases to their counterparts at the other. This is a material statement about the displayed patch.

## 4. Embedding, boundary frames and the remaining closed-surface problem

The entire patch is embedded throughout this phase interval. The following bounds use the larger envelope $|p|\le.05$, $|z|\le a$, so they also apply on every boundary and at the two-jet joins of the pulse. One has $A\le1$, $B<1.002$, $P>.705$, $|P-S|<.001$ (use $|A^2-1|\le .000625$ and $P+S>1.4$), $|Q+C|<.0011$, $|R|<.072$, and $|L'_t|<.42$. Thus $|\varphi|<.063$. If $X=\Re(F^1+iF^2)$, then $|X_x-S|<.004$ and $|X_y+C|<.009$ by (4), $|\sin\varphi|\le|\varphi|$ and $1-\cos\varphi\le\varphi^2/2$. Consider the two actual projected coordinates
$$
 X_1=S X+C F^3,\qquad X_2=-C X+S F^3 .
$$
Their derivative matrix in $(x,y)$ differs from the identity by entries of absolute value less than $.009$. In the $\xi$ direction the error in either component is at most $.009(C_0+1)v_1<.028v_1$. In the $\eta$ direction it is less than $.028v_2$. Their four derivative signs are therefore the same as those of $(x,y)$. The ordering proof following (5) proves global injectivity of $(X_1,X_2)$ on the entire square, hence of the three-dimensional immersion. Compactness gives an embedding up to the boundary as a patch with corners. The family is continuous in its spatial $C^2$ norm. Its position and frame close along every material loop, because (4) develops on the filled square and the normal is its single-valued oriented cross product. Removing an inner disk afterward leaves these actual zero periods. This period statement does not attach a second face to the resulting annulus.

For a prospective adjoining patch the boundary position is the restriction of (4), its first derivatives are exactly the two displayed columns of (4), and its second derivatives are the derivatives of those columns. Composition with the explicitly developed $(x,y)$ includes the usual second differential of $(x,y)$; these terms are already determined by (5). In particular at $\xi=0,1$ the field has $r=0$ and varying $\ell$, while at $\eta=0,1$ it has $\ell=0$ and varying $r$. Only the corners carry two constant incoming data. Replacing a whole edge by a rigid plane would discard the varying one-wave trace.

There is also a reason to keep these outgoing data in a search for closure. Suppose one uses a single bounded plane $(x,y)$ shoulder domain with smooth boundary, and the solution has constant $p$ on an open collar of each boundary component. Extend each constant into its bounded complementary hole and the outer constant to the unbounded exterior. On the full plane the resulting $C^2$ solution has compactly supported deviation from the outer constant. Its entire early horizontal Cauchy line is constant with $p_y=0$. Indeed the stream function (3) exists on the plane. Its characteristic invariants $z\pm J(p)$ satisfy the two transport equations above. Characteristics have bounded speed when $p$ lies in a compact subinterval of $(-1,1)$, as it does for this extension. Both invariants at any point come, in their respective equations, from the same constant early line, where $z_x=p_y=0$. They keep those constant values, forcing $p$ to have the outer constant value everywhere. Thus two flat constant-state collars alone cannot supply a nontrivial compactly supported wave in a bounded single sheet of this type. The constructed patch instead has actual incoming and outgoing waves.

The closed-surface question still requires real material continuations of the four edge profiles, potentially through critical projections or into caps with another height law. In particular $|\nabla_g x|^2=1+c^2p^2$ in this class, so one cannot treat the first coordinate as a global smooth function of this same class on a compact closed material surface with no critical points. Neither the sign change of $K$ nor the finite phase length quantifies the required closed material excursion. Global signed normal tubes, both boundary attachments and the complete closed-body metrics of any such continuation remain unpaid. The calculations above are analytic; they require no scientific execution.

