# The simultaneous Gaussian frames at the two ramified primes of the original middle period

**会话核验：2026-11-30。** 接续[完整 Gaussian 角导数与数字](R1082-complete-gaussian-cartan-differential-and-rational-digit.md)。根核同一 Q(ζ₈) 下降框、实际 11 邻点和、原系数地的 Frobenius、双二次符号和原种数；完整求和保留所有非平凡 Fourier 列，未用其中一个格子替代全周期。

Continue (G1)–(G5). Keep $p=11\bmod56$, $p=1\bmod3$, the fixed tame progression and sufficiently large prime conditions of (R1)–(R5). Put $n=11r^2$, $(r,11p)=1$, and let $L=\mathbf Q(\sqrt{-11p})$. We work throughout with the original full ideal-class, ray, determinant, $2$ and $137$ weights and the projection $\mathcal P$ on its whole good-square array. Write $m=p-1$ and $b_0=m/2$. The identities in the residue field below are at the one original study place. They do not replace it by independent embeddings at different summands.

**H1. One integral Gaussian splitting frame at both primes.** On an unshifted initial Hurwitz order choose an oriented Hamilton triple $i,j,k=ij$. In a pure integral Hurwitz element the three coordinates are integers. Thus there are six choices of the unit $i$ with $i^2=-1$, and four choices of a standard $j$ anticommuting with it. The same construction works in each principal ideal model with its transported order. One may average the genuine chart identities (G5) over these choices. These are $p$-unit averages of the same projected physical reader. All originally required finite stabilizer averages and the transport of the charts are taken as in (S1); no sifting of actual embeddings by the new mark is allowed.

Let $K_0=\mathbf Q(\zeta_8)$, $\kappa=\zeta_8$ with $\kappa^2=i$, and $\sigma(\kappa)=\kappa^3$. The fixed field is $\mathbf Q(\sqrt{-2})$, and $\kappa\sigma(\kappa)=-1$. Use
$$
 i=\begin{pmatrix}i&0\\0&-i\end{pmatrix},\qquad
 j=J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
The semilinear map $\kappa J\sigma$ commutes with the rational Hamilton action and has square one. Its fixed vectors are
$$
 v(B)=(B,-\kappa\sigma B),\qquad B=u+iv,
$$
with basis $v(1),v(i)$ of determinant $2i\kappa$. In these coordinates the true rational-local action of $i$ is $(u,v)\mapsto(-v,u)$. This frame is integral at $p$ and at $11$. At both places the chosen embedding of $\mathbf Q(\sqrt{-2})$ is split and the nontrivial Frobenius in the remaining quadratic extension is exactly $\sigma$. Equivalently, after fixing either of the two split embeddings at each place the equation $\bar\kappa=\kappa^3$ holds there. Any change of the actual projective frame of the $p$-coefficient module is made on $H$ at the same time; this uses the original determinant action of (R3).

Write
$$
 Y=xi+yj+zk,\quad Z=y+iz,\quad
 \rho(Y)=\begin{pmatrix}ix&Z\\-\bar Z&-ix\end{pmatrix},\qquad
 N Z=11pr^2-x^2.
$$
The bars on $Z$ use Gaussian conjugation. For $v_0=p,11$ the reduction of $Y$ is a nonzero nilpotent since its determinant has valuation one. We have $v_0\nmid x$: otherwise $N Z=0\bmod v_0$ in the nonsplit Gaussian residue field, so $x,y,z$ would all be divisible by $v_0$. The unique stable line has slope
$$
             t_{v_0}=i\bar Z/x,\qquad s_{v_0}=t_{v_0}/\kappa,
       \qquad N(t_{v_0})=-1,\quad s_{v_0}\in\mu_{v_0+1}.       \tag{H1}
$$
Indeed it is the kernel of the displayed matrix. For an actual nonzero rational residue vector on that line the eigen-coordinates are $B(1,t_{v_0})$ with $t_{v_0}=-\kappa\bar B/B$. In particular $B^{p-1}=-t_p/\kappa$. This last factor is part of evaluation of every homogeneous degree-$m$ polynomial on a physical $\mathbf F_p$ flag.

