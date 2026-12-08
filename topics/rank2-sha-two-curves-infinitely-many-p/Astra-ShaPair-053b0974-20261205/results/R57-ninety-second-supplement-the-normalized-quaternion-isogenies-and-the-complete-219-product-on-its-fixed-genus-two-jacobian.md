# The normalized quaternion isogenies and the complete 219 product on its fixed genus-two Jacobian

Put $d=219,\ E:y^2=x^3-d^2x,\ K=\mathbf Q(i)$. Write $T_0=(0,0),T_+=(d,0),T_-=(-d,0)$. Use the smooth projective curve and the two degree-two maps of the [ninety-first supplement](R57-ninety-first-supplement-one-genus-two-point-for-the-original-219-pair-and-its-two-poincare-divisors.md),
$
 C:\quad d s^2=3(r^2-1)(2r^2+1)(r^2+2),\qquad \phi=(\phi_1,\phi_2):C\longrightarrow E^2,
$
$
 \phi_1=\left({d(1-r^2)\over r^2+2},{d^2s\over(r^2+2)^2}\right),
 \quad
 \phi_2=\left({3dr^2\over r^2+2},{2rd^2s\over(r^2+2)^2}\right).
$
In particular $R_*=(13/5,396/125)$ maps to $P=(-144,1980)$ and $Q=(507,10296)$. Let $J=\operatorname{Jac}(C)$, with its principal polarization. We use the Hamilton matrix
$
 \rho(\beta)=
 \begin{pmatrix}a+bi&-c-ei\\c-ei&a-bi\end{pmatrix},
 \qquad \beta=a+bi+cj+ek .
$
For every auxiliary prime $q$ of the R3 four-colour product take its exact normalized $q+1$ quaternions: $N\beta=q,\ a\equiv1\bmod4,\ b,c,e$ even. All statements of specialization below omit the fixed finite set of bad primes for these curve and point markings. No study prime or angular logarithm is needed for the equalities on this curve.

## The fixed dyadic comparison

Use $\phi_*$ for the two pushforwards from $J$ and $\phi^*$ for the sum of the two pullbacks from $E^2$. We have $\phi_*\phi^*=[2]$ and $\phi^*\phi_*=[2]$. For the first equality the diagonal entries are the degrees and the mixed entries vanish: the automorphism $(r,s)\mapsto(-r,s)$ fixes $\phi_1$ and negates $\phi_2$, so the mixed homomorphism from $E$ to $E$ is its own negative. Both maps are therefore isogenies, giving the other equality; they are dual for the two principal polarizations and each has degree four. The kernel of $\phi^*$ is the graph of the following actual automorphism of $E[2]$:
$
 F:T_0\longmapsto T_+\longmapsto T_-\longmapsto T_0 .
$
In fact above $r^2=1$ the images are $T_0,T_+$; above $r^2=-1/2$ they are $T_+,T_-$; above $r^2=-2$ they are $O,O$. Each entry is the actual entire fibre of the relevant elliptic map at the indicated point (two distinct Weierstrass points, each of multiplicity one). The equalities between pulled-back divisor classes prove the two graph relations, and degree four proves the kernel assertion. Thus $J=E^2/G,\ G=\operatorname{graph}(F)$, and the canonical polarization pulls back to twice the product polarization.

For the Hurwitz surface use its explicit right Gaussian lattice in the original basis $1,j$. Its index-two over-lattice of $\mathbf Z[i]^2$ adds the class of $((1+i)/2,(1+i)/2)$, since conjugation of a single numerator or a change of its sign does not change this class. On $E^2$ this is exactly $H=\langle(T_0,T_0)\rangle$: the only nontrivial point fixed by $i$ on $E[2]$ is $T_0$. Denote the quotient by $A_d$, with the polarization whose pullback is twice the product one. This uses the common quadratic twist of the original Hurwitz surface; it identifies with that surface over $K(\sqrt d)$ in its actual Gaussian basis. In particular where $d$ is nonsquare modulo $q$ one must retain the twist on Frobenius.

The principal quotients of degree two of this type-$(1,2)$ polarized surface are the three maximal isotropics of $E^2[2]$ containing $H$. They are
$
    \langle T_0\rangle^2,\qquad \operatorname{graph}(1),
             \qquad \operatorname{graph}([i]|_{E[2]}).
