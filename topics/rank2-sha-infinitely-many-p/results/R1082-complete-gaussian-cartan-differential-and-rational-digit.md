# A genuine Gaussian Cartan differential and a single rational digit on the ramified packet

**会话核验：2026-11-30。** 接续[固定 11 的真实端点运输](R1082-ramified-middle-poles-and-fixed-eleven-edge-transport.md)和[两套实际 Eisenstein 旗标](R1082-two-fixed-eisenstein-frames-for-the-complete-middle-reader.md)。根核公式在完整原中间数组中的实现；所有旧项仅在同一完整投影后消去，角项保留其原 mark、倒 trace 和真实端点。

Use the complete projected middle-cusp reader of (R1)–(R5) and the admissible flag systems of (S1)–(S3). Thus $p=11\bmod56$, $p=1\bmod3$ with the previously specified fixed tame restrictions, $n=11r^2$, $p\nmid r$, and $Y^2=-pn$. Use the original $h$, the simultaneously normalized $H=-\widehat H$ of degree $m=p-1$, and every original marked, genus, ideal class, $137$, determinant and projection factor. The following identity applies at every sampled norm of the original away projector. Its sole new Gaussian marking is a fixed actual $i$ in the underlying marked Hamilton frame, transported as a whole. It is an embedding of the CM field of the original forms; it is not assumed to coincide at each tame place with the varying optimal embedding of $Y$.

**G1. A cancellation at each marked input.** First take one split $u^2=-3$ with transverse eigenlines as in (S2). Write $A_u=\operatorname{Tr}(Yu)$, $a_u=A_u/(2\sqrt{-3})$, $Y=\left(\begin{smallmatrix}a_u&b\\c&-a_u\end{smallmatrix}\right)$ in its determinant-one eigenbasis, and $W=(1,t)$ with $t=c/a_u=-a_u/b$ in the residue field. Let $H$ in the displayed evaluations denote the polynomial at the actual transported endpoint $J_{11,r}$ with its full finite type. Since $Yv_+/r=(a_u/r)W$ and $Yv_-/r=(b/r)W$ modulo $p$, (R3) and the reverse-line evaluation give $H(W)=h(z)$, with the same finite transport. The sum of derivatives in (S2) becomes
$$
 \frac n{2a_u^2}(H_{XX}(W)+t^2H_{YY}(W))=
            \frac n{a_u^2}\big(h(z)-tH_{XY}(W)\big).
$$
The equality follows from $m(m-1)=2\bmod p$. Its first summand cancels $12n h(z)/A_u^2$ in (S1) at the same marked input. Write $D_u$ for the infinitesimal normalized torus action, equal here to $X\partial_X-Y\partial_Y$ (negating it gives the same square). Then $-4tH_{XY}(W)=(D_u^2-1)H(W)$ because $m^2=1\bmod p$. The remaining two-chart contribution, with the common multiplier $p-1$ of (R1), is
$$
 h(z)\{2q_p(A_u)-q_p(-12)-2q_p(n)\}
 -\frac{3n}{A_u^2}(D_u^2-1)H(W).                         \tag{G1}
$$
The value of a degree-$m$ polynomial and that of a torus derivative of it are unchanged by rescaling a nonzero $\mathbf F_p$ vector. Hence $W$ here denotes intrinsically the single residual first line $a=\ker\bar Y$, in the common starting $p$-lattice of $J_{11,r}$, and all torus operators may be expressed in that common frame.

**G2. Synthesis from actual rational flags.** Take four sign choices $(1,\epsilon,\eta)$ for $\epsilon,\eta\in\{1,-1\}$. Form the eight rational traceless elements
$$
 u=i+\epsilon j+\eta k\quad(\lambda=-1/96),\qquad
 u=(5i+\epsilon j+\eta k)/3\quad(\lambda=9/96).
$$
All have square $-3$ and hence integral split eigenprojectors locally at $p$. For each of the two lists the mixed tensor terms cancel. The diagonal tensors are proportional to $(1,1,1)$ and $(25,1,1)/9$. Consequently
$$
 \sum_u\lambda u\otimes u=i\otimes i,\qquad
 \sum_u\lambda=1/3.                                        \tag{G2}
$$
Set $A_*=\operatorname{Tr}(Yi)$. This is a rational $p$-unit at every primitive ramified mark: for $\bar Y=b_0 c_v$, with $c_v=v(-v_2,v_1)$ and $b_0\ne0$, the trace is $b_0\det(v,iv)$, and $i^2=-1$ has no rational residual eigenline. Define $w_u(a)=\lambda(A_u/A_*)^2\bmod p$. The ratio is independent of $b_0$ and depends only on the prescribed flag and its actual fixed marking. The weights sum to one by (G2). If $w_u=0$ skip its use as a transverse chart. In that case $a$ is an eigenline of $u$, and $(D_u^2-1)H(a)=0$ because the extreme eigenvalue squared is $m^2=1\bmod p$. Thus such a term may be reinserted, with its angular numerator zero, after denominators $A_u^2$ have canceled.

