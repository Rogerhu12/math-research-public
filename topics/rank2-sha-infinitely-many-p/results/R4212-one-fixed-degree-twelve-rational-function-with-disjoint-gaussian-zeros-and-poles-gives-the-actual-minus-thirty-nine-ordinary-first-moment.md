# R4212 — One fixed degree-twelve rational function with disjoint Gaussian zeros and poles gives the actual minus-thirty-nine ordinary first moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-degree-twelve-rational-function-with-disjoint-gaussian-zeros-and-poles-gives-the-actual-minus-thirty-nine-ordinary-first-moment.md)。以下保留全部证明正文。

# One fixed degree-twelve rational function with disjoint Gaussian zeros and poles gives the actual minus-thirty-nine ordinary first moment

Use $K=\mathbf Q(i)$ and the notation of the [complete ordinary edge measure](../notes/2026-12-14-the-full-gaussian-rank-two-derivative-is-a-single-level-thirty-two-ordinary-edge-measure-on-the-two-opposite-ideal-classes.md). The single variable in this note is the projective **column** $k=(X:Y)$, with $z(k)=-X/Y$. Thus $z(\ker (u,v))=v/u$. Use the specified split embedding of $K$ at $p$, and write $U=\mathbf Z_p^\times$. Let $\epsilon(I_+)=-1,\epsilon(I_-)=1$. For $e=+,-$ define a measure $\mu_e$ by giving the depth-$s$ column ball $k_s$ the mass
$$
 \alpha^{-s}\big(\alpha\,\epsilon([I_e(k_s)])-\epsilon([I_e(k_{s-1})])\big),\qquad s\ge1 .
$$
Here the lattice is enlarged at $p$ by $p^{-s}$ times the preimage of the column line, as in the linked formula. These masses are compatible by the actual $p$-Brandt matrix. The sum of the first-level masses is $(a_p-(p+1)/\alpha)\epsilon(I_e)=(\alpha-\alpha^{-1})\epsilon(I_e)$.

## Transport of the marked ideal

For a nonhorizontal row $l$ at $13$ and a trace-line label $w$ at $3$, put $D_{w,l}=13M_w(l,0)$. This right subideal of $R$ has norm $39$, image $\ker l$ at $13$ and image $\ker\operatorname{Tr}(w\cdot)$ at $3$. Its class is one of the two negative vertices. Choose $q=q_{w,l}\in B^\times$ with $qI_e=D_{w,l}$; then $\operatorname{nrd}q=39$, and the choices differ by right multiplication by $\mu_4$. Left multiplication by $13q^{-1}$ identifies the variable lattice in the linked formula with $I_e(q^{-1}\ker L)$ through every depth. In that formula take the first moment and use the vanishing of the total centre to drop the constant $-\ell_p(t)$ in the total integral. Thus the remaining kernels are, individually,
$$
 \mathbf 1_{U}(u_q(k))\ell_p(u_q(k)),\qquad u_q(k)=z(M(q)k),\quad
 c_q=\xi(t_+)^{-1}\xi(z(l))\zeta(w)
$$
integrated against $\mu_e$ with coefficient $c_q$. The indicator convention gives value zero on the omitted set including the point at infinity. The common multiplier at this stage is $36(\alpha-1)/((\alpha+1)(\alpha-\beta))$.

For each of the twelve nonhorizontal $l$ there are two lines $w$ to each class by the degree-three Brandt matrix, giving twenty-four pairs for each $e$. Pair them by left multiplication by $i$. This changes $z(l)$ to $-z(l)$ and $w$ to $w/i$. The two old factors both change sign, as $\xi(-1)=\zeta(i)=-1$. There is no fixed pair because the action at three is nonsplit. Choose the actual generators $q,iq$ for a pair; their kernels agree since $\ell_p(-1)=0$. This leaves twelve pairs on each class. Changing a right unit on any chosen representative only reparametrizes its integral: left multiplication by that unit preserves $I_e$ and all the endpoint classes defining $\mu_e$.