$
Indeed $H^\perp/H$ has dimension two and these are three distinct isotropic planes. All three quotients with induced polarizations are products. This follows respectively from the maps $(1+i)I$, $(x,y)\mapsto(x+y,x-y)$, and $(x,y)\mapsto(x+iy,x-iy)$ on $E^2$, all pulling back the product polarization to twice itself. In particular the principal polarization of $J$ does not come from one such degree-two quotient. There is instead a fixed actual isogeny
$
 A_d\xrightarrow{(1+i)I}E^2\xrightarrow{\phi^*}J
$
of degree eight pulling back $\lambda_J$ to $2\lambda_{A_d}$. The first arrow means descent from the displayed endomorphism of $E^2$, and has degree two.

Every normalized $\rho(\beta)\equiv I$ on $E^2[2]$, so it preserves both $H$ and $G$ and descends to the two surfaces. Both descents have polarization multiplier $q$ because $\rho(\beta)^\dagger\rho(\beta)=qI$. The degree-eight map intertwines these endomorphisms individually: the first map is scalar and the second a quotient by a stable subgroup. On $J$ there is also the explicit formula
$
 \beta w=w+\phi^* {\,\rho(\beta)-I\over 2}\phi_*w.
$
The matrix in the middle is a Gaussian integral endomorphism of $E^2$. This identification gives the actual images of arbitrary divisor classes, not just their eigenvalues in a Hecke algebra. It does not identify the entire integral Hurwitz order with a suborder of the principally polarized Jacobian.

## Reading all four colours on the actual two-torsion

Use the exact sequence
$
 0\longrightarrow L=E^2[2]/G\longrightarrow J[2]
       \xrightarrow{\phi_*}G\longrightarrow0 .
$
In quotient coordinates the last map takes the image of $X\in(\phi^*)^{-1}(J[2])$ to $2X$. Identify $G$ with $E[2]$ by $t\mapsto(t,Ft)$, and $L$ with $E[2]$ by $(x,y)\mapsto y-Fx$. The two induced actions of $\beta$ on the ends are the identity. The resulting map $U_\beta:G\to L$ of their extension equals
$
 U_\beta(t)=\big[(\rho(\beta)-I)(t,Ft)/2\big]
             ={c\over2}Ft+{b\over2}s_0t,\qquad s_0=[i]|_{E[2]} .
$
Here the division is of the integral matrix, before application to a two-torsion column. To see this, $s_0$ fixes $T_0$ and exchanges $T_\pm$, so $s_0Fs_0=F^2$ and $1+F+F^2=0$. The $c/2$ term is $I+F^2=F$, the $b/2$ term is $s_0F+Fs_0=s_0$, the $e/2$ term is $s_0+Fs_0F=0$, and the diagonal scalar drops out. The two displayed endomorphisms of $E[2]$ are linearly independent. In the original quaternion marking the three bits for $h(\beta)$ are $(b/2,c/2,e/2)$ modulo their simultaneous translation by $(1,1,1)$. The norm gives
$
 {b\over2}+{c\over2}+{e\over2}=(q-1)/4\pmod2 .
$
For a fixed $q$ this recovers the entire original colour from the actual action on $J[2]$. The third bit must not be set to the same expression for the two different congruence classes $q=1,5\bmod8$.

This action also determines the change in each actual symmetric theta line. Use $(T_+,T_-)$ as the basis of $E[2]$, $I_0=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ for its alternating pairing, and put $w=Ft$. The perfect pairing between $L$ and $G$ is $l^t I_0 w$; it follows from the Weil pairing on $E^2[2]$ and the quotient by the maximal isotropic $G$. The map just calculated is $D=(c/2)I+(b/2)s_0F^{-1}$ in these coordinates. For an odd theta characteristic its quadratic form restricts to $f^t I_0 l$ on $L$, for some $f\ne0$: a quadratic form with a totally isotropic Lagrangian is even. Each nonzero $f$ gives two odd characteristics, differing by $f\in L$. The quadratic form after composition with $\beta$ differs by the linear functional
$
 f^t I_0Dw+w^t I_0Dw .
