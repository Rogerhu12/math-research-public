# The actual 137 descending packet, the odd split gradients and their dyadic character

**会话核验：2026-11-30。** 接续 [实际 split 水平极点](R1082-split-horizontal-poles-and-actual-divided-cm-evaluations.md) 的 (P1)–(P7) 和 [原全平方投影](R1082-split-two-edge-reader-and-actual-square-hecke-projection.md)。本条把固定 L=Q(√−2) 的 χ8 母单独付清；其旧周期消失仅用于同一 L 的平方类，未声称 E274 的全部旧 theta 为零。

This calculation is for the fixed field $L=\mathbf Q(u)$ with $u^2=-2$, in the translated $137$-mark of *The two actual algebraic torus directions and their relative phases*. We use the same true $2$-toric vector and its normalizer sign, and $p\equiv11\bmod56$ sufficiently large. Then $p$ splits in $L$. This fixed $d=8$ experiment uses its own squareclass: $8$ does not satisfy the uniform hypothesis of being a square at $2$ in (V1). For the physical model $\pi_{g\otimes\chi_8}$ the scalar reference curve is $E_{274}$. Over $L$ its base-change central value is $L(E_{274},1)L(E_{137},1)=0$. Thus every old trivial-character toric integral on this *same* quadratic field vanishes, including imprimitive orders. If an away-Hecke sequence is used, positive norm indices in the single rational squareclass $2(\mathbf Q^\times)^2$ are stable under the three $\ell^2$ coefficient operations. There is no claim that the entire old theta series of $E_{274}$ vanishes on other fields. If one untwists all the way to $E_1$, retain $\chi_{274}\circ N_L$, including its dyadic unit character. Equivalently keep the fixed $\chi_8$ twist on the representation and retain only the $\chi_{137}$ Gauss packet. The even $p$-edge expressions use the same signed part when the two roots of $X^2+p$ are interchanged by the unramified quadratic twist at $p$.

## 1. One complete ring class group

In the split diagonal frame at $\ell=137$, the physical test is the complete primitive quadratic unipotent sum followed by the stated torus translate. Its terms, up to its common prescribed normalization, are $\chi_{137}(a)$ times the action of
$$
 g_a=\begin{pmatrix}137&0\\0&1\end{pmatrix}
     \begin{pmatrix}1&a/137\\0&1\end{pmatrix}
     =\begin{pmatrix}137&a\\0&1\end{pmatrix},
 \qquad a\in\mathbf F_{137}^\times .
 \tag{Q1}
$$
In particular its $a=0$ coefficient is zero. The lattice $g_a\mathbf Z_{137}^2$ is exactly the index-$137$ neighbor of direction $(a,1)$. These are all $136$ descending lattices. The two remaining directions are horizontal. The split torus unit $(v_+,v_-)$ acts by $a\mapsto(v_+/v_-)a$. Since $h_L=1$ and the only global units are $\pm1$, the order exact sequence gives
$$
 \operatorname{Pic}(\mathbf Z+137\mathcal O_L)
   =(\mathcal O_L/137)^\times/
                     ((\mathbf Z/137)^\times\mathcal O_L^\times)
   \simeq\mathbf F_{137}^\times .                                \tag{Q2}
$$
This is the entire ring class group, in the ratio label of (Q1); reversing reciprocity inverts all its characters consistently. The ideal above $2$ in this group is the element $-1$: its generator in $\mathcal O_L$ is $u$, whose residues at the two $137$-places are $s,-s$. The ratio and its inverse both equal $-1$.

## 2. Both first angular coefficients are units at every true $137$-translate

Use the common reference law in (P7), averaging over the six pure units of norm one in the coarse maximal order and transporting that law on the whole fixed tame type. Denote by $D_+(a)$ and $D_-(a)$ the resulting coefficients of $\zeta$ and $\zeta^{-1}$ in (P4), with the actual $137$ lattice (Q1). The values are algebraic in the fixed split eigenframe over $L$; they are the two root-direction logarithmic derivatives of (P7), with the signs and the factor $1/3$ of (P6). All frame changes here may be fixed in characteristic zero before choosing the study place.

On the quadric $\sum X_i^2=2$, a rational critical point of $F$ in (P7) with $F\ne0$ must have all its nonzero coordinates of the same squared size. Indeed the logarithmic derivative along the quadric is that of $\prod_i(2-X_i^2)$, so the Lagrange multiplier equations require $1/(2-X_i^2)$ to be independent of $i$ for nonzero $X_i$. One or three nonzero coordinates would require $2$ or $2/3$ to be a rational square. The only possibilities are the permutations of $(\pm1,\pm1,0)$. Also a rational point of norm $2$ cannot have $F=0$.