**H2. The two genuine finite Fourier expansions.** Hold fixed the initial marked vertex and all the other local endpoints appearing in (R5), including the exact even paths at the primes of $r$, the $2$-type and the transported $137$ label. At $11$ the twelve possible degree-$11$ neighbors are exactly the twelve kernel lines parametrized by $s\in\mu_{12}(\mathbf F_{121})$. At $p$ use the common lattice and the frame above. Write the polynomial $H$ at the endpoint so obtained as $\sum_{j=0}^m h_{s,j}X^{m-j}Y^j$ in Gaussian eigen-coordinates, reduced in $\mathbf F_{p^2}$. Its determinant normalization is the one of (R3)–(R5). Fix a generator of the twelve-element group to define $\chi_k(s)=\zeta_{12}^{k\operatorname{ind}(s)}$ in $\mathbf F_{p^2}$, and set $\widehat h_{k,j}=12^{-1}\sum_s\chi_{-k}(s)h_{s,j}$. The degree-$11$ sum of these polynomials, expressed at the common frame, is the unramified Hecke sum at $11$ up to its nonzero normalization. Its actual eigenvalue is zero: the characteristic-zero $H$ is the Gaussian CM eigensystem of (A5), and $11$ is inert and good. All the other finite components in this twelve-term equality are fixed. Consequently
$$
                       \widehat h_{0,j}=0\quad(0\le j\le m).    \tag{H2}
$$
This conclusion also holds for each fixed choice of the other transported components before applying their original weights. It is no claim about any nontrivial degree-$11$ character.

The scalar Gaussian differential $D_i$ of (G5) has normalized eigenvalue $\pm(m-2j)$ on the $j$th monomial. At the physical flag use $B^m=-t_p/\kappa$. Inserting Fourier inversion and $\operatorname{Tr}(Yi)=-2x$ into (G5) gives its complete integrand, after the common old terms of (G3) have been removed on the full projection,
$$
 2h(z)q_p(-2x)
 +\frac{n}{\kappa x^2}
     \sum_{k=1}^{11}\sum_{j=1}^{p-2}
           j(j+1)\,\widehat h_{k,j}\,
                  \chi_k(s_{11})\,t_p^{\,j+1}.                  \tag{H3}
$$
Indeed $(m-2j)^2-1=4j(j+1)\bmod p$. This calculation retains the physical degree-one shift $j+1$. In (H3) the $11$-flag really is the one prescribed by $Y$ and (R3) or (R5). The other finite components may likewise depend on the actual input. Freezing them to take their twelve possible $11$ neighbors does not factor their true joint distribution. For $r=1$ there are no additional even paths. For general $r$ these paths retain their individual directions; they have not been replaced by a scalar Hecke eigenvalue. In the original $137$-frame the marked transport is $a\mapsto-a$ on the complete descending sheet as in (R3).

There is a useful check on the physical residue field. Choose the rational Brandt model of the original rational weight-two eigensystem and its primitive rational newvector, retaining all rational marked translates. The actual dyadic toric projection is a finite rational average, while the uncontracted $137$ operator is the full sum $\sum_{a\ne0}(a/137)\tau_{g_a}$ with integral signs. If the inverse-Gauss normalization is kept, its square is $137$; on the present fixed progression $(137/p)=(11/137)=1$, so the same normalization reduces in $\mathbf F_p$. Thus the original marked $h$ values are in the physical $\mathbf F_p$. The original polynomial in the rational residue frame consequently has coefficients in $\mathbf F_p$, by its normalized evaluations $H(w_B)=h(w_B)$. Evaluation is injective at degree $p-1$ on rational projective directions (there are $p+1$ distinct ones). The fixed-vector relation gives
$$
       \overline{h_{s,j}}=\kappa^m(-1)^j h_{s,m-j}.
$$
This can also be seen by writing $H(\kappa Y,-\kappa X)$ in Gaussian coordinates. Since $\bar t_p=-1/t_p$ and $t_p^{p+1}=-1$, conjugation interchanges the full factors $h_{s,j}t_p^{j+1}/\kappa$ and $h_{s,m-j}t_p^{m-j+1}/\kappa$. In the $11$ Fourier expansion $\chi_k(s)^p=\chi_{pk}(s)$, so the physical involution interchanges the terms with $(k,j)$ and $(pk,m-j)$, with $p=7\bmod12$. This differs from simply inverting every degree-$11$ character. In particular the simultaneous quadratic terms are fixed under the true coefficient involution.

