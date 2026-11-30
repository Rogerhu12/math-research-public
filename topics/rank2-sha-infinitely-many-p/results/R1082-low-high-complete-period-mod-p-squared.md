# The complete first toric coefficient as a quotient on a specified high-weight CM eigenline

**会话核验：2026-11-30。** 接续 [实际 cuspidal finite-log 首项](R1082-actual-cuspidal-first-carry-finite-logarithm.md)、[原整三壳投影](R1082-integral-old-new-projector-first-carry.md) 及 [−2/I 两个 class-one 完整测试](R1082-two-class-one-actual-split-nonsplit-packets.md)。本条在同一组真实有限对应上比较低/高周期到 mod p²；无穷非零仍须付在指定高线的这个确切比例上。

Work on the Hamilton definite quaternion algebra with the untwisted tame coefficient of the fixed conductor-32 curve $E_1$ and the two *complete* toric packets used in the original two-packet and three-shell comparison. Retain the actual determinant twist at $137d$, its translates, and every finite stabilizer. Write $I=\mathbf Q(i)$ and $L=\mathbf Q(\sqrt{-d})$. The packets have fixed scalar coefficient-$1$ periods $P_I(h)\in\mathcal O^\times$ and $P_L(h)=0$. These are the two inputs about the weight-two fixed source. Here $p>7$, $p=3\bmod8$, and $\mathcal O$ is the unramified integral coefficient ring at the physical study place (enlarge by fixed tame data if necessary). Write $m=p+1$. An assertion for another pair of packets, in particular the split $L_p$ variant, uses these same two scalar-period properties and its own correct tame tests.

### H1. The high-weight line and its normalization

On the free module of homogeneous polynomials of degree $m$ put
$$
 X(M)P=\left(\frac{\det M}{p}\right)(\det M)^{-m/2}
                              P((X,Y)M),\quad M\in\mathrm{GL}_2(\mathbf Z_p).
$$
The character here denotes the Legendre character of the reduction. Scalar matrices act trivially. Let $\mathscr A(X^\vee)$ be the same finite definite module as for the cuspidal coefficient $\mathcal T$, now with this integral dual polynomial lattice. In particular its good Hecke operators act by the same actual correspondences. The residual module $\bar X$ equals $\det^{-1}\operatorname{Sym}^{p+1}$. It contains the invariant $\theta=X^pY-XY^p$. Its Jordan--Hölder factors, each once, are
$$
  1,\qquad W=\det\operatorname{Sym}^{p-3},\qquad
  U=\det^{-1}\operatorname{Sym}^{2}.
$$
Indeed the quotient of $\bar X$ by $\det^{-1}\mathscr D\operatorname{Sym}^2$ is precisely the physical Reduzzi extension of $W$ by $1$, and $\mathscr D$ is injective in degree two. All three factors are self-dual in residual central weight zero. See Reduzzi, Propositions 3.14, 4.1 and Theorem 4.2, https://arxiv.org/pdf/0909.1359 . Evaluation of a dual vector on $\theta$ gives the actual surjection $\bar X^\vee\to1$.

The finite stabilizers have order invertible in $\mathcal O$, so the functor of algebraic modular forms at these fixed tame levels commutes with reduction and is exact on residual coefficients. Coefficient $1$ has rank one, and its actual system is that of $h$ for $E_1$. At its away-Hecke residual maximal ideal $\mathfrak m$, coefficient $W$ has no support by the preceding comparison. For $U$ apply the same definitive test to the genuine characteristic-zero polynomial coefficient $\det^{-1}\operatorname{Sym}^2$ on this fixed tame module. An eigenform in its reduction lifts to a characteristic-zero constituent. After removing its determinant twist the associated local crystalline weights are $\{0,3\}$ at the good place $p$. For semisimple irreducible residual local type, on the norm-one subgroup of niveau-two tame inertia the two characters are $u^3,u^{-3}$. For a reducible residual local type both diagonal characters are $1$ on that subgroup. The determinant twist is trivial there. This follows directly from Gee--Liu--Savitt, Definitions 4.1.3--4.1.4 and Theorem 4.1.6, https://arxiv.org/pdf/1309.0527 . Restricting to a generator of order $p+1$ separates both cases from the original pair $u,u^{-1}$. Thus $\mathscr A(X^\vee)_{\mathfrak m}$ is free of rank one. This proof uses the indicated *integral dual lattice*; there is no division by the possibly nonunit binomial entries of an invariant inner product.

