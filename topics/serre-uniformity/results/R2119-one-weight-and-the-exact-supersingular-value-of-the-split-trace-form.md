# One weight suffices for every split trace, with the exact supersingular comparison

Use the notation of [the split trace form theorem](R2119-a-split-trace-form-and-a-linear-ordinary-discriminant-test.md). In particular $Y=H^2 W_{h-1}$ has expansion $\sum_D D t_D(R)q^D$, $h=(p-1)/2$ and $B=\partial H$.

**Theorem (proved).** At every supersingular point of the level-four curve one has
$$
                  Y=\frac{(Z_h^{*\sharp})^p}{4\vartheta B^{p-2}} .    \tag{1}
$$
Here $\sharp$ applies inverse Frobenius to the coefficients, as in §3 of the split trace form theorem. Both sides have the same weight, with the same theta multiplier. The division on the right is regular at these points because $\vartheta$ and $B$ are units there.

## 1. The single test in weight $p+1$

In fact all split CM traces vanish if and only if
$$
                             Z_h^*=0 .                             \tag{7}
$$
Thus one needs only the unmarked and marked operators of weight $p+1$. By (3) of the split trace form theorem and the corresponding level-one identity, the odd part uses the actual transport of the ordered two-torsion basis, and the part supported at multiples of four uses level one.

Here is the needed injectivity fact for either sign. If $Y\in S_{2p+3/2}(\Gamma_0(4);K)$ satisfies $\Theta^h Y=\delta Y$ on expansions with $\delta\in\{1,-1\}$, and $Y$ vanishes at every supersingular point, then $Y=0$. Indeed $P=Y/H$ is a cusp form of weight $p+5/2$ and
$$
                      L^h P=\delta H P
$$
as meromorphic forms by their expansions. The form $V=L^{h-1}P$ has weight $2p-1/2$ and order at least $1-h$ at every supersingular point. If its order there were $a\in[1-h,1]$, then $LV$ would have order $a-1$ because its leading multiplier in parameter $H$ is $(a+h)B$, nonzero in this range. This contradicts $LV=\delta H P$. Consequently $V/H^2$ is holomorphic away from cusps. It is also cuspidal, since $H$ is a unit at the cusps and $L$ preserves cusp vanishing there by the Serre derivative transformation law. Its weight is $3/2$, forcing zero by the index-six valence bound applied to its fourth power. Hence $P=0$. This argument also applies to [the inert trace form](R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md) of the same weight.

For (7), if $Z_h^*=0$ then in §3 of that theorem the pole bound for $W_{h-1}$ improves to one since only $i\le h-1$ occurs. Thus $Y=H^2 W_{h-1}$ vanishes at every supersingular point. Its expansion $\Theta T$ satisfies the injectivity fact with $\delta=\chi$. This gives $Y=0$, hence $T=0$. The converse is immediate.

## 2. The constant at a supersingular point

Use the regular matrix $\widetilde M_{ib}=H^{i+b}L^{i+b}\vartheta$ of §3 of the split trace form theorem. At a zero of $H$ it has entries
$$
                     (1/2)_{i+b} B^{i+b}\vartheta ,
$$
where $(v)_n$ denotes the rising factorial. Indeed at the $j$th step the weight has increased by $2j$ and the potential pole has order $j$, giving the next multiplier $(1/2+j)B$.

The bottom right entry of its inverse is
$$
        \frac1{\vartheta B^{2h-1}(1/2)_h (h-1)!}.
$$
After extracting the powers of $B$ and the theta factor, extract $(1/2)_i$ on each row. The resulting columns are monic polynomials of degrees $0,\ldots,h-1$ in $i$, so the ratio of the last principal cofactor to the determinant follows by Vandermonde. Wilson's theorem gives $(1/2)_h(h-1)!=-1/h$. In $H^2 W_{h-1}$ only the last column of the inverse survives by the orders in §3, and its prefactor is $1/2$. Since $-h/2=1/4$ this proves (1).
