# The two conjugate split rays give one fixed-level angular form through the entire first order

**已证明。** 对同一分裂辅助素数，取两个相反的真实单素射线输入。其双重 $\ell$-新消去算子后的增广在所有 Fourier 指标上为零。整个一阶形式等于固定层的一个有权四元 theta 和再施 $uU_\ell^2$。其角只依赖第一条真实邻边。未饱和旧格、两条旧退化和谱算子的一阶变化均可在指定根上处理。本稿给出原指定整普通谱分子的固定层表达式；其非零仍待证明。

Use the levels and conventions of [the two fixed-norm neighbor sums](R1082-two-quaternary-neighbor-sums-of-fixed-norm-in-the-actual-ordinary-fourier-expression.md). We use $q=\ell$, $k=\kappa+1$, $u=q^{\kappa-1}$, and $s=-u$. Keep the full $2,137$ data, and work first with the tame products before $p$-stabilization. Choose the precision $b\le a=v_p(q-1)$ and $\kappa$ sufficiently divisible that the fixed CM character weight is $1$ modulo $p^b$ on $p$-units. Let
$$
 h_+=f_\kappa\theta_K(\nu\rho_+),\qquad
 h_-=f_\kappa\theta_K(\nu\rho_-),\qquad \rho_-=\rho_+^c .
$$
The local digit defining $\rho_+$ on the first coordinate of $K_q$ is $d:\mathbf F_q^\times\to\mathbf Z/p^a$. Both single-prime characters induce the same diamond character on rational units, so the two inputs lie in exactly the same diamond-valued modular-form lattice. At augmentation their stabilized theta vectors are different. Take $S=U_q^2-u$ and the complete ring modulo $(p^b,Y^2)$, where $Y=[\delta]-1$. For the $+$ source omit ideals divisible by $\mathfrak l$ and for the $-$ source omit those divisible by $\bar{\mathfrak l}$. These conventions are used also at the trivial character.

### The difference of the two complete inputs

For $n>0$, including $q\mid n$, apply the imprimitive recursion of the neighbor calculation at $q^{2j}n$, $j=1,2$. Its proof uses only $q^2\mid q^{2j}n$. The group element $\omega=\rho_+(\bar{\mathfrak l})^2=\rho_-(\mathfrak l)^2$ is identical in the two recursions. On the primitive part $x\ne0\bmod q$, $Q(x,y)=0\bmod q$ forces both components $y_+$ and $y_-$ to be units. In particular the two primitive sums have identical zero-order arrays for each $j$, even when $q\mid n$. In the difference, a fixed-base term is multiplied by $(\omega-1)^2$ and the contribution of the first coefficient of $\omega$ times the difference of primitive augmentations is zero. It follows at once that $S(h_+-h_-)$ has zero augmentation at **every** index. One can also check this directly from the augmentation difference, a constant times $f_\kappa V_q\theta_\nu$. Its two old traces vanish because $a_q(f_\kappa)=a_q(\theta_\nu)=0$.

On a primitive vector whose first neighbor line is $e(t)=(t,1,-Nt)$, $t\in\mathbf F_{q^2}^\times$, we have
$$
        d(y_+)-d(y_-)=-d(Nt).
$$
The scalar used to lift the projective line has cancelled for every actual vector. This statement precedes summation over paths, classes or fixed flags.

To make the unweighted point sums precise, define for $z=(x,y)$
$$
 F(z)=\psi((x))^{\kappa-1}\nu((y)),\qquad
 \Theta_n(M)=\sum_{\substack{z\in M\\Q(z)=n}} F(z).
$$
Use zero on excluded coordinates as before. Fractional generators at $q$ cause no problem, since the two Hecke characters in $F$ are unramified there. On all the $q$-modified lattices we have $F(qz)=sF(z)$. The factor $1/8$ for the two unit groups has not yet been included. Let $M_t=L(e(t))$. Let $H_{j,t}$ denote the sum of $F(z)$ over the fixed-norm vectors at the endpoints of paths of length $j$ starting in this first edge, with $q^jz$ primitive in $L$. The primitive sums in the two original products use $s^j H_{j,t}/8$ with the additional particular ray label. Consequently
$$
 [Y]\,a_n(S^2(h_+-h_-))
    =-\frac{u^2}{8}\sum_t d(Nt)(H_{2,t}+H_{1,t}).              \tag{1}
$$
Here and below use a compatible Teichmüller-free additive digit in the indicated quotient; equivalently take the coefficient of $Y$ in the group-element expansions. All local weights at primes other than $q$ are those of the actual Fourier sum.

### Both endpoint restrictions disappear