In the normalization in which the coefficient-$1$ system has good trace $a_q(E_1)$, the rational eigenline in that lattice has good traces
$$
      \left(\frac q p\right)q^{-m/2}a_q\!\left(\theta(\psi_1^{p+2})\right),
           \qquad q\nmid2p .
$$
Here $\psi_1$ is the physical CM character of the conductor-32 curve. To check existence, use the unitary Jacquet--Langlands representation of the form of classical weight $m+2=p+3$, twisted by the quadratic Dirichlet character $\chi_{-p}$. Its local component at $p$ before the finite twist is spherical. Its spherical vector after twisting has precisely the finite factor $(\det/p)$ on the compact. The determinant power normalizes the coefficient to central weight zero; at a good prime it supplies $q^{-m/2}$ in the weight-two trace convention. Equivalently this is the ordinary weight-$m+2$ eigenvalue divided by $q^{m/2}$, before the finite twist. At $2$ use $1+i$ as the uniformizer of $I_2$. The finite quartic character on units is unchanged since $p+2=1\bmod4$. The ratio of the two unitary unramified factors on $1+i$ is $\zeta_8^{p+1}=-1$ (reversing the complex embedding or changing the fourth-root unit does not change this value). This is the pullback of the unramified quadratic character of $\mathbf Q_2^\times$ because the residue degree is one. The true $\chi_{-p}$ has value $(2/p)=-1$ at $2$, so the full fixed local quaternionic type is restored. At $\ell$ split in $I$ the eigenvalues of the untwisted weight-$m+2$ form are the two conjugates of $\alpha^{p+2}$, where $\alpha=\psi_1(\mathfrak l)$ and $N\alpha=\ell$. Reduction gives $\alpha^{p+2}\equiv\ell\alpha$, and $(\ell/p)\ell^{1-m/2}\equiv1$. At inert primes both traces vanish. This proves membership in the same $\mathfrak m$. Rank one identifies this specified CM form as the full line.

### H2. Lift both packets with the same auxiliary correspondence

Use the actual nonsplit $T$ frame with pair of lifted eigenpoints $s,\bar s$ and put
$$
 E_s=\frac{(X-\bar sY)^m-(X-sY)^m}{s-\bar s},\qquad
 L_s(P)=\frac{P(s,1)-P(\bar s,1)}{2(\bar s-s)},\qquad
 L_s^*=L_s/L_s(E_s).
$$
In any such integral frame $L_s(E_s)$ is a unit. Choose the actual lifted torus for this frame and its Teichmüller subgroup. The high coefficient $\mathfrak k(g_0)=L_s^*(X(g_0)E_s)$ is now defined for the *actual* integral quaternionic changes of marking $g_0$, including the stabilizer representatives. The integral scalar character in $X$ is exactly what changes an arbitrary determinant to the Teichmüller normalization in the finite-logarithm calculation. Its degree-$m$ scalar is
$$
 (\det g_0)^{-1}\langle\det g_0\rangle^{-(p-1)/2}
  =(\det g_0/p)(\det g_0)^{-m/2}.
$$
The finite-logarithm result gives termwise, before any periods,
$$
              K(\bar g_0)\equiv 3-2\mathfrak k(g_0)\pmod {p^2}.       \tag{H1}
$$
In fact its true divided cuspidal cocycle is $-2$ times the polynomial cocycle in the Reduzzi quotient. Evaluation against $L_s^*$ kills the discarded $\mathscr D\operatorname{Sym}^2$ modulo $p$. If using the inverse convention for the transition, transpose **both** scalar matrix coefficients; take the seed at the vertex to be $L_s^*$ in the dual polynomial module and the functional to be $E_s$ in the polynomial module. Its contribution is $L_s^*(X(g_0^{-1})E_s)$ rather than an unrecorded choice of self-dual lattice. $K(g)=K(g^{-1})$. Genuine transported torus marks are included by transporting the seed and test with their chosen lifts, equivalently putting the full transition into $g_0$. Both functions in (H1) reduce to $1$. When the left test comes from the split compact $D$ average, take the same finite Teichmüller average of the left high vector; the equality follows from (H1) for each member before averaging. If a torus-line scalar was previously fixed differently, first fix it by this average on both sides. Such a scalar is a unit on the cuspidal line.