**H3. The two local quadratic labels give the original genus.** Let $\chi_{T_v}$ be the quadratic character of the norm-one group at $v=p,11$. In the fixed rational frame write $\bar Y=\beta_v c_{(u,v')}$ for $c_w=w(-w_2,w_1)$ and nonzero $w=(u,v')$ on its kernel. The square class of $\beta_v$ is well-defined. Put $B=u+iv'$. Then
$$
 -2x=\operatorname{Tr}(\bar Y i)=\beta_v\det(w,iw)
       =\beta_v\,N(B),\qquad s_v=-\bar B/B .
$$
For both primes $\chi_{T_v}(-1)=1$ since $v=3\bmod8$. Raising $\bar B/B$ to $(v+1)/2$ gives the ordinary quadratic character of $N(B)$ in $\mathbf F_v^\times$. Because $(-2/v)=1$, this proves the all-lines identity
$$
                   \chi_{T_v}(s_v)=(x/v)(\beta_v/v).            \tag{H4}
$$
No exceptional tangent line or zero denominator occurs.

For each full ring-class orbit choose a base marked embedding. Represent its translating proper invertible ideal $\mathfrak a$ by an integral ideal prime to $2\cdot11\cdot137\cdot p r$ and to any fixed denominators. In the underlying class-number-one Hurwitz model, $\iota(\mathfrak a)\mathcal O=b\mathcal O$, with $\mathrm{nrd}(b)=N\mathfrak a$. This follows locally at all primes from the norm on the embedded quadratic order (at an inert prime a scalar prime ideal has norm the square), and globally by positivity of the reduced norm. The transported embedding is conjugate by $b^{-1}$. At $p$ and $11$ the matrix $b$ is a unit. Under change of line $w\mapsto b^{-1}w$ the square class of $\beta_v$ is multiplied by $\det(b)$; explicitly $b^{-1}c_w b=\det(b)c_{b^{-1}w}$. Hurwitz unit changes have norm one. The calculation may be made in one fixed model, transporting all the remaining markings; it is not an assertion that $b$ fixes the original $137$ sheet. If one reorders the oriented orthonormal Hurwitz triple, the possible conjugations are generated by unit rotations and norm-two rotations, and $(2/p)(2/11)=1$, so the product is unchanged. Alternatively use the same coordinate choice in the initial and terminal presentations before taking any finite chart average.

The discriminant is $-44p=(-4)(-11)(-p)$. On an ideal norm prime to these discriminants the quadratic field character for $L$ is one, since every inert rational prime contributes with even exponent. For odd positive norm, quadratic reciprocity gives $(-11/N\mathfrak a)=(N\mathfrak a/11)$ and $(-p/N\mathfrak a)=(N\mathfrak a/p)$. It follows that the product of the two $\beta$ signs equals its base value times precisely $\vartheta(\mathfrak a)=\chi_{-4}(N\mathfrak a)$, the original genus of (R2). It descends also at the conductor as in (R2); taking ideals prime to that conductor loses no classes. Thus on this whole packet
$$
  \chi_{T_p}(s_p)\chi_{T_{11}}(s_{11})
        = C_{\rm base}\,\vartheta(\mathfrak a)\,(x/p)(x/11).    \tag{H5}
$$
For the $(k,j)=(6,b_0)$ summand of (H3), $t_p^{b_0+1}=\kappa^{b_0+1}\chi_{T_p}(s_p)$ and $j(j+1)=-1/4\bmod p$. Its exact contribution is consequently
$$
 -\frac{n\,\kappa^{b_0}\widehat h_{6,b_0}}{4x^2}\,
     C_{\rm base}\,\vartheta(\mathfrak a)\,(x/p)(x/11).
$$
Both the coefficient $\kappa^{b_0}\widehat h_{6,b_0}$ and the sign here are in the physical residue field. This identifies one term of the original full period and eliminates its entire trivial $11$ column. All other terms of (H3), the first digit and every fixed tame and ring-class weight remain present. No nonvanishing of their projected sum for infinitely many $p$ follows solely from (H2) or (H5).


The coefficient involution is stated on this original rational marked basis and its normalized physical residue field. Extra scalar coefficients in an externally chosen linear combination are kept outside the individual basis identity; the argument does not assert that Frobenius fixes an arbitrary larger coefficient field.