$
The difference is the translation in $L$ by $(c/2) f+(b/2)(s_0F^{-1} f+T_-)$. Indeed in the chosen basis $s_0F^{-1}=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$, self-adjoint for $I_0$, with diagonal of $I_0s_0F^{-1}$ equal to $(1,0)$. In particular the pair for $f=T_-$ is exchanged according to $c/2$, and the pairs for $f=T_+,T_0$ according to $(b+c)/2$.

Concretely these are respectively the pairs $r=\pm1,\pm i/\sqrt2,\pm i\sqrt2$. The differences of the two Weierstrass points in each pair belong to $L$; call them $D_1,D_2,D_3$. Their sum is zero by the hyperelliptic description of the two-torsion. Pulling back $T_0$ and $T_+$ by $\phi_1$ gives $D_1+D_3=D_2=T_+$ and $D_2+D_3=D_1=T_-$ in the chosen $L$, whence $D_3=T_0$. A Weierstrass point is its actual odd theta characteristic $\mathcal O_C(W)$; two in one pair differ by $D_i$, so that $f=D_i$. For the symmetric theta line $L_W$ on $J$, the change recorded here is the two-torsion degree-zero line $\beta^*L_W\otimes L_W^{-q}$. Its quadratic sign on $J[2]$ is exactly the difference above by functoriality and oddness of $q$. Equality of individual sections of the higher-dimensional systems $|q\Theta|$ is a further matter.

## The full residue as a value of explicit fixed rational functions along the marked curve

