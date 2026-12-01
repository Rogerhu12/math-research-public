# The full integrated neutral coefficient is a point and determines the whole norm-zero point lattice

**已证明（同一原分母预算及两个纯轴高精度比较成立的加强选择下）。** Fix the four-label construction and a desired final finite depth. Use [the high-depth comparison on both inactive axes](R1084-both-inactive-axis-specializations-equal-the-true-ordinary-faithful-selmer-groups.md) at a sufficiently high preliminary depth. Let $N/K$ be the resulting bicyclic neutral field, $G=\langle s,t\rangle$, $R=\mathbf Z_p[G]$, $x=(s-s^{-1})/2$, $y=(t-t^{-1})/2$. The complete negative integrated Heegner coefficient over $N$ agrees at the specified depth with the Kummer of an actual completed point $w\in M_N^-$, without first multiplying the coefficient by $xy$. We determine the entire norm-zero lattice using this point, with one explicit correction if its complete norm is nonzero. This is a statement at an arbitrarily prescribed comparison depth for the corresponding choice of the conductor.

## Recovery before multiplying by a label

At preliminary depth $b$ let $\mathcal W_b$ denote the actual negatively projected integrated coefficient specialized to $G$. This is the global cohomology class with the full $R/p^b$ label. Its augmentation satisfies the original full transverse conditions, the supplementary finite conditions and the fixed study and bad conditions. By the three protected finite-depth basis theorem its negative part is on the genuine Kummer line of the original point $Z$. Its Kummer over $K$ is consequently a point at the requisite finite depth. This assertion does not require that the raw augmentation vanish integrally.

For each degree-$p$ subfield $C$ of $N$, compose the actual coinvariant map on labels with the quotient of $\mathbf Z_p[\operatorname{Gal}(C/K)]$ by its diagonal norm. This is the integral label of the faithful dual norm variety $A_C^\vee$. At a mixed $C$ every original block is active and the three-slot local conditions are exactly ordinary for this faithful character, at the working precision. At each pure $C$ the high-depth inactive-axis comparison cited above gives equality of the entire ordinary faithful solution group with the full marked specialization. In particular the actual image of $\mathcal W_b$ is ordinary there also; the proper conductor has not been replaced by the full support. Each faithful usual Sha is $(O/\pi^2)^2$, hence killed by $p$, since $p$ has cyclotomic valuation $p-1$. Reducing the coefficient depth by one sends each of these actual Selmer images to a point Kummer. The change of depth multiplies the WC image by $p$, by the finite Kummer diagram.

There is one integral return bound for all the character projections. In addition to augmentation write $\operatorname{ev}_C:R\to O_C$ for the preceding integral evaluation. Choose one faithful character $\chi_C$ for its full orbit. The map back on the faithful label is
$$ o\longmapsto
      \sum_{g\in G}\operatorname{Tr}_{O_C/\mathbf Z_p}
                  (o\,\chi_C(g)^{-1})[g]. $$
The trivial label maps back by multiplication by $N_G$. These maps are integral and equivariant; their sum after the forward evaluations is exactly $p^2$ times the identity by finite Fourier orthogonality. They are the completed label maps on the actual elliptic twists and take point Kummers to point Kummers; equivalently their coefficients on the original integral cyclotomic and group orders are integers before completion. At depth $b-1$ the class $p^2\mathcal W_{b-1}$ is therefore a genuine point Kummer on $N$. Reducing twice further kills the WC image of $\mathcal W_{b-1}$ itself. Consequently, taking $b\ge J+3$ and all the original raw norm and wrap budgets before prime selection gives a true $w\in M_N^-$ which represents $\mathcal W_J$. The signed projector is integral at $p$. Actual discrete points may be chosen to give any of these finite Kummers; the lattice equalities below are on the completed Mordell--Weil groups.

## A norm correction preserving all relevant characters

Write $M=\ker N_s\cap\ker N_t\, M_N$, $\Lambda=R/(N_s,N_t)$. The [physical overorder theorem](R1084-the-physical-two-direction-overorder-and-its-entire-cohomology-image.md) gives $M=T_0z$ for the specified negative two-difference point $z$ and the order $T_0=I^{-1}\supset\Lambda$, where $T_0/\Lambda=A^\vee$ for $A=k[x,y]/(Q,(x,y)^3)$. Centered frame units may be fixed so that $xyw$ and $z$ give the same Kummer at the common depth. Since $M$ is saturated in $M_N$,
$$ xyw=u_0z,\qquad u_0\in1+p^JT_0. \tag{1} $$
A different fixed centered unit changes $u_0$ by the corresponding unit and leaves the following argument intact.

Take the point $m_Z=a z$ in the physical mixed orbit chosen by the third top-coordinate construction of [the three orbit restrictions](R1084-both-protected-classes-in-the-complete-neutral-heegner-point-orbit.md). Here $a$ can be lifted as a homogeneous polynomial of degree $2(p-1)-4$ in the centered generators: this is the multiplier of the quadratic third entry to the top $2(p-1)-2$. Its other two products vanish in the residual truncated algebra. Then $pY_Z=Z-m_Z$ on $N$ and both individual margins of $Y_Z$ equal $Z$. By [the full point margin theorem](R1084-complete-neutral-point-margins-under-the-two-opposite-block-local-tests.md) the negative full norms are precisely $p\mathbf Z_p Z$. Write $N_G w=p u Z$ and set $w_0=w-uY_Z$. Thus $N_Gw_0=0$. This correction may change the original residual coefficient, which was represented by $w$.