Here the varying flag weights really are available in the original necessary condition. For each true cyclic lift $A$ choose a single base generator $v_A^0$. Within each of the two systems, the generator for a nonzero-weight $u$ is $c_{u,A}v_A^0$, with $c_{u,A}$ a unit modulo $p^2$. In the standard $q_p(l_A)$ row its only change modulo $p$ is $2q_p(c_{u,A})$ on allowed input. In the middle $B_A/a_{\rm out}$ row it is exactly the same change: in (K3) $l_A$ scales by $c^2$, $t_0$ scales by $\bar c^{-2}$, and $[t_0]l_A/(p[a_{\rm out}])=-1\bmod p$. Thus the weighted row is realized **by a single system** obtained from $v_A^0$ using a unit $c_A$ with $q_p(c_A)=\sum_u w_u(a)q_p(c_{u,A})$. Such a unit can be taken $1-p\widetilde{q_p(c_A)}$. Sum one keeps every original common term. The construction is done before seeing $Y$ or $r$, at each fixed fine marking, and is then averaged/transported with its finite tame stabilizers as in (S1). This gives two genuine full theta arrays to which the common good-prime projection and the original bad implication apply, even though the formal weighted sum need not agree as a characteristic-zero eigenform.

Write $D_i$ for $d\rho(i)/\sqrt{-1}$, where $\rho$ is the standard solid-polynomial action; the square is defined over $\mathbf F_p$. Since each $D_u^2=(d\rho(u))^2/(-3)$, the full bilinear tensor (G2) gives
$$
                    \sum_u\lambda (D_u^2-1)=(D_i^2-1)/3.     \tag{G3}
$$
All evaluations remain at $a$ and its same actual endpoint. Applying (G2)–(G3) to the weighted angular term of (G1) leaves exactly $-n(D_i^2-1)H(a)/A_*^2$.

**G3. The complete digit correction descends to the old Iwahori pairing.** Regard $A_u$ and $A_*$ as rational linear forms in the three coordinates of $Y$ in a fixed marked rational Hamilton frame. At the chosen physical prime the coefficients are $p$-integral. The polynomial
$$
 C_p(Y)=\frac{\sum_u\lambda A_u(Y)^{p+1}-A_*(Y)^{p+1}}p
                                                               \tag{G4}
$$
is coefficientwise $p$-integral. Indeed in characteristic $p$ each summand is the bilinear product $A_u(Y)A_u(Y^{[p]})$ in the fixed rational coordinates, and (G2) holds as a bilinear identity. Consequently
$$
  \sum_u w_u(a)q_p(A_u)=q_p(A_*)+C_p(\bar Y)/A_*^2\pmod p .
$$
The identity uses $\sum\lambda A_u^2=A_*^2$ in characteristic zero. At $p\mid A_u$ interpret $A_u^2q_p(A_u)=(A_u^{p+1}-A_u^2)/p\equiv0$. Homogeneity of degree $p-1$ of the reduced quotient $C_p(\bar Y)/A_*^2$ makes this an actual scalar function of the unique first line, independent of the scalar of the nonzero nilpotent $\bar Y$. Multiplication by $h(z)$ gives an old scalar-Iwahori incidence test in the same finite tame pairing. Under the actual good-square projector of (B6)/(F1) this has only the two old directions $h(z),h(z_a)$: at $p$ the original residual representation is irreducible supersingular, excluding a Steinberg level-raising constituent, and the two original degeneracy directions have $p$-unit Gram determinant at $a_p=0$. Its complete period at norm $pn$ vanishes in both old directions. The second direction is the actual ramified ideal neighbor on the full same toric packet, with all labels transported. Good-prime recurrences preserve these rows with the physical norm $pn$ and the full tame scalings. This disposes of the correction after, and only after, applying $\mathcal P$. The remaining constants $-q_p(-12)-2q_p(n)$ multiply the full old scalar mass at a fixed norm and vanish.

In sum bad at the original study prime implies the vanishing of the full projected signed period with integrand
$$
            2h(z)q_p(\operatorname{Tr}(Yi))
             -\frac{n}{\operatorname{Tr}(Yi)^2}(D_i^2-1)
                              H_{J_{11,r}}(a)\pmod p .            \tag{G5}
$$
In a genuine unshifted Hurwitz frame $Y=xi+yj+zk$ the only digit is $q_p(-2x)$ and the same Gaussian norm equation is $y^2+z^2=11pr^2-x^2$. All fixed denominators and congruence conditions at translated frames remain as before.

There is also an exact coefficient-module description of the angular numerator. For $q_i(v)=\det(v,iv)$ define the quadratic transvectant
$$
 [H,q_i]_2=H_{XX}(q_i)_{YY}-2H_{XY}(q_i)_{XY}+H_{YY}(q_i)_{XX}.
$$
In the determinant-one Gaussian eigenbasis $q_i=-2\sqrt{-1}XY$. The homogeneous degree identity gives $(D_i^2-1)H=-q_i[H,q_i]_2/2$ in characteristic $p$. The output $[H,q_i]_2$ has degree $p-3$ and depends linearly on the mark $i$. In the residual nonsplit projective torus the $j$th monomial has character $(\bar a/a)^{j+1}$ and the squared-derivative factor $4j(j+1)$ cuts out its two extreme characters, of exponents $1$ and $-1$. This does not permit discarding the full angular term by the spherical vanishing with coefficient $\det\operatorname{Sym}^{p-3}$. Formula (G5) includes the reciprocal trace, the marking $i$ at the original vertex, and the polynomial at the truly transported $J_{11,r}$. The complete period in (G5) has not been proved nonzero for infinitely many $p$.
