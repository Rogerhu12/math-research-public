# R4188 — The complete inert-three table removes the tame trace and its odd part is exactly one half of the original Gaussian derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-complete-inert-three-table-removes-the-tame-trace-and-its-odd-part-is-exactly-one-half-of-the-original-gaussian-derivative.md)。以下保留全部证明正文。

# The complete inert-three table removes the tame trace and its odd part is exactly one half of the original Gaussian derivative

Use the genuine [Gaussian $E_{-39}$ triple](../notes/2026-12-14-a-genuine-inert-three-quartic-half-and-one-split-colour-put-the-rank-two-minus-thirty-nine-curve-on-the-same-level-thirty-two-projector.md). Its projected depth-one term vanishes by the [local functional equation](../notes/2026-12-14-every-odd-radial-layer-vanishes-and-every-positive-even-layer-is-explicit-in-the-genuine-inert-three-quartic-test.md). We calculate the entire remaining $K_0(9)$ trace. The marked colour at thirteen is essential in the last identity.

Choose the character $\omega$ on $\mathbf F_9^\times$ by $\omega(1+i)=\zeta_8$; indeed $(1+i)^2=-i$ in $\mathbf F_9$. Write $\theta=\omega^4$, and let $k$ be the odd exponent of the first Artin half before the rational transfer. The two primitive unit characters at three are $\omega^{k+4},\omega^{-k}$. Put $x=i^k$, with $i=\zeta_8^2$ in the coefficient field, and define
$$
      F(0)=1,\qquad F(1)=-x,\qquad F(-1)=x,\qquad
      c_k=18\zeta_8^k(1+x)\in\{18\sqrt{-2},-18\sqrt{-2}\}.
$$
Extend residue characters by zero at zero.

Let $m$ be a positive Fourier index prime to three, of positive $p$-valuation for the crossed study prime, and prime to thirteen. The split-thirteen trace is the projective-line character of [the split calculation](../notes/2026-12-14-the-gaussian-rank-two-quartic-block-has-a-one-sided-triple-product-and-an-exact-dyadic-eight-projective-trace.md), now at $13$ with the actual one-sided quartic character $\xi$. Its value on a shell $8Na+Nb=13n$ is
$$
 W_{13}(a,b)=\xi(t_+)^{-1}w(L(a,b)),\quad w(s:t')=\xi(s/t'),\quad
 t=(1+i)^3,\quad L=\operatorname{rowline}
  \begin{pmatrix}t_+a_+&b_+\\-b_-&t_-a_-\end{pmatrix}.                \tag{1}
$$
Axis values are zero. The two reciprocal Gauss sums give $13\xi(-1)$, which is exactly the sign from the perpendicular line even when $\xi(-1)=-1$. The depth at two is $V_8$ as above. Put
$$
 S_n(T)=\frac8{16}\sum_{\substack{8Na+Nb=13n\\p\nmid Na\,Nb}}
   W_{13}(a,b)\,\omega^{k+4}(a)\omega^{-k}(b)
                         (1+T)^{[a/b]},\qquad [u]=\frac{\log_p(u)}{\log_p(1+p)}.
$$
The factor $16$ is the product of the two independent numbers of Gaussian generators. After omitting the fixed scalar $9s(1/9)$ of the surviving $U_9$ test, the coefficient of its entire unnormalized tame trace is
$$
                             9 S_{9m}(T)+c_k S_m(T).                    \tag{2}
$$
Taking $m=p^r$ and the four actual weights at $r=b+4,\ldots,b+7$ from the linked level-$32$ projection gives the complete native derivative to every precision after the stated fixed normalization.

## A finite Fourier computation of the twelve cosets

Choose $c^2=-8$ in $\mathbf Z_3$ with $c=1\bmod9$, using Hensel's lemma. Identify $\mathbf Z_3[i]$ with the plane of real and imaginary coordinates and use their standard dot product. For the $U_9$ operation rescale both global variables by three. Indeed $a_{9m}$ is first a sum with norm $9m$. After rescaling, the new local test permits denominators three at this place and imposes integral norm. The finite variables $s,t'$ are three times $b+ca,b-ca$ in these rescaled coordinates, so before rescaling they are $b+ca,b-ca$. The norm is $s\cdot t'/9$. The test on $(\mathbf Z/9)^2\times(\mathbf Z/9)^2$ is
$$
  \Phi(s,t')=\mathbf 1_{s\cdot t'=0\bmod9}\,
    \omega^{k+4}((s-t')/2)\,\omega^{-k}((s+t')/2),                      \tag{3}
$$
where both character arguments are reduced modulo three. The local factor $c$ is $1\bmod9$, and multiplication by $1/2$ in (3) introduces no total sign. Scaling by a generator of the unmarked prime at $13$ in the split trace multiplies these two variables by a common element of norm $13\equiv1\bmod3$, hence acts trivially on their product character and on the completed table. Rescaling by $3$ leaves the split projective line and the crossed study variable unchanged.