Use the original four R3 rational functions $R_h(X,Y)=\prod_J F_J(X,Y)^{4{\bf1}_{c(J)=h}-1}$, including the original old labels, with the 48 unoriented $J=(A,B,C')$, $A>0$, and
$
 F_J(X,Y)=-(B+C'i)X^2-2AiXY-(B-C'i)Y^2 .
$
Each $R_h$ is homogeneous of degree zero. Define a genuine rational function on the fixed curve by $g_h(R)=R_h(1,r(R))$, with the projective extension at $r=\infty$. Define a function $G_h\in K(J)^\times$ by the symmetric-square formula
$
   G_h([R_1+R_2-K_C])=g_h(R_1)g_h(R_2).                              \tag{1}
$
Riemann--Roch gives a unique effective degree-two divisor in every nonspecial degree-two class. Thus this symmetric rational function descends birationally from $\operatorname{Sym}^2 C$, without choosing an individual lift of an old quadratic root to the genus-two curve. For example its value is computed by a resultant on the Mumford polynomial with roots $r(R_1),r(R_2)$, applying the original numerator and denominator of $R_h(1,r)$. If $\operatorname{div}g_h=\sum n_D[D]$, its divisor on $J$ is $\sum n_D\Theta_D$, where $\Theta_D=\{[D+R-K_C]:R\in C\}$. This follows on the open where the degree-two representative is unique, and its complement on $J$ is the single point $O$. This fixes the scalar in (1) separately for each old $h$.

The Abel map $\operatorname{Sym}^2 C\to J$ is the blow-up of $O$ in genus two; its exceptional curve is the canonical pencil $|K_C|$ of pairs $R+\iota R$. The direction associated to this pair is the canonical Gauss image of $R$: its annihilator in $H^0(C,\Omega^1)$ is the one-dimensional space of differentials vanishing along $R+\iota R$. This description also follows by differentiating the Abel map on the two summands at a non-Weierstrass pair and extending over the remaining points. In the coordinates on $\operatorname{Lie} E^2$ given by $\phi_*$ and the common invariant differentials, that direction is the column $(r,-1)^t$. Indeed $x_2=d-2x_1,\ y_2=2r y_1$, so $\phi_2^*(dx/2y)=-\phi_1^*(dx/2y)/r$. Its annihilator is the row $(1,r)$. Since $r(R)=r(\iota R)$, (1) on the exceptional curve is precisely
$
          G_h|_{\mathrm{exc}}(v)=R_h(\operatorname{ann}v)^2 .         \tag{2}
$
This statement is about the pullback rational function at directions where the right side is finite and nonzero. It extends regularly there: at both support points in the pair the two individual $g_h$ are regular units, so the symmetric product is a unit even at doubled Weierstrass points. The description is valid integrally on the smooth models after removing a fixed finite set, or directly in each good residue characteristic different from two.

Use $x_\beta$ for the literal left kernel row of $\rho(\beta)\bmod(i\mapsto i_q)$. Form the following rational function in a variable $R$ on $C$:
$
              {\cal N}_q(R)=\prod_{N\beta=q}^{\mathrm{normalized}}
                          G_{h(\beta)}\bigl(\beta [R-R_*]\bigr).        \tag{3}
$
At every auxiliary prime in the stated range the reduction of this expression is defined on the generic point of $C_{\mathbf F_q}$ and extends to a unit at the actual reduction of $R_*$. Its regular value there is the exact full original residue
$
               \left.\overline{{\cal N}_q(R)}\right|_{R=R_*}
                         =\mathcal B_q^{\,2}
                         \qquad\text{in }\mathbf F_q^\times .          \tag{4}
$
Here $\mathcal B_q=\prod_\beta R_{h(\beta)}(x_\beta)$ with the complete original partition. Formula (4) can be defined by specialization of the individual fixed Jacobian functions and isogenies before evaluation. It does not assert that evaluation on the characteristic-zero special point commutes with their reduction.

To prove (4), $\phi_*$ is étale at odd $q$; it identifies the differential of $\beta$ with the displayed rank-one $\rho(\beta)$ over the marked residue field. A nonzero vector in its image has annihilator exactly $x_\beta$. Inertness in $k_{219}$ ensures that no $F_J$ has a rational projective root; therefore every such image direction is among the unit directions in (2). Write $z=[R-R_*]$ in the formal Lie coordinates at $O$ along a local parameter $t$ at $R_*$. For the factors with $d\beta(z'(0))\ne0$ the leading direction of $\beta z$ is its required image line.

There is one kernel line for which the first coefficient vanishes. To include this row, in characteristic $q>3$ use the formal logarithm to order two, with its quadratic denominator two invertible; equivalently integrate the constant and linear terms of the invariant differentials in that parameter. In these coordinates every homomorphism is its differential through degree two. Write $z=v_1 t+v_2 t^2+O(t^3)$. The two columns are independent: the ratio of the two invariant differential pullbacks has nonzero derivative at $R_*$, being the canonical parameter $r$ up to a fractional linear change. Here $r=13/5,\ s=396/125\ne0$, and $dr$ is nonzero after the fixed or explicitly displayed bad reductions are removed. More directly the components of $v_1$ are the values of the two differentials in $dt$, and those of $2v_2$ are their derivatives. For the exceptional $\beta$, $d\beta(v_1)=0$ and $d\beta(v_2)\ne0$. The leading direction is again precisely the image of $d\beta$, now at order two. Thus all maps into the blow-up have the required directions, all factors are units, and multiplication of (2) proves (4). This argument keeps the genuine rational marked arc even when its first tangent is the exceptional kernel. In particular (4) also holds with $R_*$ replaced as the basepoint in (3) by any other fixed point at which the canonical map is unramified and the data have good reduction.

The ordinate and divisor data of $P,Q$ already determine a separate fixed semiabelian reading: for the marked $\pi=a+bi$, a function of divisor $(q-1)[Q]-2b[iQ]-(q-1-2b)[O]$ has a well-defined value ratio $C_q=f_q(P)/f_q(-P)$ at these primes. It now has the same fixed genus-two marked point available as (3). Equation (4) is an identity for the **quaternionic** side. An identification of its value with the twenty-fourth power of this Miller ratio, or of the original product with its twelfth power, requires another arithmetic argument. In particular the existence of the fixed isogeny and of the four genuine functions $G_h$ supplies neither that pointwise comparison nor an infinite collection of nonzero original study residues.


## Original-source record

The factors, representatives, normalization of each $\beta$, and colour partition are the literal ones in [the original R3](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md), blob `b2a8401aa948a99272f2eebbaead7b1e9072ee65`. The coordinates of $P,Q$ and the assertion that they form an integral Mordell--Weil basis are in the [eighty-ninth supplement](R57-eighty-ninth-supplement-the-two-integral-mordell-weil-generators-from-the-original-219-shapes.md), commit `1fd0d92329d32fac357f4a8dced4f2457c2ba768`. No claim about an infinite set of successful study primes is made here.
