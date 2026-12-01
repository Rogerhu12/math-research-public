# Two strict ordinary positive classes have opposite prescribed traces on the two cyclic axes

**已证明（同时冻结两个纯轴并取原混合二次系数 $B=0$ 的选择下）。** Use $G=\operatorname{Gal}(N/K)=\langle s,t\rangle$, $e=p-1$, and the full strict finite graph of [the complete residual comparison](R1084-the-entire-marked-residual-kernel-on-the-neutral-field-is-strict-ordinary.md). For each protected $X=aX_1+bX_2$ we construct an actual positive class in $\Sha(E/N)[p]$ with a strict finite lift, with respective corestrictions to $C_s,C_t$ equal to $\operatorname{res}_{C_s}X,-\operatorname{res}_{C_t}X$. These two anti-diagonal directions are independent of the positive divisible diagonal directions. Their images test the whole positive image of the mixed norm variety nondegenerately.

## A simultaneous construction in the full elliptic label

In the full graph put $R=k[x,y]/(x^p,y^p)$ in centered coordinates and denote the true entries $(D_{12},D_{13},D_{23})$ by $H,F,L$. Use the realization from [the two positive horizontal slots](R1084-the-whole-ordinary-sha-group-on-the-two-direction-norm-variety-has-representatives-in-just-the-two-positive-horizontal-slots.md) with the actual selected $Q=d x^2+C y^2$ anisotropic and $dC\ne0$. The node $k[[x,y]]/(H)$ is $k+y k_2[[y]]$ in its normalization, with $k_2=\mathbf F_{p^2}$. Write $x=y\,r(y)$, $r(0)=\lambda$; then $\lambda^p=-\lambda$ and $\lambda^e=-1$. For example this follows directly by solving $H(y r,y)/y^2=0$ at either of the simple conjugate roots of $d r^2+C$ and using the nonreal residue of $r$ to generate every positive-degree coefficient. The two odd elements $F,L$ have order three on this branch. With $f=F/y^3$ and $l=L/y^3$ their constants are linearly independent over $k$, since their cubics are independent modulo $Q$ times linear forms.

In the full label the two circle relations in this node generate $y^p k_2[[y]]$: at degree $p$ the two coefficients are $1$ and $\lambda^p$, independent over $k$, and a generator times the maximal ideal accounts for every higher degree. Thus $C_{\rm full}=R/(H)$ has the indicated truncated node with arbitrary $k_2$ coefficient in degree $e$. Top coefficient pairing on $R$ identifies $\operatorname{Ann}_R(H)$ with the ordinary $k$-linear dual of $C_{\rm full}$. For any $c\in k_2$ take the following two genuine functionals on this quotient:
$$
 U_1(v)=\operatorname{Tr}_{k_2/k}[y^e]\,c\,l\,v,\qquad
 U_2(v)=-\operatorname{Tr}_{k_2/k}[y^e]\,c\,f\,v .
$$
Their representing elements $g_1,g_2$ of $R$ satisfy $Hg_1=Hg_2=0$ and $Fg_1+Lg_2=0$ exactly, since $F l=L f$ in the normalization. The vector $(g_1,g_2,0)$ therefore belongs to the full actual kernel, and is strictly ordinary on $N$ by the cited comparison. We use its positive projection. In the centered physical chart $H$ is even and $F,L$ are odd; uniqueness of the branch with specified tangent gives $r(-y)=r(y)$ and $f,l$ are even series. The top degree $e$ and the full two-variable top are even, so the displayed class is already positive in the two positive physical rows.

All lower terms of $g_i$ have degree at least $e$, since every functional vanishes on the $(e+1)$-st power of the maximal ideal. On setting $y=0$ the only surviving coefficient is that of $x^e$, paired against $y^e$. On setting $x=0$ the surviving coefficient of $y^e$ is paired against $x^e=-y^e$ in the node in degree $e$. Hence the two actual projections are
$$ (x^e a,x^e b,0),\qquad (-y^e a,-y^e b,0),\qquad
 (a,b)=(\operatorname{Tr}(c l(0)),-\operatorname{Tr}(c f(0))).
$$
This pair runs through $k^2$. Each top monomial is exactly the cyclic norm in the residual centered coordinates. A norm times a normalized horizontal lift represents the restriction of its original protected base value. The two coefficient projections implement the actual two partial corestrictions. This proves the asserted opposite signs and entries as elliptic WC classes. Each axis has zero base capitulation, so neither nonzero entry is lost.

## The entire positive finite group seen by strict representatives

