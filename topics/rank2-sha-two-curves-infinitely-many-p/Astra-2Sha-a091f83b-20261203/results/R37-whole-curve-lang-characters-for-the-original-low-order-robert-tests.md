# Whole-curve Lang characters for the original low-order Robert tests

Take any sufficiently large inert prime $p$ outside the fixed good-reduction and original cofactor exceptions, with $a=137,b=219$. Write $k=\mathbf F_{p^2}$, $q=p^2$, $\Phi=\mathbf Q_{p^2}$, $\mathcal O=\mathbf Z_{p^2}$, $\pi=-p$, $\Phi_n=\Phi(E[p^n])$, and take the actual compatible CM division and Weil frames of R20. We give a statement for $A_d=R_d$ with $d=a$ or $b$. Let $G$ be the other original $R_{d'}$, with full divisor $s=\sum_Ts_T[T]$. Thus $s_T=\pm2$ on the distinct supporting points: the R17 explicit signed points are distinct on each dyadic coset, and the two cosets are different. They have distinct reductions and are disjoint from $O$. Multiplication by $\pi=-p$ permutes their divisor with its exact multiplicities: the dyadic component is fixed as $-p\equiv1\bmod4$, and the odd weights of R17 change by $\chi_{d'}(p^2)=1$. Thus $\operatorname{Norm}_{[\pi]}G=G$, including the normalization at $O$ by oddness as in R35. Each $R_d$ is defined over $\Phi$ since $d$ is a $p$-adic unit and becomes a square in this unramified quadratic field. Individual marks need not be $\Phi$-rational; their geometric local calculation below is after their finite unramified field of definition. The argument also works for a fixed normalized test function of isogeny norm itself with a tame divisor permuted by $[\pi]$.

Let $X_d$ be the true $\psi^{-1}$-twisted first class of R20, $\Gamma=1+p\mathcal O$ and $I$ its augmentation ideal. Fix genuine exponents $e_1,e_2:\mathcal O^\times\to\mathbf Z_p$ in a basis of $\Gamma$, zero on the tame subgroup. For $i+j\le2$, $h\ge1$, fix a $\mathbf Z/p^h$-linear functional $\lambda:\mathcal O/p^h\to\mathbf Z/p^h$ and $n\ge h+1$. Set $L=\Phi_n$, $A=R_d(P_n)$ and
$$
 m(u)=\lambda\!\left(\bar u^{-1}\binom{e_1(u)}i\binom{e_2(u)}j\right),
 \quad u\in(\mathcal O/p^n)^\times,\qquad
 f(Z)=\prod_u G(Z+[u]P_n)^{m(u)}.                                        \tag{1}
$$
Use any integer lifts in the product. The exponents are well-defined since principal exponents at level $n$ are defined mod $p^{n-1}$ and $2$ is a unit. They retain the actual angular and principal CM coefficient twist; $\lambda$ is applied to the weight before it is used as a scalar exponent. If the usual primary group for $d$ is infinite, the finite constant-group character constructed below is zero on the **whole punctured curve**
$$
            \mathscr L_{d,G;i,j,\lambda,n,h}
            =0\quad\text{in } H^1_{\rm et}
            (E_k\setminus\{\bar T:s_T\ne0\},\mathbf Z/p^h).              \tag{2}
$$
In particular its geometric local inertia at every original mark is zero, to every precision $h$. Its local inertia is $s_T$ times one universal local character determined by the original $A$ and weights (1). Triviality of this universal inertia is also sufficient for (2) with the two indicated original functions, without any assumption of infinite usual primary groups. No horizontal nonvanishing is asserted.

## 1. The original class tests every geometric closed point

By R20's maximal-minor argument and original usual Selmer comparison, infinite usual $\Sha(E_d/\mathbf Q)[p^\infty]$ implies $X_d\in I^3 H^1_{\rm Iw}(\Phi,T_X)$ in the indicated local branch. The inclusion concerns the local free module and is integral. For every finite unramified $B/\Phi$ its restriction still belongs to $I^3$: the division tower is totally ramified, its group is unchanged after base extension, and restriction is linear over its Iwasawa algebra. Corestriction and restriction in this disjoint square commute between adjacent ramified layers.

