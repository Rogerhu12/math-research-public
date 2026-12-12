# The class-number cost of a single mixed period after restriction of scalars

Let $K$ be an imaginary quadratic field of absolute discriminant $D$, class number $h$ and ring of integers $O$. Fix an elliptic curve $C/\overline{\mathbf Q}$ of invariant $j(O)$, embedded at the principal lattice. Write $m_K(B)=\dim_K\operatorname{Hom}^0(C,B_{\overline{\mathbf Q}})$, the multiplicity of this CM elliptic isogeny class in an abelian variety $B$.

**Proposition (proved).** For any abelian variety $B/F$ over a number field with $m=m_K(B)\ge1$ one has
$$
                        [FK:K]\,m^2\ge h.                                      \tag{1}
$$
For $m=1$ one has the exact inclusion $H_K\subset FK$ of the Hilbert class field. These statements do not require the other isogeny factors, an integral CM action, or a polarization to descend to $F$.

**Application to the mixed-period bound (proved).** Take an arbitrary abelian variety $S$ geometrically isogenous to $B_0\times C^m$, where $m_K(B_0)=0$. Fix a complex embedding and a period $\omega$ of $S$ whose projection to the $C^m$ factor under the isogeny is nonzero. Let $S_\omega$ be the smallest abelian subvariety with $\omega\in\operatorname{Lie}(S_\omega)$. Then
$$
                        m_K(S_\omega)=1.                            \tag{2}
$$
Consequently every number field $F$ over which $S_\omega$ has a model satisfies $[F:\mathbf Q]\ge h$. This includes a period in a graph quotient using a Weil restriction, its isogeny factors, or any collection of conjugate CM elliptic curves, with arbitrary non-CM multiplicities. Increasing the ambient dimension cannot remove the degree factor $h$ in the single-period theorem applied to this mixed subvariety. This is an obstruction to that method. It leaves open estimates using many periods or a different height inequality.

## 1. An ideal-class action on a multiplicity lattice

We use the main theorem of complex multiplication in the same form as the mixed-period comparison [R2065](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md), see A. Sutherland, [*18.783 Elliptic Curves*, Lecture 21 (2025)](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/resources/mit18_783_f25_lec21_pdf/). Identify $C(\mathbf C)=\mathbf C/O$, choosing the action of $K$ on tangent space to match the fixed embedding. Let $M=\operatorname{Hom}(C,B_{\overline{\mathbf Q}})$ be the projective rank-$m$ module over $O$ by precomposition and $V=M\otimes_O K$. For $\sigma\in G_{FK}$, the curve $C^\sigma$ can be identified with $\mathbf C/\mathfrak a^{-1}$ for an integral ideal $\mathfrak a$, with CM action of the same type. The classes so obtained form the image $U$ of $G_{FK}$ in $\operatorname{Gal}(H_K/K)\simeq\operatorname{Cl}(K)$, up to inversion convention. In particular
$$
                           |U|\ge h/[FK:K].
$$
Choose the isogeny $u_\sigma:C\to C^\sigma$ given in these lattices by the identity on the tangent line. Define on $V$
$$
                X_\sigma(f)=f^\sigma\circ u_\sigma .
$$
This is an invertible $K$-linear transformation, with
$$
                         X_\sigma M=\mathfrak a M.                  \tag{3}
$$
Indeed, expressing a homomorphism from $C$ by its tangent vector $w$ gives the condition $Ow\subset\Lambda_B$ in the period lattice of $B$. The condition from $C^\sigma$ is $\mathfrak a^{-1}w\subset\Lambda_B$, equivalent to $\mathfrak a^{-1}w\subset M$ since this is an $O$-stable set. Here we use the standard algebraicity of holomorphic homomorphisms of complex abelian varieties and invariance of the Hom group under extension of algebraically closed fields. It follows that the vectors from $C^\sigma$ form $\mathfrak a M$. The operation $f\mapsto f^\sigma$ reaches every such homomorphism because $B$ is defined over $F$.

The projective image of the $X_\sigma$ is finite. For example choose one finite normal extension of $FK$ defining $C$, the action of $O$ and a lattice basis over $\mathbf Z$ of the group $M$. There are only finitely many possibilities for the resulting conjugate maps, and any two isogenies between the two fixed CM elliptic curves differ up to quasi-isogeny by a $K^\times$ scalar. Composition also agrees projectively, since the isogenies $u_{\sigma\tau}$ and $u_\tau^\sigma u_\sigma$ differ by such a scalar. Thus each $X_\sigma$ has finite order modulo $K^\times$. Already by taking the top exterior power in (3), $[\mathfrak a]^m=1$. In particular if $m=1$ all $\sigma\in G_{FK}$ have trivial class, so $H_K\subset FK$.

## 2. A quantitative bound for arbitrary multiplicity

Write $\mathcal G\subset\operatorname{PGL}_K(V)$ for this finite group. There is a surjective homomorphism $\nu:\mathcal G\to U$, sending the class of $X$ to the class of the ideal $\mathfrak b$ for which $XM=\mathfrak b M$. Indeed localizing at each prime shows that this fractional ideal is determined by the matrix. Rescaling the representative multiplies it by a principal ideal, and $K$-linearity gives multiplicativity. If the projective order of $X$ is $n$, then $X^n=zI$ with $z\in K^\times$ and $(z)=\mathfrak b^n$. Suppose $\operatorname{tr} X\ne0$. All eigenvalues of $X$ have the form $\alpha\zeta_i$ with $\alpha^n=z$ and $\zeta_i$ roots of unity. Consequently
$$
         \alpha=\frac{\operatorname{tr}X}{\sum_i\zeta_i}
                          \in\mathbf Q^{\rm ab}.
