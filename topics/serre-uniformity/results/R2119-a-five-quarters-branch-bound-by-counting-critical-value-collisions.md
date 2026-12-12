# Counting critical values in many logarithm windows

Use the notation of [the strip construction](R2119-a-linear-branch-bound-for-lifts-on-the-full-elliptic-torsion-tower.md) and the estimates (10) and following in §1 of [the wide rectangle theorem](R2119-many-high-interior-points-in-every-marked-theta-fibre.md). The following strengthens both the quantitative alternatives of the branch-value proof and its height bound.

**Theorem (proved).** Every lifted connected cover $\pi$ other than the stated power factors has $\gg_a p^{5/4}$ distinct branch values $b$ with
$$
                         0<|b^f-1|\le e^{-c_a p^{1/4}} .
$$
In the notation of §8, $h(P)+\deg P\gg_a p^{3/2}$. In particular, for primitive exponents, full monodromy on the entire elliptic torsion tower holds for all moving covers of the root coordinate with at most $c_a p^{5/4}$ branch values, for a sufficiently small positive constant $c_a$.

## 1. Shifted windows

Put $R=\sqrt r$. We may suppose $a_2\ne0$ and $\pi$ does not factor the power $x\mapsto x^{a_2}$, relabeling the triple if necessary. For each of the $\gg r^2$ frames $m$ in the branch-value proof, we use all integers $k$ with $|k|\le c_* R$ for a sufficiently small fixed $c_*>0$. The continuous scaled parameters $m/r$ range over $[\epsilon,2\epsilon]$. Choose $c_*$ small enough in everything that follows, after all fixed widths of the local boxes have been specified.

For end $j=0,1$ and its sign $\sigma_j=1,-1$ define
$$
   g_j(s)=s+\pi\big(T(Z_j+\sigma_j s)-T(Z_j)\big),\qquad
                V_j=e^s(1-e^{-2g_j(s)})+O_a(e^{-cR}).
$$
The estimate holds for $|s|\le\kappa R$ with derivatives on a slightly smaller disk, by the wider rectangle estimate. In particular $|g_j'-1|\le1/4$ and $g_j''=O(1/R)$. There is a unique
$$
             s_{jk}=d_{jk}+\sigma_j 2\pi i k,\qquad
              d_{jk}\in\mathbf R,\quad \Re g_j(s_{jk})=0
$$
in this disk. Indeed the real derivative in the horizontal direction is at least $3/4$, and at $d=0$ the real part is $O(k^2/R)$ since $g_j(0)=0$ and $g_j'(0)$ is real. Thus $d_{jk}=O(k^2/R)$. The shifted endpoints for the real logarithmic radius are
$$
                          D_{jk}=Z_j+\sigma_j d_{jk}.
$$
At $Z=D_{jk}+2\pi i k$ one has $W+\sigma_j\Re Z=0$ by construction. The left endpoints still satisfy $-D_{0k}\asymp R$, and $D_{1k}\asymp R$.

Use the central inverse of §4 of the branch-value proof in the shifted strip
$$
     D_{0k}+C\le\Re Z\le D_{1k}-C,\qquad |\Im Z-2\pi k|\le5\pi .
$$
It gives an inverse on the annulus with endpoints $D_{0k}+C+1$ and $D_{1k}-C-1$ in the logarithmic radius, slit in any direction other than the positive one. The argument is unchanged because $W\pm\Re Z\ge 3C/4-O(1)$ using the new endpoint equalities, the four-term Laurent formula applies there, and one takes the logarithm with imaginary part near $2\pi k$. The inverse along the positive axis now lies within $1/4$ of $\log|V|+2\pi i k$, which need not be real.