Take any $c\in E(k_B)$ outside the reduced support of $s$. Since $E$ is supersingular, every geometric special-fiber point is prime-to-$p$ torsion. It has a unique prime-to-$p$ lift $\tilde c$ in $E(B)$. Multiplication by $\pi$ is bijective on this finite torsion group. Take the periodic sequence $c_m$ in the tame lifts with $[\pi]c_{m+1}=c_m$ and $c_n=\tilde c$. Since the support is $[\pi]$-stable, all these reductions avoid it. The units $G(c_m+P_m)$ form a true norm-coherent family in $B\Phi_m$: the relative conjugates range over all $\pi$-division translates, and $\operatorname{Norm}_{[\pi]}G=G$ as above. Twist by $\bar\psi^{-1}$, project the tame subgroup precisely as in the second column of R20, and use it as the test class. The resulting pairing with $\operatorname{res}_B X_d$ belongs to $I^3$. Reading its coefficient of degree $(i,j)$ mod $p^h$ at level $n$ is legitimate: binomial weights factor through that quotient, and cells refine by norm compatibility. R20 (3) applies unchanged over $B$, including $|\Delta|^{-2}$, a unit, and the same Weil roots. Applied to the low coefficient, then to $\lambda$, it gives
$$
                \log_{\zeta_h}(A,f(\tilde c))_{LB,p^h}=0.                 \tag{3}
$$
This holds independently at every closed point over its finite field of definition, including degrees divisible by $p$. It uses actual translates with their base-dependent periodic lifts; fixing $c_m=\tilde c$ at every level would in general be incorrect.

## 2. A finite étale character on the punctured special fiber

Let $\mathfrak m$ be the maximal ideal of $L$. Choose $M>2v_L(p^h)+1$ with $v_L(\mathfrak m)=1$. Hensel's lemma at $1$ for $X^{p^h}=1+x$ implies $1+\mathfrak m^M\subset (L^\times)^{p^h}$, also over every unramified extension. Thus the homomorphism $\rho_A(v)=\log_{\zeta_h}(A,v)_{L,p^h}$ on $\mathcal O_L^\times$ factors through $\mathcal U_M(k)$, where $\mathcal U_M=\operatorname{Gr}_M\mathbf G_m$ is the Greenberg realization over $k$ of the units mod $\mathfrak m^M$. This is a smooth connected commutative group with reduction $\mathbf G_m$ and successive additive kernels (equivalently one can work on perfections, which preserve the étale site). For its unramified extension with residue $k_s$, its $k_s$-points are exactly the units of $\mathcal O_{LB_s}/\mathfrak m^M$. We use the same Greenberg functor on the good elliptic model.

There is an algebraic morphism of commutative groups
$$
       b_M:E_k\longrightarrow\operatorname{Gr}_M E,\qquad
       b_M\circ{\rm red}=[\pi]^M.                                        \tag{4}
$$
Indeed the formal kernel of reduction at geometric points is killed mod $\mathfrak m^M$ by $[\pi]^M$: the integral expansion $[\pi](t)=\pi t+O(t^2)$ sends the $\mathfrak m^r$-kernel into the $\mathfrak m^{r+1}$-kernel for $r\ge1$. Reduction of the smooth group is smooth surjective; on its fiber product with itself the two composites with $[\pi]^M$ are equal on geometric points, hence equal since the fiber product is smooth and reduced. Faithfully flat descent gives (4). On a point $z\in E(k_s)$ it gives the truncation of the tame lift of $\operatorname{Fr}_q^M z$, because one can lift $z$ tamely before applying $[\pi]^M$, whose reduction raises coordinates to the $q^M$ power. There is no inverse Frobenius in (4). The displayed forward power permutes the closed points in each finite field and preserves the open set in (2).

The $\mathcal O_L$-section $[u]P_n$ of the good model reduces to $O$. Consequently evaluating the right side of (1) at $b_M(z)$ gives a morphism $\tilde f:U\to\mathcal U_M$ on $U=E_k\setminus\operatorname{supp}\bar s$. To see regularity, each translated $G$ and its inverse are regular on the integral model with its zero and pole sections removed. These sections all reduce to the listed marks. Applying Greenberg and (4) factors through this open subfunctor. A change of exponent lifts contributes a $p^h$-th power and gives the same character below.

The Lang isogeny $\operatorname{Fr}_q(x)/x$ of $\mathcal U_M$ is a finite étale torsor with constant kernel $\mathcal U_M(k)$. Push its character out under $\rho_A$ and pull back by $\tilde f$. This defines $\mathscr L$ in the group in (2) without an $\ell=p$ sheaf-function comparison: it is literally a character of a finite étale covering with values in the constant group $\mathbf Z/p^h$. For $z\in U(k_s)$ take a geometric Lang preimage $x$. Arithmetic $q^s$-Frobenius translates it by
$$
       \operatorname{Fr}_q^s(x)/x
       =\prod_{j=0}^{s-1}\operatorname{Fr}_q^j(\tilde f(z)).
