# The physical neutral point generates the whole mixed saturation and its complete neutral relative norm

**已证明（原 ordinary bad-prime 假设下）。** 三标签域上原双惯性差点轨的全部 $p^2$ 指数，由中性循环域的一个真点及其共轭补足。沿中性核的整点范数恰为 $\pi^3$ 倍中性点格。沿新增轴的唯一相对 $H^1$ 生成元也有显式点公式，其在全点格上的像为零。

Keep the same three-label $D/K$, original old plane $U$, and full-support quadratic neutral cyclic field $C$, with generators $s,t,u$ of $G=\operatorname{Gal}(D/K)$ on the three marked blocks. Write $H_0=\langle u\rangle$, $H_\nu=\ker\nu$ and choose $\sigma$ on $C/K$ to be the image of $u$. Let $\pi=\sigma-1$, $O=\mathbf Z_p[\sigma]/N_C$, $M_F=E(F)\otimes\mathbf Z_p$, and
$$K_{st}=\ker(N_s:M_D\to M_D)\cap\ker(N_t:M_D\to M_D),\qquad
Q_C=\ker(N_C:M_C\to M_K).$$
All point-lattice inclusions use restriction to the larger field. Use the [mixed integral point and its two-place saturation](R1084-three-label-mixed-point-lattice-its-two-digit-saturation-and-the-actual-relative-norm.md). It supplies a true point $P_*$ with both original old norms exactly zero, agreeing to preset precision with the physical $(s-1)(t-1)w_L$, and the lattice
$$
Q_*=\mathbf Z_p[G]P_*\simeq\mathbf Z_p[G]/(N_s,N_t),\qquad
T=K_{st}/Q_*\simeq k[\epsilon]/\epsilon^2 .
$$
Here $Q_*$ is free as a $\mathbf Z_p[H_0]$-module, and $g\in G$ acts on $T$ as $1+\nu(g)\epsilon$ up to common rescaling. Take that construction with sufficiently many coefficient places for the residual uniformizer reading below. By the [quadratic neutral theorem](R1084-full-conductor-quadratic-neutral-and-exact-three-label-original-orbit.md), the completed point $P\in M_C$ can be chosen to have $N_C P=Z$. Use its negative sign projection, which preserves the same norm. Then $Q_C=O\pi P$: modulo $p$, $\pi^{p-1}P=N_C P$ is nonzero in the true point lattice, so the $\pi P$ orbit realizes all $p-1$ independent dimensions of the faithful norm-zero lattice, whose rational character multiplicity is one.

## A single integral $H^1$ generator

The fully integral exact sequence $0\to Q_*\to K_{st}\to T\to0$ gives
$$
H^1(H_0,K_{st})\xrightarrow{\ \sim\ } H^1(H_0,T)
   = T/(u-1)T\simeq k.
$$
Both outer higher groups for $Q_*$ vanish by freeness. The norm on $T$ is zero, using $p$ odd, $pT=0$ and its square-zero action. The isomorphism sends a cyclic cocycle to the image of its value at $u$.

Set $a=(u-1)P$. Both $s$ and $t$ project to generators on the neutral cyclic field, so $N_s P=N_t P=N_C P=Z$. Consequently $a$ belongs to $K_{st}$ and $N_u a=0$. This represents a nonzero class in the displayed $H^1$. Otherwise $a=(u-1)k_0$ for $k_0\in K_{st}$, giving $P-k_0\in(M_D)^{H_0}=M_U$; the invariants equality follows from flatness of $\mathbf Z_p$ on the finitely generated global point groups. Yet
$$N_sN_t(P-k_0)=pZ,$$
whereas the [whole original plane theorem](R1084-the-whole-original-integrated-point-and-exact-mordell-weil-lattice.md) gives $N_sN_t M_U=p^2 M_K$. The fixed negative point $Z$ is primitive. Hence $a$ generates $H^1(H_0,K_{st})$. Its image in $H^1(H_0,M_D)$ is zero by its original formula as the coboundary of the true point $P$.

The image of $a$ generates $T/(u-1)T$, so it generates all of $T$ over $k[u]$ since $(u-1)^2T=0$. Its integral $G$-orbit is exactly $Q_C=O\pi P$. Therefore
$$
              K_{st}=Q_*+Q_C,\qquad Q_*\cap Q_C=\pi^2 Q_C.          \tag{1}
$$
Indeed the latter kernel is an $O$-submodule of the free rank-one $Q_C$ with quotient of order $p^2$. The entire failure of the specific physical $Q_*$ to be saturated is thus obtained from the actual neutral cyclic field. Projection to any rational character complementary to this field gives the same projected lattice for $K_{st}$ and $Q_*$.

## The norm in the neutral direction

Invariants under $H_\nu$ in $K_{st}$ equal $Q_C$. This follows from $(M_D)^{H_\nu}=M_C$ and the two nontrivial norm maps both becoming $N_C$ on $M_C$. To calculate the actual norm of $Q_*$, use the integral projected parent $V$ at $C$ in the [quadratic Heegner coefficient calculation](R1084-the-integral-split-circle-lift-reads-the-full-quadratic-heegner-coefficient.md). It represents the complete projected signed old parent at the needed precision and has $V=\pi^2 f(\sigma)P$ with $f(1)$ a $p$-unit. Consequently the true point $N_{H_\nu}P_*$ is congruent in $M_C$ to
$$
                 (\sigma^{\nu(s)}-1)(\sigma^{\nu(t)}-1)V
$$
at the chosen precision (with $\nu(u)=1$). The comparison is first valid over $L$ and then in $M_C$, saturated in $M_L$. It holds at arbitrary preset finite depth with the preliminary mark budget. Both displayed factors are uniformizers of $O$. The comparison therefore has valuation three in the fixed lattice $Q_C=O\pi P$. Even one remaining rational $p$-place distinguishes this valuation from four since $p-1>4$. An alternative generator normalized by a group translate or an augmentation unit changes the leading residue by a unit only. Thus $N_{H_\nu}Q_*=\pi^3 Q_C$. On $Q_C$ itself $H_\nu$ acts trivially and has order $p^2$. From (1),
$$
 N_{H_\nu}K_{st}=\pi^3 Q_C+p^2 Q_C=\pi^3 Q_C,\qquad
 \widehat H^0(H_\nu,K_{st})=Q_C/\pi^3 Q_C.                         \tag{2}
$$
These are invariant and norm groups of an actual completed point lattice. Equation (2) does not assert a length-three subgroup in the faithful usual $\Sha$, which has its separate two-step calculation.