Write $\mathcal S_1^+$ for the positive WC subgroup with a strictly zero order-$p$ Selmer lift at every old branch. The strict comparison gives dimension six. The point kernel on the original base is the protected plane, and each $X_i$ comes from a genuine divisible positive system. Choose a base order-$p^2$ lift of $X_i$ in this system with its protected finite cohomology lift locally zero through the prescribed depth. Its restriction to $N$ has order $p$ in WC because $[X_i]$ dies on $N$; its two partial cores are both the corresponding restriction of $[X_i]$. This class has a strict order-$p$ lift: the depth-two finite representative reduces to the Kummer of the true mixed $m_i$, which is locally zero through depth two. Subtract the depth-two Kummer of $m_i$ and pass into the order-$p$ coefficient subgroup. At all old places the coefficient inclusion on $H^1$ is injective since the residue field contains all $E[p^2]$. These two diagonal classes give a divisible, independent plane.

The positive image from $\Sha(B/K)$ has dimension two: its domain has dimension four and the positive part of the actual margin kernel $D_0$ has dimension two. All its local representatives can be taken strict by the faithful local comparison and the multiplier $xy$, and its two partial norms are zero. The two diagonal and two anti-diagonal directions just calculated are independent modulo this image. The six-dimensional count consequently gives an exact sequence
$$
 0\longrightarrow i_*\Sha(B/K)^+\longrightarrow\mathcal S_1^+
 \stackrel{(\operatorname{cor}_{N/C_s},\operatorname{cor}_{N/C_t})}{\longrightarrow}
      \operatorname{res}_{C_s}\langle X_1,X_2\rangle\oplus
      \operatorname{res}_{C_t}\langle X_1,X_2\rangle\longrightarrow0. \tag{1}
$$

## Evaluating the finite pairing at the same mixed variety

Identify $B^\vee$ with $B$ by the centered pair of odd differences. The isomorphism is self-dual for the actual elliptic polarization and group-ring trace: inversion negates both factors and fixes their product. The map $i^\vee$ from the full elliptic label is the quotient onto $\bar\Lambda=k[x,y]/(x^e,y^e)$. On the residue top pairings its transpose on test polynomials is multiplication by $xy$. The projected first slot at a node test $v$ is consequently
$$
 U_1(xy\,v)=\operatorname{Tr}[y^{e-2}]\, c\,r(y)\,l(y)\,v . \tag{2}
$$
The mixed-label node $C_{\rm mix}=\bar\Lambda/(H)$ has in degree $e$ the quotient $k_2/k$, and all degrees at least $e+1$ vanish. This time $x^e/y^e$ has ground-field constant $-1$, so the ideal of the two circle equations is $k y^e+y^{e+1}k_2[[y]]$ in the node.

Every actual mixed point whose residual horizontal vector has third slot zero has first two coordinates $(L h,-F h)$ for $h\in\operatorname{Ann}_{\bar\Lambda}(H)$. Indeed the integral model on $R_0=\mathbf Z_p[G]/(N_s,N_t)$ has integral kernel $I^{-1}(L,-F,H)$ and its reductions equal the actual point reductions. If $H u\in pR_0$ for that multiplier, then $u\in R_0$ because $p/H\in R_0$. The latter follows from the elementary cokernel of multiplication by $H$ proved in the two-slot calculation. Thus its residue $h$ is integral and $Hh=0$. On identifying this annihilator with $C_{\rm mix}^\vee$, the first slot of every such point vanishes on all $v\in\operatorname{Ann}_{C_{\rm mix}}(L)$.

In (2) choose $v=y^{e-2}v_0$ with arbitrary $v_0\in k_2$. This test is genuine on the node and is annihilated by $L$, which has degree three. For $c\ne0$ the value is nonzero for some $v_0$, because $\lambda l(0)c\ne0$ and the field trace pairing is perfect. Hence the two anti-diagonal classes have linearly independent images under $i^\vee$ in the positive mixed WC group. By functoriality of Cassels--Tate their images annihilate the positive kernel $D_0^+$, and the annihilator has dimension two in the finite four-dimensional positive mixed group. They therefore give its entire annihilator. In particular the actual elliptic Cassels--Tate pairing on the two-dimensional image $i_*\Sha(B/K)^+$ against these two opposite-trace classes is perfect. The first plane is isotropic, since $i^\vee i$ acts by a unit times $xy$, which annihilates the entire positive group of $B$. Thus their four-dimensional span is nondegenerate.

The two divisible classes in (1) pair trivially with everything. They are exactly the radical of the restriction of the elliptic Cassels--Tate pairing to $\mathcal S_1^+$, and consequently the only elements of this strict subgroup in the global maximal divisible subgroup. These conclusions determine the signs and the two genuine positive finite testers inside the original elliptic group; they do not identify the corresponding classes at other conductors.
