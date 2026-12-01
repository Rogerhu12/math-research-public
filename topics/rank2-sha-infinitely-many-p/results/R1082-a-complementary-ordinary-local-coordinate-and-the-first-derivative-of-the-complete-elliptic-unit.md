# A complementary ordinary local coordinate and the first derivative of the complete elliptic unit

**已证明。** 对原惰 $p$ 的全部 Coleman 单位，在同一个真实第二分点方向上，若干指定系数给出完整的两个剩余局部坐标。其中第二个在通常椭圆 Kummer 直线上为同构。两个高阶系数差给出这个互补坐标在研究分点方向的真实一次导数。应用于原完整全局椭圆单位，其非零会推出原 $\Sha[p^\infty]=0$。本文没有证明无穷多个 $p$ 的该数非零。

Use $q=p^2$, $N=q-1$, $w$ the strict Lubin–Tate coordinate, and the two scalar-extended branches of [the true finite local row](R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md). Write $k=\mathbf F_q$. All coefficients in this proof are taken modulo $p$. For an underlying local unit with Coleman differential $\sum_j a_j w^{j-1}dw$ put
$$
 D_j=a_{p+jN},\qquad B_j=a_{1+(j+1)N}.
$$
Projection gives these functionals on the $\omega^p$ and $\omega$ branches respectively. Where $B_j^p$ is used as an $\omega^p$-row, take $p$th powers on the values on underlying units and then extend $k$-linearly; equivalently $B_j^p=D_{(j+1)p}$ by Cartier. The resulting formulas are valid on every scalar tensor, not just on the actual single unit. In particular $B_0^p=D_p=D_0$ by double Cartier.

### The actual change of argument

For $\gamma=1+p\alpha\in\Gamma$ let $c$ be the residue of $\alpha$ and set $s=w^N$. In this precision the true formal group gives
$$
 \frac{[\gamma]w}{w}=1-cs-c^p s^{p+1}+O(s^{p+3}).                 \tag{1}
$$
Indeed $[p\alpha]w=-cw^q+O(w^{q^2})$ and the addition law $F(x,y)$ is used with first argument $w$ and second argument $[p\alpha]w$. Its nontrivial homogeneous degrees are $1\bmod N$. All mixed exponents are multiples of $p$ separately after reduction, since the invariant differential is $dw$ there. Write $z=w+\lambda_q w^q+\lambda_{2q-1}w^{2q-1}+\cdots$ and $V=x+y$. In degree $q$ the mixed polynomial is $F_q=-\lambda_q(V^q-x^q-y^q)$ with $-p\lambda_q\equiv1$. The coefficient at $y^p$ is $1$ in the residue field by $\binom qp/p=\binom{q-1}{p-1}\equiv1$. The next possible exponent is $2p$. The degree-$2q-1$ polynomial is
$$
 F_{2q-1}=-q\lambda_qV^{q-1}F_q-\lambda_{2q-1}(V^{2q-1}-x^{2q-1}-y^{2q-1}).
$$
It is zero modulo $p$. In fact $v_p(q\lambda_q)=1$, and comparing $z(-pw+w^q)=-p z(w)$ gives $\lambda_{2q-1}=-q\lambda_q(-p)^{q-1}/((-p)^{2q-1}+p)$ of positive valuation. All remaining mixed terms have total degree at least $3q-2$ and second exponent at least $p$, so they do not enter the stated range. This proves (1).

Write $\Delta L=L(\gamma u)-L(u)$. Substitution using (1) gives
$$
 \begin{array}{ll}
 \Delta D_1=cD_0,& \Delta D_2=2cD_1+c^2D_0,\\
 \Delta D_{p+1}=(c+c^p)D_0,&
 \Delta D_{p+2}=2cD_{p+1}+2c^pD_1+(c^2+2c^{p+1})D_0 .
 \end{array}                                                      \tag{2}
$$
For the arithmetic in the last two lines, an old $D_j$, $0\le j<p$, starts with exponent $p-1+jN$ whose lower two base-$p$ digits are $(p-1-j,0)$. Therefore its affine binomial contribution to new index $p+1$ or $p+2$ vanishes. The first nonlinear term at shift $p+1$ contributes $c^pD_0$ at $p+1$, and $2c^p D_1+2c^{p+1}D_0$ at $p+2$. The remaining sources start with $D_p=D_0$ or $D_{p+1}$ and give the indicated affine terms.

On the other branch
$$
 \Delta B_1=c B_0,\qquad
 \Delta B_{p+1}=(c^{p+1}+c^p)B_0+c^pB_1+c B_p .                \tag{3}
