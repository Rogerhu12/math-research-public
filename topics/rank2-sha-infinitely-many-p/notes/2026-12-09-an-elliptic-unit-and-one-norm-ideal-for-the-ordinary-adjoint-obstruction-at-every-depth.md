# A norm of an ideal and the adjoint obstruction on the ordinary division fields

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $R=(-6,3)$. Let $p$ be a sufficiently large prime splitting completely in $K(E[2])$. Choose $\mathfrak p\mid p$ in $K$ and a generator $\pi$ of $\mathfrak p$. Put $N=p^n$, $D_n=\mathbf Z/N$, $T=T_{\mathfrak p}E=\mathbf Z_p(\alpha)$, and fix a basis. Use a compatible generator of $E[\pi^n]$ and compatible division points of $R$. For the Kummer cocycle use the convention $r_n(g)=gR_n-R_n$, identifying the kernels compatibly with $T/NT$. Equivalently use $[p^n]$ on the $\mathfrak p$-primary component, with the unit $\bar\pi^n$ accounted for in the basis. Write
$$
 V_n=K(E[\pi^n]),\qquad X_n=V_n(R_n),\qquad Y_n=K(R_n).
$$
The Galois groups of $V_n/K$ and $X_n/V_n$ are $D_n^\times$ and $D_n$, respectively. We identify the latter group by $r_n$ and denote by $\sigma_n$ its element of coordinate one. Write $\Sigma$ for the places above $2,3,5,p$ and infinity. The local conditions, the full affine images and the adjoint duality used here are those of [the ordinary fixed-point construction](2026-12-09-the-strict-adjoint-image-on-the-one-sided-ordinary-division-tower.md).

Set $Z_n=D_n(\alpha^2)$, $Z_n'=\mu_N\otimes D_n(\alpha^{-2})$. The marked extension of $T/NT$ by $Z_n$ has connecting map
$$
 \partial_{R,n}:H_c^1(K,T/NT)\longrightarrow H_c^2(K,Z_n),
 \qquad y\longmapsto r_n\cup y .
$$
Cohomology over a number field uses $\Sigma$ and its inverse images. There is a choice of genuine Robert units $u_n\in\mathcal O_{V_n}^{\times}$ with $N_{V_{n+1}/V_n}u_{n+1}=u_n$ having the following property at every $n$. Solve the two norm equations
$$
 N_{X_n/V_n}\gamma_n=u_n,\qquad
 (\gamma_n)=\mathfrak B_n^{\,1-\sigma_n},\qquad
 \mathfrak d_{R,n}=N_{X_n/V_n}\mathfrak B_n .                         \tag{1}
$$
The first is a norm of an element and the second is an equality of fractional ideals. The class of $\mathfrak d_{R,n}$ modulo $N$ in the $\Sigma$-ideal class group is independent of the solutions. At every level and for every strict class $y$ one has
$$
 \partial_{R,n}(y)=0
 \quad\Longleftrightarrow\quad
 (\operatorname{res}_{V_n}y)(\operatorname{Art}_{V_n}\mathfrak d_{R,n})=0
       \quad\text{in }D_n .                                             \tag{2}
$$
On the right use the everywhere unramified character determined by $y$ on the actual linear division field. It is trivial on the decomposition groups over the finite places of $\Sigma$. The two sides, identified by a primitive dual basis as below, agree up to the common cup and Artin sign. Thus their valuations truncated at $n$ also agree. In particular (2) retains all $n$ digits even though $[V_n:K]=(p-1)p^{n-1}$.

## The dual generator from elliptic units