Both pure faithful projections of $Y_Z$ vanish because its two margins are the diagonal base point. In the mixed components
$$ xyw_0=(u_0+u\,xy a/p)z . $$
The scalar $xy a/p$ belongs to $T_0$ since $xyY_Z$ is a genuine mixed point. On every mixed cyclotomic component each centered variable has valuation one, and $p$ has valuation $e=p-1$, so $xy a/p$ has valuation at least $e-2>0$. It follows that the indicated scalar is still a unit of $T_0$: it lies in this finite free order, and its determinant is a product of cyclotomic unit norms. Hence
$$                         M=T_0 z_0,\qquad z_0=xyw_0 . \tag{2} $$

## Generating all the norm-zero margins

Write $\mathcal O=R/(xy)$, $d'=(P_s,P_t)$ for the pair of simultaneous witnesses, and $W=M_K$. The full margin image determined in the cited theorem is
$$ (p,Q)\mathcal O d'\ \oplus\ p\operatorname{diag}W^+ . $$
Use a lift of the quadratic $Q=\alpha x^2+\beta xy+\gamma y^2$ with $p$-unit $\alpha,\gamma$. The zero-total-norm part of this image is exactly $Q\mathcal O d'$. Indeed the positive diagonal must vanish, and for an element $p f+Q g$ of zero augmentation one has $\operatorname{aug}(f)=0$. Since $xy=0$ and $Qx=\alpha x^3$, $Qy=\gamma y^3$, the terms $p x,p y$ belong to $(Q)$; on the corresponding single-axis augmentation ideal this follows from the true cyclotomic relation $p x\in x^{e+1}\mathbf Z_p[C_p]$ and likewise for $y$. Conversely every multiple of $Q$ has zero augmentation.

The margin of $w_0$ generates this whole ideal. For example on the pure $s$ faithful component the negative horizontal coordinate of the physical array has leading term $\lambda\alpha x^2$ with $\lambda\ne0$, by the original common-scale Heegner Hessian. It still has exact valuation two in that coordinate in the recovered point. The coherent projected $P_s$ is primitive and has a unit in the negative horizontal coordinate: at augmentation of the full cyclic label its norm is $Z$, and its genuine pure faithful coordinate is unchanged on passage to the shared full marked chart. Equivalently specialize the normalized full- and pure-support cochains as in the high-depth axis comparison, retaining the common supplementary horizontal normalization. Consequently the coefficient of $P_s$ in this pure faithful margin has valuation exactly two. Subtracting $uY_Z$ did not change that coefficient. If the resulting pair is written $Q f d'$, then $f$ has unit pure $s$ value, so its augmentation is a unit modulo $p$. The local order $\mathcal O$ therefore has $f\in\mathcal O^\times$. This proves the assertion about all margins using one physical coefficient, without replacing different pure finite characters by the same ordinary lattice.

Let $K_0=\ker(N_G:M_N\to M_K)$. Taking the kernel of the now surjective point margin from $Rw_0$ gives
$$ K_0=Rw_0+M . \tag{3} $$
Each mixed faithful component of $w_0$ is nonzero by (2), and both pure components are nonzero since the margin is a generator of $(Q)$. Its rational annihilator consists precisely of the trivial character. Integrally $Rw_0\simeq R/\mathbf Z_pN_G$.

## The exact integral overlap and the full point group

An element $r w_0$ of $Rw_0$ is in $M$ if and only if both its pure nontrivial evaluations vanish. On the group-ring representative this means $r(s,1)=c_sN_s$ and $r(1,t)=c_tN_t$. Their common augmentation gives $c_s=c_t$. The intersection of the two kernels of the integral axis evaluations is $xyR$, as can be seen in the tensor group-ring basis. Thus every such representative is an element of
$$ xyR+\mathbf Z_p\,(N_s+N_t-p). $$
On $w_0$ the second term acts purely on the mixed components, where it gives $-p w_{0,\rm mix}=-p z_0/(xy)$. It follows that
$$ M\cap Rw_0=\big(\Lambda+\mathbf Z_p\,p/(xy)\big)z_0 . \tag{4} $$
This extra fractional generator has order exactly $p$ modulo $\Lambda$. Specifically $p^2/(xy)$ is a unit times $x^{e-1}y^{e-1}$ modulo $p\Lambda$, by the two monic cyclotomic relations $p=x^e U_x,\ p=y^e U_y$ with integral units. This top coefficient is nonzero, whereas $p/x,p/y$ are integral. Hence the extra line is the unique augmentation socle in $T_0/\Lambda=A^\vee$.

In the rational regular representation with its trivial component removed, extend mixed scalars by zero at the pure components. Equations (2)--(4) give the actual integral module
$$
 K_0=\big((R/\mathbf Z_pN_G)+(xy)T_0\big) w_0,\qquad
 K_0/Rw_0\simeq (A^\vee/\operatorname{soc}A^\vee)\,z_0,
 \qquad [K_0:Rw_0]=p^4 . \tag{5}
$$
The sum of the two displayed coefficient lattices is itself an order: the first is an order, its action on the mixed components is through $\Lambda$, and the product of two elements of $(xy)T_0$ again belongs to $(xy)T_0$. Finally
$$ M_N=W^+ \ \oplus\ \big(K_0+\mathbf Z_p Z+\mathbf Z_pY_Z\big),\qquad
                    pY_Z=Z-a z ,
$$
and the index of $K_0+\mathbf Z_p Z$ in the second summand is exactly $p$, by the complete norm of $Y_Z$. This describes the gluing to the genuine base point and the original two independent positive base directions. Only $w$ represents the unaltered full integrated coefficient to the prescribed depth. Formula (5) uses its stated norm correction.