For the two end boxes use $S=s-s_{jk}$ and $\widetilde V_j=e^{-d_{jk}}V_j$. The exact model on any fixed box is
$$
 \widetilde V_j=e^S\big(1-e^{-2g_j(s_{jk}+S)}\big)+O_a(e^{-c'R}),
$$
since $e^{s_{jk}}=e^{d_{jk}}$, with $c_*$ small enough. Uniformly with the first derivative this differs by $O_{\rm box}(c_*+1/R)$ from
$$
             e^S-e^{i\phi} e^{-\lambda S},\quad
 e^{i\phi}=e^{-2g_j(s_{jk})},\qquad
                  \lambda=2\Re g'_j(s_{jk})-1\in[1/2,3/2].
$$
Indeed $|\Im g'_j(s_{jk})|=O(c_*)$. The tree argument of §5 of the branch-value proof now applies to these end boxes. For precision, the critical bands for this model have centers $((2l+1)\pi+\phi)/(1+\lambda)$ in $\Im S$. All bounds on the moduli at the vertical sides and the derivative off the bands are uniform in $\phi$. Choose the same large fixed box widths with slack for a starting point within $1/4$ of $C+3$, and only then make $c_*$ small. At any true critical point in the box the derivative of the model is small. Factoring its derivative as $e^S+\lambda e^{i\phi}e^{-\lambda S}$ shows that its critical value in the perturbed map has modulus at most $5$, so the base $e^{C+3}$ remains regular. The common-center star, slit and joining neighborhoods are chosen as there, with the base transported from the central inverse at this logarithm window. This proof requires only the stated proximity of the starting preimage, not reality.

Consequently for **every** pair $(m,k)$ the inverse image of the branch set of $\pi$ under $X\mapsto X^{a_2}$ contains at least one point whose Möbius coordinate $V$ is a true end critical value in one of these boxes. Otherwise the constructed right inverse and the local identity $Y_p=X^{a_2}$ force a power factorization exactly as in §§1 and 7. Select one such witness for each pair. We next bound repetitions among these selections.

## 2. Smooth coordinates for the critical values

Fix an end $j$ and write $\sigma=\sigma_j$, $a=m/r$ for the continuous scalar parameter in this calculation, and $h=1/R$. By §6 of the branch-value proof write
$$
            T(Z)=R\mathcal T(Z/R,a),\qquad Z_j=R\mathcal Z_j(a).
$$
The parameters $f,\Lambda_p$ are fixed for the profile and the derivative bounds below are uniform on their allowed compact ranges. Define
$$
 G(\xi,a)=\xi+\pi\big(\mathcal T(\mathcal Z_j(a)+\sigma\xi,a)
                                          -\mathcal T(\mathcal Z_j(a),a)\big),
       \qquad s=R\xi .
$$
Thus $g_j(s)=RG(\xi,a)$ and $g_j'=G_\xi$. At a true critical point of the end map in the selected boxes, we have
$$
                   1+(2g_j'-1)e^{-2g_j}=O_a(e^{-c'R}) .
$$
Indeed differentiate the wider rectangle estimate and divide by $e^s$, shrinking $c_*$ if needed. In the following formulas $\log(2G_\xi-1)$ uses the branch real for positive real arguments. Taking a logarithm gives
$$
       G(\xi,a)-\tfrac h2\log(2G_\xi-1)
              =i\pi y+O(e^{-c''R}),\qquad
             y=(l+1/2)/R,\quad l\in\mathbf Z .                    \tag{11}
$$
Here $|\xi|,|y|=O(c_*+1/R)$, and constants in exponential bounds may be decreased. The derivative of the left side with respect to $\xi$ at $\xi=h=0$ is $1+\sigma\pi T'(Z_j)\in[3/4,5/4]$. Hence, uniformly in $a$, the equation without the error has a unique small smooth solution $\xi=\xi(a,y,h)$ by the implicit function theorem. This solution models the true $s/R$ up to exponential error, by the uniform local inverse and the smallness of $c_*$. Smoothness holds also on a slightly larger real $a$-interval than $[\epsilon,2\epsilon]$.

Define the complex-valued smooth function
$$
 \mathcal L(a,y,h)=\mathcal Z_j(a)+\sigma\xi(a,y,h)
           +\sigma h\log\frac{2G_\xi}{2G_\xi-1},
$$
evaluating the derivative at the model solution and choosing the logarithm real at $y=0$. Since $1-e^{-2g_j}=2g'_j/(2g'_j-1)+O(e^{-c'R})$ at the critical point, the logarithm of the unscaled witness in the $V$ coordinate obeys
$$
                    \log V=R\mathcal L(a,y,h)+O(e^{-c''R})
                                      \pmod {2\pi i\mathbf Z}.       \tag{12}
$$
In particular its scaled real part $x=\Re\mathcal L$ has derivative in $a$ bounded above and away from zero in absolute value, since at $y=h=0$ it is $\mathcal Z_j(a)$, strictly monotone with derivative bounded away from zero by the explicit $T_j$. Invert this scaled real part for $a$ and put
$$
                  \Psi(x,y,h)=\Im\mathcal L(a(x,y,h),y,h).
$$
All these functions can be taken on a common rectangle in $x,y$ containing every value just used. Indeed the slightly extended $a$-interval gives a fixed margin on the real image at $y=h=0$, and the perturbations are uniformly small.

The crucial mixed derivative satisfies
$$
                          |\Psi_{xy}|\asymp 1                       \tag{13}
$$
and has constant sign there, after making the range of $y,h$ small enough. To verify this, at $y=h=0$ the imaginary part vanishes for every $a$, so
$$
      \Psi_y(x,0,0)=\sigma\pi\big(1+\sigma\pi T'(Z_j)\big)^{-1},
                          \qquad x=\mathcal Z_j(a).
$$
Let $J=N+j$ and set $u=A/t_J^2=(4f^2Ja/\Lambda_p)/(1-4f^2Ja/\Lambda_p)$. Substituting the derivative of §2 of the branch-value proof at $t_J$ gives
$$
          (1+\sigma\pi T'(Z_j))^{-1}
               =\frac{4J+\sigma(1-u)}{4J}.
$$
Its $a$-derivative has constant sign and is bounded away from zero. Together with the bounds for $\mathcal Z_j'$ this proves (13) by continuity and compactness.

## 3. Counting repeated values

Each witness gives an index $(j,m,l)$. A given index accounts for only $O(1)$ windows $k$, because $\Im s=R\Im\xi(a,y,h)+O(e^{-c''R})$ must be within a fixed box width of $\sigma 2\pi k$. It follows that there are $\gg r^2R$ distinct selected indices. The two ends have disjoint ranges in $\log|V|$, and for any fixed $l$ two different $m$ cannot produce the same $V$. Indeed $a$ has mesh $1/r^2$, the real part in (12) is strictly monotone with derivative of magnitude $\asymp R$ in $a$, and the errors are exponentially small.

Fix now two distinct integers $l,l'$ for a single end, and put $y=(l+1/2)/R$, $y'=(l'+1/2)/R$. If the same $V$ arises at both indices, the two real coordinates $x$ agree to exponential precision by (12). Hence at the first coordinate $x$ one must have
$$
          R\big(\Psi(x,y,h)-\Psi(x,y',h)\big)
                    \in 2\pi\mathbf Z+O(e^{-c'''R}).
$$
By (13) the derivative in $x$ of the left side has magnitude $\asymp|l-l'|$ and fixed sign. The bounded $x$-interval therefore allows only $O(|l-l'|)$ intervals, each of exponentially small length. Each interval accommodates at most one choice of $m$ and one choice of $m'$ by the real mesh estimate, enlarging the interval by the exponential tolerance. Summing over $|l|,|l'|\ll R$ gives $O(R^3)$ colliding pairs of distinct indices, negligible compared with $r^2R=R^5$. Thus the number of distinct witnesses $V$ is $\gg R^5\asymp p^{5/4}$.

All these values have $\log|V|$ of size $\asymp R$ in absolute value by (12), with opposite signs at the two ends. Transforming back to $X$ and raising to $a_2$ has bounded multiplicity and gives the claimed exponential proximity and non-equality, exactly as in §8 of the branch-value proof. Summing at every archimedean embedding as in that section now gives $h(P)+\deg P\gg_a p^{5/4+1/4}$. The monodromy statement follows by the same subgroup argument as in §7.


## 4. Intermediate maps on the original marked curve

On the marked curve $\mathcal X$ of [the wide rectangle theorem](R2119-many-high-interior-points-in-every-marked-theta-fibre.md) suppose $Y_p$ factors as $\pi\circ\varphi$ with $\pi$ other than a listed power. Then
$$
                    \deg\varphi\ll_a p^{3/4}.
$$
Indeed Riemann–Hurwitz for $\pi$ gives $2g(C)-2+2\deg\pi\gg_a p^{5/4}$. Applying it also to $\varphi$ gives
$$
 \deg\varphi\,(2g(C)-2+2\deg\pi)
          \le 2g(\mathcal X)-2+2\deg Y_p\ll_a p^2
$$
by the degree estimate there and Riemann–Hurwitz for the $j$-map, branched over at most three values. This last assertion on $\deg\varphi$ uses the original marked curve. The branch-value assertion itself allows every further elliptic torsion level.
