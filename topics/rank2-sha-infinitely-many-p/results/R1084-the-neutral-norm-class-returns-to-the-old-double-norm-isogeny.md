# The physical neutral norm class returns to an isogeny of the original two-block plane

**已证明（在原 ordinary bad-prime 假设下）。** The order-$p$ bottom of the old isogeny kernel has the original elliptic representation. Its global Kummer map on the target points is zero. All three protected classes therefore give independent ordinary Tate--Shafarevich classes for the source of this isogeny. The generator of the neutral two-step norm obstruction maps to the particular protected point class $Z$ up to the explicit identification of the two isogeny kernels.

## The lattices and the two isogenies

Write $G=\langle s,t,u\rangle=C_p^3$, $G_0=\langle s,t\rangle$, $U=D^{\langle u\rangle}$ and $C=D^{\ker\nu}$. Use $\sigma=u|_C$, $\nu(s)=a,\nu(t)=b$ in $\mathbf F_p^\times$, and write $\pi=\sigma-1$. We work over $K$. For a free integral lattice $L$ with Galois action, $E\otimes L$ is the **covariant** twist of a product of copies of $E$. Over the splitting field its geometric points are the tensor of $E(\overline K)$ with $L$. In particular an inclusion $L'\hookrightarrow L$ of index $p$ gives an isogeny with kernel $\operatorname{Tor}_1^\mathbf Z(E(\overline K),L/L')$. The free resolution $\mathbf Z\xrightarrow{p}\mathbf Z$ identifies this Tor group with $E[p]$ when the quotient has a fixed generator and trivial Galois action. This is an identification of actual Galois modules.

Put $x=s-1,y=t-1,e=xy$ and let $N_s,N_t$ be the two full circle norms. In the following coordinates
$$
 R_0=\mathbf Z[G_0]/(N_s,N_t),\quad R=R_0[\langle u\rangle],
 \quad L_0=e\mathbf Z[G_0]\simeq R_0,\quad L=e\mathbf Z[G]\simeq R .
$$
The identifications are multiplication by $e$. They are integral because the tensor products of the two individual augmentation ideals have those separate annihilators. Set $\mathfrak m=(x,y)R_0$, so that $R_0/\mathfrak m=\mathbf F_p=k$ by augmentation. Set
$$
 T_0=E\otimes L_0,\qquad T_0^\dagger=E\otimes e\mathfrak m,\qquad
 \beta:T_0^\dagger\longrightarrow T_0 .
$$
Here $e\mathfrak m$ means the image of $\mathfrak m$ under $R_0\simeq L_0$. The kernel of $\beta$ is $E[p]$ by the preceding Tor calculation. Even under the rational involution, $e^\#=s^{-1}t^{-1}e$ has the same image in this quotient. No extra character arises on the two-block kernel.

Retain $B=E\otimes L$, $A=E\otimes I_C$, and the surjective $f:B\to A$ with connected kernel $B'$ of [the connected mixed norm calculation](R1084-the-connected-mixed-norm-kernel-has-a-two-step-usual-class.md). In the basis $\pi$ of $I_C$ over $O_{\rm int}=\mathbf Z[\zeta_p]$, the lattice map is
$$
 f_L(r)=d\,r(\zeta_p^a,\zeta_p^b,\zeta_p),\qquad
 d=\frac{\zeta_p^a-1}{\zeta_p-1}\frac{\zeta_p^b-1}{\zeta_p-1}
 \in O_{\rm int}^\times,\qquad \bar d=ab\in k^\times .             \tag{1}
$$
The projection $r\mapsto r|_{u=1}$ sends $\ker f_L$ onto $\mathfrak m$. Indeed its reduction under augmentation is zero by (1). Conversely, for $r_0\in\mathfrak m$, its evaluation at $(\zeta_p^a,\zeta_p^b)$ is divisible by $\pi$; subtract $(u-1)$ times a lift of this quotient in $R$ to obtain zero evaluation. The resulting morphism is denoted $j:B'\to T_0^\dagger$.

## The Kummer map on the entire original target point lattice

Over $U$ the geometric lattice $L_0$ consists of the arrays having every row sum and every column sum zero. For a point $m\in T_0(K)$ the split array is its array of conjugates $m_{ij}$, with $m_{00}\in E(U)$ in the simultaneous kernel of $N_s,N_t$. In a convention for left permutation coordinates one can use $m_{ij}=s^it^jm_{00}$; reversing both chosen circle generators gives the same mod-$p$ calculation. On any split array in $L_0$ the quotient $L_0\to k$ sends its coordinates $(m_{ij})$ to
$$                  \sum_{i,j=0}^{p-1}ij\,m_{ij}\pmod p .           \tag{2}
$$
For scalar integral arrays this is the value at $(1,1)$ of $\partial_s\partial_t$ on $e\,r(s,t)$ over $k$, namely $r(1,1)$. The derivatives are well defined at the identity since the derivatives of $s^p-1,t^p-1$ vanish in characteristic $p$. Formula (2) also gives the local or global split Kummer map: choose any integral lift of the quotient functional to $\mathbf Z$. The isogeny is then the pullback of $[p]:E\to E$ along this functional, as follows either from Smith form or its index-$p$ kernel lattice. Its Kummer on $m$ is the ordinary Kummer of (2). Different integral lifts have the same mod-$p$ Kummer value.