At the first step, $H_{1,t}=\Theta_n(M_t)-\Theta_n(M_t\cap L)$. For a nonreturning path $L,M_t,N$, we claim $q^2z$ is primitive in $L$ for a vector $z\in N$ of norm $n$ if and only if $z\notin M_t$. If $z\in M_t$ then $q^2z\in qL$. Conversely take $z\notin M_t$ and set $w=qz\in M_t$. It is primitive in $M_t$. If it belonged to $L$ and were primitive there, its reduction would be isotropic of norm zero, orthogonal to $e(t)$ because $w\in M_t\cap L$. The nondegenerate quaternary form has Witt index one at $q$; two orthogonal isotropic lines coincide. Then the unique neighbor of $L$ containing $w/q$ would be $M_t$, a contradiction. If $w$ belonged to $qL$, the unique neighbor of $M_t$ containing $w/q$ would be $L$, contradicting $N\ne L$. Thus $qz\notin L$, as claimed.

Write $T_q^O$ for the unnormalized sum over all $q^2+1$ neighbors in the fixed genus. For $M=M_t$ we obtain
$$
 H_{2,t}+H_{1,t}
 = (T_q^O\Theta_n)(M)-\Theta_n(L)+\Theta_n(M)
     -\sum_{N\sim M}\Theta_n(N\cap M).                       \tag{2}
$$
This follows by the preceding equivalence and by putting back the one excluded neighbor $L$. For a vector in $M$ of norm prime to $q$, the lines in its orthogonal complement form a smooth ternary conic, hence there are $q+1$ neighboring lattices also containing it. For a primitive vector of $q$-divisible norm there is exactly one such line by Witt index one. For a vector in $qM$ every line is allowed. This gives respectively the last sum in (2) as $(q+1)\Theta_n(M)$ for $q\nmid n$, and $\Theta_n(M)+q^2s\,\Theta_{n/q^2}(M)$ for $q\mid n$, with nonintegral subscripts read as zero.

There is a uniform way to evaluate (2). The part of $(T_q^O\Theta_n)(M)$ not counted by its intersections is exactly
$$
 s^{-1}\bigl(\Theta_{q^2n}(M)-s\Theta_n(M)\bigr).
$$
Indeed multiplying a vector outside $M$ by $q$ gives one primitive norm-$q^2 n$ vector of $M$, and every such vector occurs on its unique neighbor. Therefore, at **every** $n$,
$$ H_{2,t}+H_{1,t}=s^{-1}\Theta_{q^2 n}(M_t)-\Theta_n(L).       \tag{3} $$
This proves the elimination of the endpoint vector restrictions, while retaining every genuine endpoint lattice.

### One form of fixed tame level and the two old coordinates

Write $\Theta(M)$ for the $q$-expansion with coefficients $\Theta_n(M)$, using a separate Fourier variable. Define the modular form over $\mathcal O/p^b$
$$
              G_q=\frac18\sum_{t\in\mathbf F_{q^2}^{\times}}
                      d(Nt)\,\Theta(M_t).
$$
Each summand is on the **fixed** classical tame level of the original product at augmentation before adding $q$. To check this, use the quaternary theta kernel with the two original finite conductor functions and its original harmonic polynomial at infinity. The new local Schwartz factor at $q$ is the characteristic function of $M_t\otimes\mathbf Z_q$, a self-dual integral lattice for $B$. The upper unipotents over $\mathbf Z_q$ fix it by integrality. The Fourier transform takes it to itself times the same Weil constant as for $L$ by self-duality and identical local quadratic space. Unit diagonal elements preserve the lattice and act with the same quadratic character as on $L$. Thus it has the same maximal-compact level in the Weil representation. At all other places keep the same Schwartz function. This proves the level assertion and the unchanged nebentype. Taking arbitrary additive lifts of $d$ gives the same form modulo $p^b$. The fixed-tame tensors can be viewed on the common fine level whenever necessary. Cusp membership can also be recovered from (4) below on the relevant localized old cuspidal component; the coefficient identity itself only requires modularity.

Each nonzero base-field norm has $q+1$ preimages, and $\sum_t d(Nt)=0\bmod p^a$ since $p$ is odd. Substituting (3) into (1) gives an identity of the entire first-order forms
$$
             S^2(h_+-h_-)=Y u\,U_q^2G_q.                       \tag{4}
$$
Here the fixed-level form is pulled into the $\Gamma_0(q)$ oldspace before applying $U_q$. The canonical $Y$ layer of the diamond-valued space identifies with that bottom space by the free-module trace construction. Equivalently use the full diamond-valued $q$-expansions: zero constant array and equality of every first coefficient identify (4) in this layer, by the $q$-expansion principle. This includes the indices divisible by $q$ and therefore both old degeneracy coordinates.