$$
Indeed an old $B_j$, $0\le j<p$, starts with $(j+1)N$ with lower digits $(p-1-j,p-1)$, so the affine contributions from $j=0,1$ at new index $p+1$ are $c^{p+1}B_0,c^pB_1$. The mixed term contributes $c^p B_0$ and the old index $p$ contributes $cB_p$. Here $B_p=a_{1+(p+1)N}=a_{p+N}^p$ by Cartier. The two conjugate branches and all scalar Frobenius conventions consequently give
$$
 \Delta D_{2p}=c^pD_0,\qquad
 \Delta(B_{p+1}^p)=(c^{p+1}+c)D_0+cD_{2p}+c^pD_1 .
                                                                    \tag{4}
$$

### A genuine local dual basis

The row
$$
 R=D_{p+1}-D_1-D_{2p}                                             \tag{5}
$$
is $\Gamma$-invariant by (2),(4). It therefore lives on the reduced closed-point local cohomology. The two rows $(D_0,R)$ are a basis of its dual. Here is a direct proof of independence in the physical norm-coherent unit group. Take any $b\in\mathbf F_{q^f}^\times$ for a fixed $f\ge5$. The polynomial $h(T)=-pT+T^q$ has $h^f(T)-T$ with simple roots modulo $p$, where the superscript means iteration. Hensel lift the root $b^{-1}$ and take its full $f$-term orbit $\beta_0,\ldots,\beta_{f-1}$. Unramified Frobenius permutes it by uniqueness of the lifts. The polynomial $\prod_i(\beta_i-w)$ is over the base unramified quadratic field and is Coleman-norm fixed: the product of $\beta_i-y$ over $h(y)=h(w)$ is $h(\beta_i)-h(w)$. Dividing by the Teichmüller lift of the constant residue puts its compatible evaluations in principal units, without changing their logarithmic derivative. On this unit $a_j=-\operatorname{Tr}_{k_f/k}(b^j)$. The four exponents
$$
 p,\quad q+p-1,\quad(p+1)q-1,\quad p(2q-1)
$$
give independent trace-polynomial functions of $b$. Their nonzero base-$q$ digit strings respectively are $(p)$, $(p-1,1)$, $(q-1,p)$ and $(q-p,2p-1)$, in increasing digit positions. They have disjoint full cyclic-shift orbits modulo $q^f-1$, with no repetitions since $f\ge5$. Orthogonality of distinct powers on $k_f^\times$ proves independence in characteristic $p$. Thus (5) cannot be a multiple of $D_0$. The residual dimension is exactly two from the free local model. Since the true usual finite line is $\ker D_0$, restriction of $R$ to it is an isomorphism. Under the conjugation used to identify the residual representation with $E[p]$, it is therefore a nonzero scalar times the corresponding reduction of $\log_E((p+1)P)/p$ on the local elliptic Kummer line (allowing conjugation of the scalar embedding). Here $[p+1]$ kills $E(\mathbf F_q)$ by $\operatorname{Fr}_p^2=[-p]$, and on the formal group the logarithm is an isomorphism on the $p$-maximal ideal. This identifies the local functional and does not assume any fixed rational point has a nonzero residual logarithm.

### A physical first derivative of the complementary coordinate

Set
$$
 C_1=(D_{p+2}-D_2)/2,\qquad C_2=B_{p+1}^p-D_1,\qquad R_X=C_1-C_2 .
$$
Equations (2)–(4) give exactly
$$
 \Delta C_1=c(D_{p+1}-D_1)+c^p D_1+c^{p+1}D_0,\qquad
 \Delta C_2=cD_{2p}+c^pD_1+c^{p+1}D_0,\qquad
 \Delta R_X=cR .                                                  \tag{6}
$$
In particular $R+XR_X$ is linear on the physical local Iwasawa units for the genuine principal second-division character $\gamma\mapsto1+c(\gamma)X$ in $k[X]/X^2$.

For the true globally smoothed $g$, the vector of signed maximal minors lies in $\mathfrak m^{d_p-1}$ in the minimal global complex by [the integral determinant](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md). Its constant term on this second-division deformation is therefore zero since $d_p\ge2$. The coefficient of $X$ defines a global residual $H^1$: in the minimal two-term complex there is no incoming differential, and the cocycle equation divided by $X$ gives the residual equation. Equivalently this is the preimage under multiplication by $X$ in global cohomology, unique because residual $H^0=0$. It has the actual local Kummer condition: the finite row $D_0+XD_1$ on this deformation reads $D_1(g)=0$ by the true finite row theorem. At primes above $2,137$ the two residual inertia representations have no invariants, and away from $p,2,137$ the global cohomology is unramified. Thus this is a genuine residual Selmer class, and $R_X(g)$ is the complementary coordinate (5) of its local Kummer value. If $d_p\ge3$ the global vector is in $\mathfrak m^2$ and the entire class, hence this value, is zero. In particular
$$
 R_X(g)\ne0 \quad\Longrightarrow\quad d_p=2,\qquad
                \Sha(E/\mathbf Q)[p^\infty]=0 .
$$
All constituent coefficients entering $R_X(g)$ are from the same original norm-coherent unit. Replacing a constituent coefficient or residual local Kummer point by an independently chosen one does not establish this nonvanishing.