Conjugation by $j$ preserves $R$ and exchanges $I_+,I_-$, hence exchanges the signs of the endpoint classes. Write $q^c=jqj^{-1}$, $J=M(j)$. One has $z(Jk)=-1/z(k)$ and $J_*\mu_+=-\mu_-$. At $13$ the transformed row has slope $-1/z(l)$. With $i=5\bmod13$ and $t_+=8$ one has $\xi(8)^2=-1$, so its old factor is the complex conjugate of the original factor. At three, $j$ acts as $z\mapsto\eta\bar z$, with $\eta=c/t$, $c^2=-8$, $c=1\bmod9$. The transformed label is $\bar w/\eta$. Its weight is $\zeta(t)\overline{\zeta(w)}=i^k\overline{\zeta(w)}$, where $\omega(1+i)=\zeta_8$ and $\zeta=\omega^{2k+4}$, $k$ odd. Thus $c_{q^c}=i^k\bar c_q$. In the first moment the inversion of $u_q$ and the sign change of the measure cancel. Define
$$
 d_q=(c_q+i^k\bar c_q)/(1+i^k)\in\{1,-1\}.
$$
These signs are ordinary integers since $c_q\in\mu_4$. For the twelve representatives with endpoint $I_+$ the exact normalized derivative is therefore
$$
  {72(1+i^k)(\alpha-1)\over(\alpha+1)(\alpha-\beta)}
  \int_{\mathbf P^1(\mathbf Q_p)}
       \sum_{q}d_q\mathbf1_U(u_q(k))\ell_p(u_q(k))\,d\mu_+(k).             \tag{1}
$$
The computation pairs first moments. At finite angular characters inversion still acts on the character. All fixed generator choices and both old characters can be made over $K$ before choosing the study embedding.

## Separation of the twenty-four points

If a zero or pole for $u_q$ coincides with one for $u_{q'}$, then $q'q^{-1}$ carries one coordinate axis into another. A Hamilton matrix has shape $\left(\begin{smallmatrix}b&v\\-\bar v&\bar b\end{smallmatrix}\right)$ over $K$, so this transformation is $h$ or $hj$ with $h\in K^\times$, $Nh=1$. Away from $2,3,13$ it is integral and invertible. At two and three norm one forces $h$ to be a unit. At either place over $13$, the reduction of $q$ has nonaxis image, so each of its rows is nonzero. Multiplication by $h$ scales the two rows by conjugates of opposite valuation, after switching the rows in the case $hj$. Integrality of $q'$ forces both valuations to be zero. Hence $h\in\mu_4$. At two both maps take $I_{+,2}$ onto $R_2$; $hj$ cannot preserve $R_2$, since $j\notin R_2$. In the remaining case $q'=h q$ represents the same left-unit pair. Each $u_q$ is invertible linear fractional and has distinct zero and pole. This proves the asserted pairwise disjointness, including after reduction away from a fixed finite set.

In fact for $q=b+v j$ both coordinates are Gaussian integers: at two $q\in R_2 g_+^{-1}$ with $g_+^{-1}=(1-(1+i)j)/3$, and they are integral elsewhere. The condition $q g_+\in R_2^\times$ implies $v\equiv-b(1+i)\bmod (1+i)^3$, with $b$ odd. Thus $v$ has valuation one at $1+i$ and $Nb+Nv=39$. The possible ordered norm pairs, obtained by the sums of two squares below $39$, are $(5,34),(13,26),(29,10),(37,2)$. In particular neither coefficient vanishes and all zero and pole coordinates are units outside the fixed set above $2,5,13,17,29,37$.

Fix the twelve choices and put $R_*(k)=\prod_q u_q(k)^{d_q}\in K(k)$. This map has degree twelve with twelve simple zeros and twelve simple poles. At all sufficiently large retained $p$, the integrand in (1) is exactly $\ell_p(R_*)$ off the twenty-four distinct residual balls. On the ball containing an exceptional point for $q_0$ it is exactly $\ell_p(R_*/u_{q_0}^{d_{q_0}})$. This exception applies on the entire ball. Formula (1) retains the actual ordinary mass of every other summand there. Proving nonvanishing of this regularized integral for infinitely many $p$ still requires arithmetic information about that measure and kernel together.