$$
If $O^\times=\{\pm1\}$, then $\alpha^2\in K^\times\mu_\infty$. Here are details of the radical calculation. In the abelian group $\operatorname{Gal}(\mathbf Q^{\rm ab}/K)$ write $r_g=g\alpha/\alpha\in\mu_n$ and let $a_g$ be the action on $\mu_n$. Commutativity gives $r_g^{a_f-1}=r_f^{a_g-1}$. The greatest common divisor of $n$ and all $a_f-1$ divides two, since the fixed roots of unity are in $K$. A finite Bézout combination gives $r_g^2=\zeta^{a_g-1}$ for one $\zeta\in\mu_n$ and every $g$. Thus $\alpha^2/\zeta\in K^\times$. Its ideal is $\mathfrak b^2$, by taking $n$th powers. For the two fields with extra units the class group is trivial anyway.

Thus a nonzero trace requires $\nu(X)\in U[2]$. We show how to avoid losing the order of this possibly large group in the dimension bound.

Let $\mathcal P$ be a Sylow two-subgroup of $\mathcal G$. Its image is the entire two-primary part $U_2$ of $U$, since its index in $U$ divides the odd index of $\mathcal P$ in $\mathcal G$. When $[X]\in\mathcal P$ and the trace is nonzero, $n$ is a power of two and
$$
          s=\sum_i\zeta_i\in\mathbf Q(\mu_n)^\times,\qquad
                 s^n=(\operatorname{tr} X)^n/z\in K^\times.
$$
We may suppose $K$ has an odd ramified prime, since otherwise $K$ is $\mathbf Q(i)$ or $\mathbf Q(\sqrt{-2})$ and $h=1$. Hence $K\cap\mathbf Q(\mu_n)=\mathbf Q$. In particular $s^n$ is rational. At each odd rational prime its valuation is a multiple of $n$, by unramifiedness in the cyclotomic field. In $K$ the ideal
$$
              (\operatorname{tr}X)\mathfrak b^{-1}
$$
has $n$th power $(s^n)$. Removing an ideal generated by a rational number consequently leaves a product over $2$, with equal exponents at conjugate primes if $2$ splits. It is principal unless $2$ ramifies, and in that case its class is in the group generated by the unique prime above $2$, of order dividing two. Denote the intersection of $U_2$ with this latter subgroup by $L$, using $L=1$ for unramified $2$.

Write $U=U_{\rm odd}\times U_2$. Choose lifts $X_a$ of $a\in U_{\rm odd}$ in the matrix group above $\mathcal G$, and lifts $Y_b$ of $b\in U_2$ above $\mathcal P$. Consider the $|U|$ matrices $Z_{a,b}=X_aY_b$, and their trace matrix
$$
          \left(\operatorname{tr}(Z_{a,b} Z_{a',b'}^{-1})\right)_{(a,b),(a',b')}.
$$
Its rank is at most $m^2$ by the trace pairing on the matrix algebra. If $a\ne a'$ the entry vanishes by the first trace restriction. For $a=a'$ it is $\operatorname{tr}(Y_bY_{b'}^{-1})$, hence vanishes unless $b/b'\in L$. The resulting blocks have size one or two and diagonal $m$. In a block of size two, put $Y=Y_bY_{b'}^{-1}$. It is nonscalar since $b\ne b'$ and has finite projective order. Its eigenvalues are a common scalar times roots of unity, not all equal, since $Y$ is semisimple. Therefore
$$
             \operatorname{tr}(Y)\operatorname{tr}(Y^{-1})
                      =\left|\sum_i\zeta_i(Y)\right|^2<m^2 .
$$
Every block is invertible. This proves $|U|\le m^2$ and hence (1). In addition, the determinant calculation of §1 gives the exponent restriction $\exp(U)\mid m$ independently of (1).

## 3. The single period

Transport $\omega$ by a geometric isogeny to $B_0\times C^m$. Its projection to the CM part is a nonzero vector $v\in O^m$ in the principal lattice coordinates. The homomorphism $C\to C^m$ with column $v$ has elliptic image $C_v$ whose tangent space contains $v$. The identity component of the inverse image of $B_0\times C_v$ therefore has Lie algebra containing $\omega$. The minimal subvariety lies in this component, so has CM multiplicity at most one. Its projection to $C_v$ is nonzero since the period projects to $v$, proving (2). This is invariant under any choice of the isogeny and any rational rescaling of the period.

In the specific graph construction of R2065 the high degree of the polarization induced on such an elliptic line is also not a free gain. On an elliptic factor of reduced period parameter $\tau$ with $y=\Im\tau$, a polarization of degree $n$ gives squared length $n|a+b\tau|^2/y$ to the period with coordinates $(a,b)$. At fixed unpolarized periods in a product of two nonisogenous elliptic factors, write $c_1,c_2$ for their principal squared lengths. Then
$$
             \frac{\sqrt{n_1 n_2}}{n_1 c_1+n_2 c_2}
                         \le \frac1{2\sqrt{c_1c_2}} .
$$
If one pulls this product polarization back by the complementary isogeny of the graph, its degree factor is independent of the $n_i$, and the same optimization applies to the transported periods. Every elliptic curve with CM by $O$ has $y\le\sqrt D/2$, already attained by the principal class in R2065. This last comparison uses maximal-order elliptic lines, as arise in the product of maximal-order curves with scalar $O$-action, and does not assert the same bound on $y$ for nonmaximal orders.