As the original integral lift of $h(x)$ at a vertex used the normalized $\Gamma_x$-average of $h(x)\otimes v_T$, take the same average of $h(x)\otimes L_s^*$ for the high module. Both lifts reduce under their quotient maps to $h$. Write $\tilde h_\tau,\tilde h_X$ for them. Find **one and the same** auxiliary prime $\ell$ to apply $\mathcal R(T_\ell)=(T_\ell-2)(T_\ell-b)$ to these two modules. Namely choose a norm-one tame inertia generator $u$, $a=[u]+[u]^{-1}$, $b=[u]^3+[u]^{-3}$. All unwanted residual eigensystems in these two modules occur in $W$ or $U$, so their inertia traces are $2$ or $\bar b$. In the simultaneous finite images for the actual characteristic-zero eigensystems at precision $p^N$, a sufficiently large even $p$-power of this inertia element kills the pro-$p$ parts and preserves the indicated prime-to-$p$ eigenvalues. Its cyclotomic character is then $1$ modulo this precision. Take the corresponding good Chebotarev prime. Increase $N$ in advance by the indices comparing each integral lattice to its rational eigenspace lattices, as in the three-shell proof. On *both* modules $\mathcal R(T_\ell)$ now kills the entire complement modulo $p^2$ and acts on each original residual block through the same unit $\mathcal R(a)$ modulo $p^2$. No simultaneous congruence for infinitely many eigensystems has been used: the modules are finite dimensional at the chosen research prime. The fixed coefficient-$1$ system can be included throughout.

For $K=I,L$ put $A_K^\tau=P_K^\tau(\mathcal R(T_\ell)\tilde h_\tau)$ and $A_K^X=P_K^X(\mathcal R(T_\ell)\tilde h_X)$. The second symbol denotes the complete finite arithmetic period using the preceding polynomial local test, the original ideal representatives, the same tame factors, and the true lifts of all transitions. Expanding these actual correspondences gives the identical finite list of tame coefficients, prime-to-$p$ translations and rational-unit averages. Only the local scalar in (H1) has changed. Hence
$$
     A_K^\tau\equiv
            3\mathcal R(a_\ell(E_1))P_K(h)-2A_K^X\pmod {p^2}.       \tag{H2}
$$
This includes the central backtracking term of $T_\ell^2$, with its original multiplicity. Both $A_I$ are units, the two $A_I$ agree modulo $p$, and the two $A_L$ are in $p\mathcal O$. Projecting the two seeds onto their respective integral $\mathfrak m$-lines gives primitive generators, each scalar canceling in the corresponding $L/I$ ratio. We obtain
$$
          \frac{P_L^\tau}{P_I^\tau}
                \equiv -2\,\frac{P_L^X}{P_I^X}\pmod {p^2}.           \tag{H3}
$$
The right side uses the *actual* algebraic quaternionic eigenform cut out in H1. In particular the high ratio has valuation exactly one if and only if the original ratio has valuation exactly one. An unspecified nonzero test in the same archimedean representation need not satisfy this relation.

For the frames $I=\mathbf Q(i)$, $L=\mathbf Q(\sqrt{-2})$ split at $p$, take the right $L$-basis $(1,i)$ of the Hamilton algebra. In the corresponding integral local coordinates $s=i$, $L_i(E_i)=2^{p-1}$. In a $D$-eigenbasis the split diagonal average leaves exactly the two monomials with exponent of $X$ equal to $1,p$: its character on $X^jY^{m-j}$ is $a^{j-1}b^{m-j-1}$ on Teichmüller diagonals $\operatorname{diag}(a,b)$. Thus the two left tests are explicitly
$$
 E_i=\frac{(X+iY)^m-(X-iY)^m}{2i},\qquad
 e_D E_i=m(X^pY-XY^p).
$$
These are integral equalities in the actual polynomial representation. Both sides of (H3) retain the original $2$- and $137$-tests appropriate to these distinct local embeddings. Replacing either endpoint by an independently normalized infinite-type toric test requires its own global character weights and period comparison. Untwisting the finite $\chi_{-p}$ changes all toric characters by $\chi_{-p}\circ N$ and right-translate factors by $\chi_{-p}\circ\operatorname{nrd}$. Formula (H3) itself uses no comparison of separately normalized Petersson periods. Whether the right side is nonzero after division by $p$ for infinitely many study primes remains open.