Use the [whole original point lattice](R1084-the-whole-original-integrated-point-and-exact-mordell-weil-lattice.md)
$$
 M_U=M_K\oplus Q_U,\qquad Q_U\simeq\mathbf Z_p[G_0]/(N_sN_t).
$$
The component of $m_{00}$ in $M_K$ vanishes since $N_sm_{00}=0$ and $M_K$ is $p$-torsion free. Modulo $p$ its other component lies in
$$ \bar Q=k[x,y]/(x^p,y^p,x^{p-1}y^{p-1}),\qquad
 x^{p-1}m_{00}=y^{p-1}m_{00}=0. $$
Examining the constant and the two linear coefficients using these two equations puts $m_{00}$ in $(x,y)^2\bar Q$. Set $T_s=\sum_i i s^i$ and $T_t=\sum_j j t^j$. The identity $xT_s=p-N_s$ gives $T_s\in (x^{p-2})$ modulo $p$ in $k[C_p]$, and the same holds for $t$. Consequently $T_sT_t m_{00}\in (x,y)^{2p-2}\bar Q=0$. Reversing a circle replaces $T_s$ by $-T_s$ modulo $p$ and preserves vanishing. Thus the restriction to $U$ of every global $\beta$-Kummer class is zero by (2). The restriction on $H^1(K,E[p])$ is injective since $E[p](U)=0$ by the original full-image hypothesis. The exact isogeny sequence now gives an injection
$$             H^1(K,E[p])\ \longrightarrow\ H^1(K,T_0^\dagger). \tag{3} $$

In particular $X_1,X_2,Z$ have independent images. Their images are usual. At every original mark of $U$ all three initial elliptic cocycles have zero entire localization. At a study or fixed bad place the circle field splits and the local $\beta$-Kummer is the ordinary elliptic $[p]$-Kummer by the same integral Smith decomposition. At good unramified places all three classes are unramified and their images in the Weil--Châtelet group of $T_0^\dagger$ are zero: an unramified integral torsion cocycle gives an unramified class in the abelian scheme's points and Lang's theorem on the special fiber and smooth lifting give zero. Complex places contribute zero. This proves the protected three-dimensional injection into $\Sha(T_0^\dagger/K)[p]$.

## Returning the specified generator through geometric points

Use the integral lattice pullback
$$ \widetilde L=\{(r,z)\in R\oplus O_{\rm int}: f_L(r)=\pi z\}.
$$
Because $f_L$ is onto, $E\otimes\widetilde L$ is the actual fiber product $B\times_{A,[\pi]} A$: the difference map $R\oplus O_{\rm int}\to O_{\rm int}$ is integrally split over the splitting field. Projection to $B$ is an isogeny with kernel identified with $A[\pi]$ by the second projection. The assignment $(r,z)\mapsto r|_{u=1}$ lands in $\mathfrak m$ and gives a morphism $\widetilde j:B\times_A A\to T_0^\dagger$ over $B\to T_0$. The induced map
$$                         \theta:A[\pi]\xrightarrow{\ \sim\ }\ker\beta        \tag{4} $$
is an isomorphism. Indeed on the integral cokernels of the two index-$p$ inclusions the upper cokernel, identified by $f_L$ with $O_{\rm int}/\pi$, maps to $R_0/\mathfrak m$ by multiplication by $\bar d^{-1}$ in (1); hence its Tor map is invertible. In (4) the upper kernel is identified by the geometric second projection. This fixes the sign without equating Tor coordinates in two separately chosen uniformizer frames.

For $a\in A(K)$ take $b_0\in B(\overline K)$ with $f b_0=a$ and $y_0\in A(\overline K)$ with $\pi y_0=a$. The coboundary of $\widetilde j(b_0,y_0)$ is
$$           j(\gamma b_0-b_0)+\theta(\gamma y_0-y_0). $$
Here the first term uses the inclusion $(B',0)$ and the second the inclusion $(0,A[\pi])$. Thus the image of $j_*\delta_f(a)$ is exactly the **negative** of the image of $\theta_*\kappa_\pi(a)$ in (3). The same identity holds on completed points, since the right side factors through a finite quotient and one may take any integral representative there.

For the actual neutral point $P$ with $N_CP=Z$, take $a=\pi P$. Using the diagonal copy of $E[p]$ in $A[\pi]$, its Kummer is $-\kappa_{E,p}(Z)$. For integral points take $[p]z_0=Z$ and $y_0=P-\Delta z_0$ in the permutation variety $\operatorname{Res}_{C/K}E$: the trace of this difference is zero, its $\pi$-image is $\pi P$, and its coboundary is $-\Delta(\gamma z_0-z_0)$. Tensoring the point norm with $\mathbf Z_p$ gives the identical finite Kummer identity for $p$-completed $P,Z$. Hence under (4) the pushed two-step generator is the image of the **positive** protected $\kappa_{E,p}(Z)$. It is nonzero by (3); the next $\pi$-multiple is zero under this map. The original two-step class and its three independent target classes here belong to the indicated abelian varieties over $K$.