Write $\Delta=\operatorname{Gal}(V_1/K)$, $\omega:\Delta\to\mathbf Z_p^\times$ for the Teichmüller lift of $\alpha_1$. The earlier Diamond–Flach–Guo calculation gives
$$
 H^1(K,Z'_n)\simeq D_n,\quad H^2_c(K,Z_n)\simeq D_n,\quad
 (\mathbf Z_p\otimes{\rm Cl}(V_1))^{\omega^2}=0 .                      \tag{3}
$$
For the last statement any unramified $\alpha_1^2$-equivariant character modulo $p$ descends since $|\Delta|=p-1$. At $\mathfrak p$ the full inertia acts nontrivially and at $\bar{\mathfrak p}$ the unramified Frobenius acts with square different from one. At the old places the nontrivial cubic inertia persists on the square. Thus the descended character lies in the zero strict adjoint group. The vanishing lifts to the whole tame integral component of the finite class group. The exceptional congruences at the conjugate ordinary prime were excluded in the ordinary fixed-point construction using the full rational two-torsion in reduction and the Hasse bound.

Dirichlet's unit theorem gives rank one for $(\mathbf Z_p\otimes \mathcal O_{V_1}^\times)^{\omega^2}$. Indeed $V_1/K$ is abelian of degree $p-1$ over an imaginary quadratic field and its archimedean permutation representation is regular. The field $V_1$ is unramified at $\bar{\mathfrak p}$ and contains no $\mu_p$. The Gras theorem of Rubin for $p\nmid w_K[V_1:K]$ identifies the index of elliptic units in this integral component with the order of the corresponding class group. By (3) it is one. Here the theorem is used at the tame layer. Oukhaba–Viguié recall Rubin's range in their introduction and give the explicit Robert generators, the distribution relation at a repeated prime and the comparison of definitions in §4. [Oukhaba–Viguié, pp. 148–149, 155, Remark 4.3](https://arxiv.org/abs/1102.0903)

Choose one generator whose $\omega^2$ component is nonzero modulo $p$. Explicitly it can be taken as the norm of $\Psi(1;\mathfrak m,\mathfrak g^{-1}\mathfrak m)$ from $H_{\mathfrak m}=K(\mathfrak m)$ to $W_1=H_{\mathfrak m}\cap V_1$, included in $V_1$. A Galois translate or a difference of translates used in a generating set can only be nonzero on this component if the generator itself has nonzero projection. Roots of unity contribute zero. For a contributing generator the character $\omega^2$ factors through $W_1/K$, so $\mathfrak m$ is divisible by $\mathfrak p$ and by an old prime because this character has nontrivial inertia at both. These Robert values are therefore actual units. Choose $\mathfrak g$ prime to $6\mathfrak m$ as in that construction. The choice of the generator and smoothing may depend on $p$.

For $n\ge1$ replace $\mathfrak m$ by $\mathfrak m\mathfrak p^{n-1}$ and use the same $\mathfrak g$. Norm the resulting Robert value to $W_n=V_n\cap H_{\mathfrak m\mathfrak p^{n-1}}$ and include it in $V_n$ to define $u_n$. Here $V_n=V_1 L_{n-1}$, where $L_{n-1}/K$ is its unique subextension of degree $p^{n-1}$. It is inside the ray class field of modulus $\mathfrak p^n$ by the one-sided local CM character: its conductor divides $\mathfrak p^n$, the old inertia has order prime to $p$, and at $\bar{\mathfrak p}$ it is unramified. The prime-to-$p$ part of $H_{\mathfrak m\mathfrak p^{n-1}}$ is already in $H_{\mathfrak m}$. Hence $W_n=W_1L_{n-1}$, $V_n=V_1 W_n$, and $N_{V_n/V_1}$ on $W_n$ is $N_{W_n/W_1}$. The same holds for each consecutive pair. Since $\mathfrak p$ already divides every modulus, the distribution formula gives exactly $N_{V_{n+1}/V_n}u_{n+1}=u_n$. The roots of unity congruent to $1$ modulo any of the moduli are trivial since $p>3$. This accounts for the integer $r_{\mathfrak m}/r_{\mathfrak m\mathfrak p}$ in that formula.

The character $\alpha_n$ is trivial on $G_{V_n}$. With the chosen basis put
$$
 \eta_n=\operatorname{cor}_{V_n/K}
             \big(\kappa_N(u_n)\otimes 1_{\alpha_n^{-2}}\big)
             \quad\text{in }H^1(K,Z'_n).                                \tag{4}
$$
On reducing modulo $p$, transitivity of corestriction and the actual norm of the units give $\eta_1$. Restriction of $\eta_1$ to $V_1$ is the weighted trace $\sum_{g\in\Delta}\alpha_1(g)^{-2}\kappa_p(gu_1)$. It is nonzero by the choice of $u_1$, since the tame order is a unit. Thus $\eta_n$ generates (3) at every $n$. This computation first transfers the unweighted unit from $V_n$ and uses the degree-$p^{n-1}$ norm just once.

## The norm ideal with cyclotomic coefficients

The extension $X_n/V_n$ is cyclic and can ramify only over the unique prime of $V_n$ above $\mathfrak p$. At every other good place of residue characteristic different from $p$ the division morphism is étale. At $\bar{\mathfrak p}$ its kernel is étale on the good model. At an old place the potentially good inertia is killed over $V_n$: its CM scalar is of finite order prime to $p$ and detected on $E[\pi]$. Good reduction there gives the same unramified conclusion. Over $\mathfrak p$ the Lubin–Tate inertia already fills $\operatorname{Gal}(V_n/K)$. All $V_n$-units are local norms away from this single possible place. Global reciprocity then gives the local norm at the last place, and the Hasse norm theorem gives the first solution in (1). Since $N(\gamma_n)=u_n$ is a unit, the ideal of $\gamma_n$ has exponent sum zero on each orbit of primes of $X_n$. This gives the second solution in (1) by summing integer differences around each cycle.

For precision we prove the norm-ideal cup formula directly for the coefficient pair $D_n,\mu_N$; the proof works without adjoining $\mu_N$. Write $V=V_n$, $X=X_n$, $\sigma=\sigma_n$, $u=u_n$, $\gamma=\gamma_n$, $\mathfrak B=\mathfrak B_n$, and let $\chi:G_V\to D_n$ correspond to $X/V$ with $\chi(\sigma)=1$. In $H^2(G_{V,\Sigma},\mu_N)$ the cup satisfies
$$
               \chi\cup\kappa_N(u)=[N_{X/V}\mathfrak B]                 \tag{5}
$$
using the Kummer inclusion of $\operatorname{Pic}(\mathcal O_{V,\Sigma})/N$. This is the unit case of the ideal formula in McCallum–Sharifi with the cyclic character kept constant and the other input cyclotomic. [McCallum–Sharifi, Theorem 2.4 and §6](https://www.math.ucla.edu/~sharifi/pairing.pdf)

To check the coefficient and sign, take $w^N=u$ and write $i$ for the representative in $[0,N-1]$ of $\chi(g)$. Put $B_i=\prod_{0\le j<i}\sigma^j\gamma$, $B_0=1$, and $\theta=\prod_{j=0}^{N-1}(\sigma^j\gamma)^j$. One has $\sigma\theta/\theta=\gamma^N/u$ and
$$
                 (\theta)=(N_{X/V}\mathfrak B)\mathcal O_X\,
                                  \mathfrak B^{-N}.
$$
With the inhomogeneous cochain differential, the differential of $g\mapsto w^i/B_i$ is $\kappa_N(u)\cup\chi$: the two carries both equal a power of $u$ and cancel. Work in the maximal extension unramified outside $\Sigma$, using fractional ideals away from $\Sigma$. Choose a generator $a$ of the extended $\mathfrak B$, which exists by the principal ideal theorem after an unramified extension of $X$. The cochain $b(g)=(w^i/B_i)/(ga/a)$ consists of $\Sigma$-units, and
$$
                    b(g)^N=g v/v,\qquad v=(\theta a^N)^{-1}.
$$
The ideal of $v$ is the extension of $(N_{X/V}\mathfrak B)^{-1}$. Under the Kummer boundary for $\Sigma$-units the cocycle $g v/v$ therefore gives the negative of the displayed class on the right of (5). The boundary is also the differential of $b$, giving $\kappa_N(u)\cup\chi$. Graded commutativity gives the sign in (5). This proves independence in the $\Sigma$-ideal class group as well. Reduction to ordinary ideal classes in the tame $\omega$ component loses nothing: each removed prime has decomposition group on which $\omega$ is nontrivial, by the ordinary and old local conditions above.

Pair $\partial_{R,n}(y)$ with the generator $\eta_n$ of the perfect compact-support dual. The projection formula for (4) gives the invariant over $V_n$ of $\operatorname{res}r_n\cup\operatorname{res}y\cup\kappa_N(u_n)$ after cancelling the coefficient bases. Interchange the two characters of degree one and use (5). Global ideal-class duality now evaluates the unramified character $\operatorname{res}y$ on $\mathfrak d_{R,n}$; the overall sign depends only on the Artin and compact-pairing conventions. There is no multiplicative field degree in this projection formula. This proves (2). For several fixed rational points the cup class in (5) is additive in the point with the same $u_n$, because the Kummer character is additive. In particular the construction evaluates linear combinations of the two original points with their original coefficients.

## The first augmentation quotient at the tame level

Let $n=1$, $V=V_1$, $X=X_1$, $S=\langle\sigma\rangle$, $A_L=\mathrm{Cl}(L)[p^\infty]$, and $I=(\sigma-1)$. Set $B=N_{X/V}A_X\subset A_V$. The tame complement $\Delta$ acts on each group, with the canonical action on $I/I^2$ given by $\omega$ modulo $p$. Then there is an isomorphism of $\mathbf F_p$-spaces
$$
        (IA_X/I^2A_X)^{\omega^2}
                 \simeq (B/p A_V)^{\omega}/
                         \langle e_{\omega}[\mathfrak d_{R,1}]\rangle .
                                                                          \tag{6}
$$
The line in the denominator may be zero. Here the bracket is evaluated in $B/pA_V$ by taking the $p$-primary component. The choice of $\sigma$ identifies the one-dimensional character accounting for the shift.

Indeed the ambiguous class number formula and the fact that all units are norms give $|A_X^S|=|A_V|\,e(X_{\mathfrak P}/V_{\mathfrak p})/p$. Global class field theory gives $[A_V:B]=[X\cap H_V:V]=p/e(X_{\mathfrak P}/V_{\mathfrak p})$, where $H_V$ is the Hilbert class field; this uses the single possible ramified prime and allows it to be unramified. Since a finite cyclic module has equally many invariants and coinvariants, $N:A_X/IA_X\longrightarrow B$ is an isomorphism. Multiplication by $\sigma-1$ identifies $A_X/(IA_X+A_X^S)$ with $IA_X/I^2A_X$. Modulo $I^2$, changing $\sigma$ to $\sigma^d$ multiplies this map by $d$. This quotient is killed by $p$.

It remains to compute $N A_X^S$ in the $\omega$ component. Strongly ambiguous ideals are generated by extended ideals and the products of the primes over a ramified prime. The latter product over the sole possible ramified prime is $\Delta$-invariant. Thus their norms contribute exactly $(p A_V)^\omega$. For a general ambiguous ideal class, write $(1-\sigma)\mathfrak B=(\gamma)$ in additive ideal notation. The map to $u=N\gamma$ gives the quotient of ambiguous by strongly ambiguous classes as $\mathcal O_V^\times/N\mathcal O_X^\times$. It is surjective by the global norm and ideal arguments above; its kernel is exactly the strongly ambiguous subgroup by Hilbert 90. Under $g\in\Delta$, the exponent $1-\sigma$ acquires the unit factor $\alpha_1(g)^{-1}$ when moved past $g$. Thus the $\omega$ component on ideals maps to the $\omega^2$ component of units. Explicitly the unit attached to $g\mathfrak B$ is $g(u)^{\alpha_1(g)^{-1}}$ in the exponent-$p$ quotient. The $\omega^2$ part of $\mathcal O_V^\times/p$ is generated by $e_{\omega^2}u_1$. Its corresponding ambiguous ideal has norm $e_\omega[\mathfrak d_{R,1}]$ modulo the strongly ambiguous norms. This proves (6).

The formula removes the affine class group from the first graded piece in this character and identifies the finite-depth obstruction against a primitive dual basis. Bounding the remaining $\omega$-component or controlling these norm ideals as the study prime varies still requires an arithmetic input. Neither (2) nor (6) gives such a bound for infinitely many primes.