$$
This is the reduction of the unramified norm $N_{LB_s/L}f(\widetilde{\operatorname{Fr}_q^M z})$. Its character under $\rho_A$ is exactly the Hilbert logarithm in (3) with $c=\operatorname{Fr}_q^M z$, by the norm projection formula in the **second** argument. There is no multiplication by the unramified degree: restriction of both arguments from $L$ is not the operation here. With geometric Frobenius all characters acquire a common minus sign. Applying (3) for every closed point makes every Frobenius trivial; finite étale Chebotarev on the connected smooth curve $U$ gives (2).

## 3. The ramification test at each original marked point

Choose an integral local parameter $\tau$ at $O$ (for instance $-x/y$ near $O$) and regard its translated evaluations on a punctured neighborhood as in (1). The local character $\mathscr I_{A,m}$ is the inertia character at $O$ of the same construction using the germ
$$
                  \prod_u \tau\bigl(b_M(z)+[u]P_n\bigr)^{m(u)}.           \tag{5}
$$
The parameter itself is evaluated over $\mathcal O_L/\mathfrak m^M$ before the Lang character is applied. A germ-unit multiplying $\tau$ does not change its geometric inertia.

More explicitly, after base change to the unramified splitting field, put $T'=[\pi]^M T$, so $s_{T'}=s_T$. The two-dimensional regular local model at the reduction of $T'$ gives $G(T'+Z)=\tau(Z)^{s_T}V_{T'}(Z)$ where $V_{T'}$ and $V_{T'}^{-1}$ extend on an integral open neighborhood of the section at $O$. The equality of horizontal divisors near this section and the absence of vertical order give this factorization. We have excluded the fixed finite primes of vertical order and collisions. By (4), $b_M(z+\bar T)=b_M(z)+T'$ in the Greenberg group. Each $V_{T'}(b_M(z)+[u]P_n)$ consequently extends **as a morphism to $\mathcal U_M$ over an open neighborhood containing $O$**. Pullback of the finite étale Lang cover on this whole neighborhood remains finite étale over $O$, so has zero geometric inertia, even for its wild part. Applying this argument to the finite product and using multiplicativity of the Lang character proves that the inertia at $\bar T$ is the translate of $s_T\mathscr I_{A,m}$. It also proves parameter independence in (5). In particular (2) forces $\mathscr I_{A,m}=0$ since $s_T=\pm2$ is invertible mod $p^h$.

Conversely, zero universal inertia extends the character through all marks, giving an étale $\mathbf Z/p^h$ character of proper $E_k$. The supersingular geometric elliptic curve has $p$-rank zero, hence $H^1_{\rm et}(E_{\bar k},\mathbf Z/p)=0$; by induction the same holds with $\mathbf Z/p^h$. The extended character is therefore constant. Its value at the $k$-rational origin is (1) with $Z=O$, namely the R20 Hilbert coefficient of degree at most two for the two **untranslated** original classes, up to the invertible $|\Delta|^2$ and the indicated coordinate projection. That coefficient is always zero since R20 gives total order at least three for the pair of rank-two curves (also after exchanging their roles). Therefore the constant character is trivial. This proves the sufficiency assertion.

The construction permits arbitrary unramified degrees and keeps the complete original $A=R_d(P_n)$. After a hypothesis on one original usual group it imposes a condition at every point of the punctured special curve and at every local marked inertia group. The modulus, Hilbert character, Greenberg level and weights depend on $p$. Determining across primes that at least one of the original inertias is nonzero is not supplied by this geometric construction.

**References for the geometric tools.** A. Bertapelle and C. D. González-Avilés, *The Greenberg functor revisited*, v6, Corollaries 11.6–11.8 and 14.23 and Proposition 14.10 (smooth realization, faithfully flat reduction and connected kernels), https://arxiv.org/abs/1311.0051 . C. Cunningham and D. Roe, *From the function-sheaf dictionary to quasicharacters of $p$-adic tori*, J. Inst. Math. Jussieu, https://doi.org/10.1017/S1474748015000286 . The Lang Frobenius formula needed here was proved directly above for the finite torsor.