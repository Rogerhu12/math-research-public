# The essential second cohomology of the full neutral point lattice

**已证明（同步加强的四标签选择下）。** Let $N/K$, $G$, the negative mixed socle $S_2$, and the simultaneous margin image $T$ be as in [the complete point margins](R1084-complete-neutral-point-margins-under-the-two-opposite-block-local-tests.md). Then
$$
 H^2_{\rm cyc}(G,M_N)=\ker\left(H^2(G,M_N)\longrightarrow
             \prod_{H\subset G,\ H\ {\rm cyclic}}H^2(H,M_N)\right)
$$
is a negative plane of order $p^2$. Its two generators are transgressions of actual everywhere-usual elliptic classes over $N$.

## The kernel of each mixed restriction

The integral formula for $T$ splits the two positive base point directions off the entire $M_N$. Indeed the map onto $p\operatorname{diag}W^+$ induced from $T$ has the section $(pv,pv)\mapsto v$. Write $M_N=W^+\oplus L$. If $C/K$ is mixed and $H=\operatorname{Gal}(N/C)$, then
$$ L^H=\mathbf Z_p[G/H]P_C,\qquad H^1(H,L)
   =k\,\operatorname{res}_C X_1\oplus k\,\operatorname{res}_C X_2 . \tag{1} $$
The true negative cyclic point with norm $Z$ generates the regular summand in $M_C$. Both of its margins, and those of its translates, are $Z$, with no component in the positive diagonal lattice. The second equality follows from the entire mixed-field restriction kernel in the margin theorem and $H^1(H,W^+)=0$. The quotient $G/H$ acts trivially on (1) and both cohomology classes are positive.

In the Hochschild--Serre spectral sequence of $1\to H\to G\to G/H\to1$ all $E_2^{i,0}$ with $i>0$ vanish for $L$ because $L^H$ is regular. The filtration of the degree-two restriction kernel has only $E_\infty^{1,1}$ left; there is no incoming differential and the only possible outgoing one lands in $E_2^{3,0}=0$. Thus
$$ K_H=\ker[H^2(G,L)\to H^2(H,L)]
      \simeq H^1(G/H,H^1(H,L))\simeq k^2. \tag{2} $$
These two classes are negative by the positive coefficient convention in (1) and inversion on $G/H$. On $W^+$ the kernel of all cyclic restrictions is zero: $H^2(G,\mathbf Z_p)=\operatorname{Hom}(G,\mathbf Q_p/\mathbf Z_p)$ and two independent lines already detect a character. The cyclically trivial second cohomology of $M_N$ therefore has dimension at most two. The one-line kernel in (2) concerns $L$, with the two trivial directions removed.

## The elliptic transgressions

By [the common strict pair calculation](R1084-the-common-image-of-the-negative-strict-pairs-from-all-mixed-neutral-subfields.md) and the simultaneous margin formula, $\mathcal P=i_*S_2\simeq S_2$ is an invariant negative plane in $\Sha(E/N)[p]$. Each of its elements has a true WC preimage over every cyclic subfield. Over a mixed field the preimage can be taken in the ordinary negative pair whose two centered derivatives are $\operatorname{res}_C X_1,\operatorname{res}_C X_2$. For the two pure fields the full marked graph supplied WC preimages, which suffices here.

Consider $\tau:H^1(N,E)^G\to H^2(G,E(N))$ in inflation-restriction. Positive-degree cohomology on the finite $p$-group is unchanged by passage to the completed global point lattice, by flat tensor and the finite group resolution. Naturality with the preimages puts $\tau\mathcal P$ in $H^2_{\rm cyc}(G,M_N)$. It is injective on $\mathcal P$: if a nonzero element came from a base WC class, take a negative $p$-primary preimage using torsion and the sign projector. Over a mixed $C$ compare its restriction to the prescribed negative linear combination of the two strict classes. Their difference lies in the positive whole kernel (1), and is negative, hence zero. But the centered quotient generator kills every base restriction and sends this negative combination to a nonzero combination of the two independent protected classes. This proves
$$ \mathcal P\xrightarrow[\;\tau\;]{\sim} H^2_{\rm cyc}(G,M_N)=K_H
           \qquad\text{for every mixed }H. \tag{3} $$