For the usual spherical good-prime operator of weight $k$, its middle recurrence term is $\mathbf1_{q\mid n}\epsilon(q)q^{k-1}a_n$, with $\epsilon(q)=1$. The same calculation of the intersections yields the Eichler relation for all $n$
$$          (T_q^O-q)\Theta=s^{-1} T_{q^2}\Theta.               \tag{5} $$
At the fixed old CM form the eigenvalue of $T_q$ is $a_q$, congruent to zero modulo $p^b$: the separated inducing values are opposite at weight one, and their unramified $K$ generators to exponent $\kappa$ are $1$ at the split study embeddings modulo $p^b$. In the local normalization of (5) the eigenvalue of $T_q^O-q$ is $s^{-1}(a_q^2-q^\kappa)\equiv q\bmod p^b$, a unit. Equation (4), proved before the old identification, avoids interchanging a fixed-level projector and the weighted first-edge operation.

Fix the original plus-target Hecke projection and $\ell$ refinement, applied to both inputs. Its old roots $\alpha,\beta$ have unit product and distinct residue. In the localized ordinary cuspidal module at this high weight, the augmentation of the Cayley–Hamilton polynomial and its argument are the fixed old ones. Every derivative of the projection operators or their polynomial coefficients multiplying (4) vanishes, by the full zero augmentation. At the fixed-level CM eigenline the two stabilizations are $g_\alpha=g-\beta V_qg$, $g_\beta=g-\alpha V_qg$. The unshifted old form $g$ is $(\alpha g_\alpha-\beta g_\beta)/(\alpha-\beta)$, since $U_q g_\alpha=\alpha g_\alpha$, $U_q g_\beta=\beta g_\beta$. Thus its contribution from (4) on the plus branch is the fixed-level contribution of $G_q$ multiplied by
$$                  u\,\frac{\alpha^3}{\alpha-\beta},          \tag{6} $$
a $p$-unit. With an integral spectral numerator this statement follows by applying its old polynomial first, landing in the actual CM line, and then the displayed two-vector calculation. The ordinary projector commutes with pull-up and the good-prime degeneracies in (4). The established high-weight stabilization correction for the unstabilized input is zero at this precision.

### The crossed period with the same target

There is also a distinction between the **same** target tested on the two inputs and comparing two moving projectors. With target character $\chi_1=\nu\Lambda_w\rho_+$, the input $h_+$ has opposite binary character $\chi_2=\nu\rho_-^{-1}$. This gives the active target $\gamma\Lambda_w\eta$ and the fixed companion $\Lambda_w$, $\eta=\rho_+/\rho_-$. On $h_-$ the opposite binary character is instead $\nu\rho_+^{-1}$. The two toric characters now are
$$                  \mu_1=\gamma\Lambda_w,\qquad
                      \mu_2=\Lambda_w\eta.                    \tag{7} $$
The full local matrix test is a row with both ramified coordinates in the first split component, exactly the original [row tensor including its norm](R1082-split-shimizu-integral-tensor-and-full-norm-correction.md). The first leg is the fixed genus period, at the horizontal or central maximal-at-$q$ vertex. The horizontal translation differs by its true unramified toric scalar, a $p$-unit. Every norm correction has the same fixed maximal first period. The second leg includes the complete descending orbit or its spherical term. At the fixed primes one retains the genus-$137$ test with all $136$ marks and the two $32$ orientations in comparing to points. If unramified ray components are removed from the fixed-place normalizations, their true scalars or equivalent transported measures must be included. For instance the rational restrictions of the two moving characters in each binary pair multiply to one; at the ramified place $7$ their unitary unramified twists cancel on the equal-norm fiber. One may additionally take the two single-prime digits of both chosen $2$-generators to vanish by the same disjoint-valuation Kummer construction.

The full $136$-term maximal-at-$q$ signed elliptic genus is torsion in the class-number-one construction. Its plus-flag high-weight period in the algebraic CM frames is zero modulo the chosen interpolation precision, by the actual Kriz–Li congruence on the two fixed $32$ orientations and their fixed torsion-clearing scalar. Consequently the crossed **toric-output** first coefficient vanishes at that precision in these integral frames, including the true trivial-character correction. This observation removes the crossed elliptic point contribution on that side. Identifying an ordinary numerator with these toric-output values still requires the global Shimizu scalar, archimedean and CM period frames, target Petersson norm, and the actual stabilizations. The remaining fixed-level Fourier expression $G_q$ continues to involve the labeled endpoints $M_t$. No nonvanishing of its specified fixed-level CM projection is used in (1)–(7).