Put $e_n(z)=\exp(2\pi i z/n)$, $\det(s,v)=(is)\cdot v$ and take the partial transform $\widehat\Phi(s,v)=9^{-1}\sum_{t'}\Phi(s,t')e_9(t'\cdot v)$. Both the forward and inverse factors are $1/9$, by self-dual volume on the plane. In this split hyperbolic model the compact group acts on the columns $(s,v)$ by the standard right action. The input is $K_0(9)$-fixed: upper unipotents and diagonal units preserve (3) in the physical model, and the lower level-nine unipotents act trivially in the dual finite model. Thus the compact trace sums twelve translates, indexed by primitive first-column directions modulo nine.

For primitive $s$, the allowed $t'$ are $u i s$, $u\bmod9$. The character in (3) is then $\theta(s)F(\bar u)$. Consequently $\widehat\Phi$ vanishes unless $3\mid\det(s,v)$, when it equals
$$
 \frac13\theta(s)\, A_{\det(s,v)/3},\qquad
                   A_d=\sum_{u\in\mathbf F_3}F(u)e_3(ud).
$$
If $s=3s_1$ the sum over the three-adic lifts of $t'$ vanishes unless $v=3v_1$. For $s_1\ne0$ the transform is
$-\theta(s_1)(3\mathbf1_{\det(s_1,v_1)=0}-1)$, since the two nonzero possible residues of $t'$ are $\pm i s_1$. For $s_1=0$ it is $-3\theta(v_1)$, including zero at $v_1=0$. This last Gauss sum follows by partitioning into trace fibres: $\theta$ is trivial on rational scalars and $\theta(i)=1$.

For a primitive column pair reducing to rank one with image line $\ell$, nine of the twelve choices have primitive first column, the other three contribute zero, and determinant is invariant. The trace of the transform is $3\theta(\ell)A_{\det(s,v)/3}$. For a pair divisible by three whose quotient has rank one with image $\ell$, nine columns contribute $-2\theta(\ell)$ and three contribute $-3\theta(\ell)$, for a total $-27\theta(\ell)$. All other pairs have trace zero. Indeed the rank-two case after division by three sums the nontrivial character $\theta$ on the four projective lines, and primitive pairs of unit determinant have zero transform.

Inverting in $v$ gives the following complete values on shells of unit rescaled norm. If $s$ is primitive, write $t'\equiv j i s\bmod3$. The value is $9\theta(s)F(j)$. For instance write $v=hs+3z$; the Fourier sum over $z$ extracts $F(j)$ and $s\cdot t'=0\bmod9$ makes all three $h$ terms equal. If $t'$ is primitive and $3\mid s$, only the $v=3v_1$ part contributes and the result is $-9\theta(t')$. These are exactly nine times the original product character, supported on $a,b$ units with $N(b/a)=1\bmod3$.

Finally put $s=3s_1,t'=3t_1$. Then $s_1\cdot t_1\ne0\bmod3$. The divided and primitive $v$ parts contribute respectively $-9\theta(s_1)$ and $9\sum_u F(u)\theta(t_1-u i s_1)$. Write $t_1/s_1=r+ij$ in $\mathbf F_9$ with $r\ne0$. The quadratic character of $r+i(j-u)$ is $2\mathbf1_{u=j}-1$. As $\sum F=1$, the full value is
$$
                            18\theta(s_1)(F(j)-1).                        \tag{4}
$$
It is supported on $a=3a_0,b=3b_0$ with $a_0,b_0$ units and $b_0/a_0\in(1+i)\mu_4$. At $a_0=1,b_0=1+i$ expression (4) is $18(1+x)$ and the bare character is $\zeta_8^{-k}$. Common scaling acts by $\theta$ and multiplying $b_0$ by $i$ acts by $\omega^{-k}(i)=x$ on both expressions, as follows directly from (4). This proves the factor $c_k$ and (2).

## What survives the odd projection

On the outer table take the odd part of $F$ for $j\mapsto-j$, with zero on the nonprimitive-$s$ row. On the inner table replace $F(j)-1$ by its odd part $F(j)$ at the supported $j=\pm1$, keeping the old factor $\theta(s_1)$. Outside this support the odd part is zero. With the true split colour (1), the integrated odd table is **one half of (2)** on every shell, for every study angle and its first derivative.

Indeed multiplying $b$ by $i$ has no effect on $[a/b]$ and takes the split colour to $\xi(i_+)^{-1}$ times itself, including at a vanished first row since $i_-=i_+^{-1}$. This cancels precisely the inert factor $x$ by $\lambda(i)=1$ and $\epsilon_K(i)=1$. Thus all four complete contributions in each such orbit coincide. Among outer residues $b/a=1,i,-1,-i$, the odd part retains exactly the two imaginary residues. In the inner orbit write $b_0/a_0=(1+i)i^e$. For $e=0,2$ the ratio of odd to full is $x/(1+x)$ and for $e=1,3$ it is $x/(x-1)$; their average is $1/2$. This proves the assertion even if a full orbit happens to sum to zero under further global operations. Replacing the half by $\lambda\epsilon_K$ changes $k$ by four: the outer bare weight is unchanged while both the inner bare weight and $c_k$ change sign. This operation yields exactly the same complete expression. The native unmodified derivative still requires a nonzero arithmetic input on the coupled two-colour odd table.