In the coarse maximal order for (Q1), $x=u$ is nonintegral at $137$: in its diagonal basis $x=\operatorname{diag}(s,-s)$, and $g_a^{-1}xg_a$ has upper right entry $2sa/137$, of valuation $-1$. The other tame markings and ideal representatives do not alter this intrinsic nonintegrality. The rational maximal order is conjugate to the Hurwitz order, so the three rational Hamilton coordinates along its pure unit axes cannot be one of the listed integral critical points. The two opposite root directions span the tangent space to the conjugacy orbit over $L$. They are exchanged by the two conjugate eigenlines, so the vanishing of either derivative in characteristic zero would imply the vanishing of both. Consequently both are nonzero, for all $136$ labels. Outside a fixed finite set of study places they are simultaneously units. At the omitted unipotent label this argument would fail: norm-two integral face diagonals are exactly the rational critical points. This supplies the actual gradient factors, not the accompanying endpoint moments.

## 3. The exact odd dyadic factor

In the common initial split frame let the local $p$-parameter be $r=v_-/v_+=\zeta\exp(pk)$. Write $M_j(a)$ for (P1) on the corresponding $137$-lattice with the other fixed tame data. Right torus units at $137$ identify the $136$ fibers in (Q2). Multiplication by the rational element $u$ has ratio $-1$ both at $137$ and at $p$. It transports the $a$ fiber to $-a$ and $r$ to $-r$. At $2$ it acts as the original trivial toric character on the physically twisted test. In the fully untwisted convention the fixed local factors on $Nu=2$ give $1$: $\chi_{137}(2)=1$ and $\chi_{8,2}(2)=(2,2)_2=1$. The latter follows also from $-1=N_{\mathbf Q_2(\sqrt2)/\mathbf Q_2}(1+\sqrt2)$. At the remaining good places the full order and its marks are transported. Conjugation by $u$ carries the six-reference law of the $a$ maximal order to that of the $-a$ order. Hence the gradients and the transported moments separately obey
$$
       D_\pm(-a)=-D_\pm(a),\qquad M_{\pm1}(-a)=-M_{\pm1}(a).
 \tag{Q3}
$$
The two signs cancel in their product. The Gauss weight is even since $137\equiv1\bmod4$.

Let $\omega$ range over the characters of the actual group (Q2) and put
$$
 c_{\omega,\pm}=\frac1{136}\sum_a
      \chi_{137}(a)D_\pm(a)\omega(a)^{-1}.
$$
All are in a fixed number field. Only $\omega(-1)=-1$ occurs, and for each of the two signs at least one coefficient is nonzero by §2 and Fourier inversion. For all sufficiently large $p$ such a fixed coefficient is a unit. The original $\pm1$ contraction, before imposing any additional away projection, consequently uses exactly
$$
  \sum_{\omega(-1)=-1}c_{\omega,\pm}\sum_a\omega(a)M_{\pm1}(a).
 \tag{Q4}
$$
To identify its true weights, let the ideal character on $L$ be $\lambda((b))=b/\bar b$, well-defined since $h_L=1$ and the units are $\pm1$. For a finite idele $t$ whose ideal has generator $b$ choose the explicit $p$-adic avatar
$$
        \widehat\lambda(t)=\iota_p(b/\bar b)\,t_{p,-}/t_{p,+}.
$$
It kills principal ideles, has local value $r$ on the split $p$-units in these coordinates, and is $1$ on units at $137$. Thus the actual $a$ representatives with components $(a,1)$ at $137$ introduce no $\widehat\lambda$ factor. By (P2), the inner sum in (Q4) is, modulo $p$, $-1$ times the signed Gross integral with $\omega\widehat\lambda$ for the positive power and $+1$ times that with $\omega\widehat\lambda^{-1}$ for the negative power, using these same descending representatives, fixed tame translations and full split unit fiber. These are locally algebraic evaluations, outside the classical critical range of the weight-two definite interpolation. On the ramified ideal at $2$ the two factors are $\omega(-1)=-1$ and $\lambda((u))^{\pm1}=-1$. Their product is $+1$, as required on the physical dyadic test. In the untwisted $E_1$ convention include the same fixed norm character discussed above on **all** dyadic units as well. An individual unramified odd algebraic character without $\omega$ would have the wrong uniformizer sign.

Finally the rational normalizer $i$, with matrix $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ in the common $L$ frame, takes $a$ to $a^*=-1/a$ at $137$ and $r$ to $-1/r$ at $p$. The Gauss weights agree and the original $2$-normalizer sign is $+1$ by the fixed two-field comparison. Transport the whole finite law, including the other fixed markings. The index $\zeta$ becomes $-\zeta^{-1}$ and $k$ becomes $-k$. Comparing the logarithmic variations and the endpoint sums gives respectively
$$
 D_{-j}(a^*)=(-1)^{j+1}D_j(a),\qquad
 M_{-j}(a^*)=(-1)^{j+1}M_j(a).
$$
The logarithm is unchanged by the sign of the transported trace-zero embedding. In particular the complete positive and negative first-angle contributions are equal, rather than annihilating one another. Returning to an unshifted $137$ vector would require the torus-uniformizer phases of the original two-field calculation.

These identities concern the complete marked first-angle summands on the primitive fixed packet. The scalar term and the other tame Fourier components, and any required projected two-horizontal correction, are still part of the original reader. A global away-Hecke polynomial on the whole squareclass also accesses indices with larger auxiliary conductors; their parent orders must be kept. No nonvanishing of the values in (Q4), or of the total projected reader, follows from the nonzero gradient coefficients alone.