## Physical point divisions and the common scalar calculation

Choose the mixed points $m_i$ whose elliptic Kummers over $N$ are the specified $X_i$ restrictions, with the orientation of [the physical overorder](R1084-the-physical-two-direction-overorder-and-its-entire-cohomology-image.md). Then $v_i=m_i/p\bmod L$ are $G$-invariant elements of order $p$ in $L_{\mathbf Q_p}/L$: the residues are invariant on the full point lattice, and the mixed lattice is saturated. Define the bilinear map
$$ e(\chi,a_1 X_1+a_2X_2)
  =[\,g\mapsto\chi(g)(a_1v_1+a_2v_2)\,]
   \in H^1(G,L_{\mathbf Q_p}/L)=H^2(G,L)
$$
for $\chi:G\to k$. For a mixed $\chi$ the displayed cocycle is inflated from $G/H$ with values in $(L_{\mathbf Q_p}/L)^H$. The boundary of $v_i$ in $H^1(H,L)$ is $(h-1)m_i/p$, the negative of the chosen protected WC convention. Its class in (2) is therefore $\chi$ times this protected value. More explicitly the quotient of $(L_{\mathbf Q_p}/L)^H$ by $L_{\mathbf Q_p}^H/L^H$ is $H^1(H,L)$, and this divisible submodule has vanishing positive-degree $G/H$ cohomology since its lattice $L^H$ is regular. Thus $e(\chi,-)$ is an isomorphism to (3) for each nonzero mixed $\chi$.

The common-image calculation makes this bilinear map explicit. Use conjugate linear parameters $U,\bar U$ with $Q$ a nonzero scalar multiple of $U\bar U$ and $T_i\equiv A_i U^3+\bar A_i\bar U^3\bmod Q$. Identify $a_1X_1+a_2X_2$ with $A_1a_1+A_2a_2$ in $k_2=\mathbf F_{p^2}$, and identify $\chi$ with its tangent functional evaluated on $U$. These are two $k$-linear isomorphisms. Normalize the quotient generator by $\chi(t)=1$ and use its centered coordinate $u$. Pairing $N_Hu^{p-2}$ against a linear parameter $D_1$ gives $\chi(D_1)N_G$: decompose the parameter in the kernel and quotient tangent directions and use $N_H(h-1)=0$. Terms with total degree exceeding $2(p-1)$ vanish. Thus the scalar $\ell_C$ used in the common two-row quotient is exactly $\chi(U)$ with this norm and top coefficient convention.

For the arithmetic edge of $\tau(\operatorname{res}_C b)$ in (2), the value at the residual generator is $(t-1)b$ in $\ker[\operatorname{WC}(C)\to\operatorname{WC}(N)]$, up to the one convention for transgression. Indeed extend the representative from $G_N$ to $G_C$ using $b$, and compare its conjugate extensions. Each difference restricts to zero on $G_N$ and so is inflated from $H$; their cohomology classes compose by the cocycle law on the quotient and give the $(1,1)$ edge. The ordinary and centered first derivatives agree on this two-step chain because its first derivative is already invariant. Combining this with the preceding physical Kummer edge and the common two-row quotient identifies $e$, up to one common sign and top functional, with
$$
    (\chi,a_1X_1+a_2X_2)\longmapsto \chi(U)(A_1a_1+A_2a_2)\in k_2 .
$$
The calculation on the mixed directions determines the whole bilinear map because two independent mixed characters span $G^\vee$. It kills no nonzero decomposable tensor. These two actual WC transgressions measure failure of descent of classes over $N$; they do not give two new ordinary classes over $K$.
