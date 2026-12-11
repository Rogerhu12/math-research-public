# The conductor-p CM value is always a double norm for p three mod four

**Proved.** Let $E/\mathbf Q$ be non-CM with an actual exceptional prime $p\equiv3\bmod4$. Let $K$ be its Cartan quadratic field and let $F$ be any imaginary quadratic field in which $p$ splits, of fundamental discriminant $D$. Put
$$
  J=j(E)=A/B,\quad h=h(p^2D),\quad
  M=B^h H_{p^2D}(J),\quad
  K_E=\mathbf Q(\sqrt{-pD_K}),\quad K_F=\mathbf Q(\sqrt{-pD}),
$$
where $D_K$ is the fundamental discriminant of $K$. Then
$$
        M\in N_{K_E/\mathbf Q}(K_E^\times)
                  \ \cap\ N_{K_F/\mathbf Q}(K_F^\times),             \tag{1}
$$
and hence also
$$
                         M\in N_{KF^+/\mathbf Q}((KF^+)^\times),
                  \qquad KF^+=\mathbf Q(\sqrt{D_KD}).               \tag{2}
$$
Square classes equal to one are interpreted as the split quadratic algebra, with surjective norm. These are full global norm statements, including all bad primes, two, $p$, infinity and collisions of CM roots on reduction. Thus on this entire branch the proposed local obstruction from [the ramified CM parity condition](R2119-ramified-cm-torsion-gives-exact-parity-and-the-1728-square-is-forced.md) vanishes everywhere.

## 1. A quadratic field in every actual line field

For a line $L\subset E[p]$ let $F_L$ be its field of definition. On the absolute stabilizer of $L$, an element of the nonsplit Cartan must be scalar. An element outside that Cartan has trace zero, and if it stabilizes the line its eigenvalues are $a,-a$ in $\mathbf F_p^\times$. Therefore on this stabilizer
$$
       \left(\frac{\det\bar\rho_{E,p}(\sigma)}p\right)=\chi_K(\sigma).
$$
Indeed the determinant in the scalar case is a square, and in the other case it is $-a^2$, a nonsquare for $p\equiv3\bmod4$. By the Weil pairing the character on the left is $\chi_{-p}$. It follows that $K_E\subset F_L$.

Write $j_L=j(E/L)\in F_L$. The modular polynomial therefore has a norm factorization
$$
                         \Phi_p(J,Y)=N_{K_E/\mathbf Q}(U(Y))
                   \quad\text{for some }U(Y)\in K_E[Y].             \tag{3}
$$
For clarity, choose one representative in each Galois orbit of lines and take the product of $N_{F_L/K_E}(Y-j_L)$. Norms to $\mathbf Q$ give the product indexed by all lines. This argument keeps the line as its index, regardless of possible coincidences of invariants. If $K_E$ is split the asserted norm condition is vacuous.

Form the rational resultant
$$
                   R=\operatorname{Res}_Y(H_D(Y),\Phi_p(J,Y)).
$$
Norm and resultant with a rational monic polynomial commute, so (3) makes $R$ a global $K_E$-norm. It is nonzero since a non-CM curve is not isogenous to a CM curve.

## 2. A quadratic field in every conductor-p CM root field

Let $j_\alpha$ be a root of $H_{p^2D}$ and take a model of this invariant over $k_\alpha=\mathbf Q(j_\alpha)$. Its endomorphism ring over the algebraic closure is $\mathcal O=\mathbf Z+p\mathcal O_F$. Write $\mathcal O_F=\mathbf Z[\omega]$ and $\theta=p\omega$. The action of $\mathcal O/p\mathcal O$ on $p$-torsion is faithful, since an endomorphism killing that torsion is divisible by $p$ in the full geometric endomorphism ring. The class $n$ of $\theta$ is nonzero nilpotent of rank one. Indeed its trace and norm are divisible by $p$, and $\theta\notin p\mathcal O$.

For $\sigma\in G_{k_\alpha}$ its action on CM endomorphisms is conjugation by $\chi_F(\sigma)$, as seen from the injective action on invariant differentials in characteristic zero. Since $\bar\theta=p\operatorname{Tr}(\omega)-\theta$, one has
$$
                  \rho(\sigma)n\rho(\sigma)^{-1}
                                         =\chi_F(\sigma)n.
$$
Choose a basis in which $n=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$. Its kernel line is stable, so $\rho(\sigma)=\left(\begin{smallmatrix}a&b\\0&d\end{smallmatrix}\right)$ and $a/d=\chi_F(\sigma)$. Hence $\det\rho(\sigma)=\chi_F(\sigma)d^2$. Taking the quadratic determinant character and using $p\equiv3\bmod4$ gives $\chi_{-p}=\chi_F$ on $G_{k_\alpha}$. Thus
$$
                                K_F\subset k_\alpha .
$$
The class polynomial is a norm polynomial from $K_F$, by taking norms from its root fields just as in (3). In particular $H_{p^2D}(J)$ is a global $K_F$-norm.

## 3. The horizontal CM factors

Let $u=[\mathcal O_F^\times:\mathcal O^\times]$. Since $F\ne\mathbf Q(i)$ here, $u=1$ or $3$, in particular odd. The cyclic lattice calculation of CM isogenies gives
$$
                         R=H_D(J)^2 H_{p^2D}(J)^u .                 \tag{4}
$$
There are two horizontal $p$-subgroups on each maximal-order CM curve, permuting the maximal-order ideal classes. The remaining subgroups descend to conductor $p$. Quotients by the unit action identify exactly $u$ of these subgroups, giving the exponent $u$ in (4). This is also the class number formula $h=h(D)(p-1)/u$, showing that $h$ is even.

Every rational square is a quadratic norm. Since $R$ is a $K_E$-norm and $u$ is odd, (4) implies that $H_{p^2D}(J)$ is a $K_E$-norm. Multiplication by the rational square $B^h$ proves (1). Finally for every place $v$ the Hilbert symbol is multiplicative in the second variable, so
$$
              (M,D_KD)_v=(M,-pD_K)_v(M,-pD)_v=1.
$$
The local-to-global theorem for the quadratic norm conic (Hasse–Minkowski) proves (2). This also handles $K=F$ by the split convention.

All arguments use the actual Galois representation or the CM endomorphism action. There is no choice of a favorable residue prime in (1), and no unexamined finite-place sign remains.
