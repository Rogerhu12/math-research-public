# R1202 — Two harmonic theta coefficients for the actual first wild digit

Use [R1198](R1198-the-fixed-unitary-tree-values-of-the-two-original-measures.md) and the full original packet in [R1201](R1201-the-actual-e289-jacquet-langlands-tree-and-antisymmetric-slopes.md). This is an intermediate identity, with no infinite nonvanishing assertion.

Let $S=H_{1,17}$ and $H=H_{3,17}$ and let $Z_g$ be their rational centered trace, with $g=1+p$ and $\delta=\sqrt{-3}$. We use the finite unitary tree and its actual weight-zero quaternion function $F_B$. Thus for a good split $p$,
$$
 \delta Z_g=\sum_{t\in(\mathbf Z/p^2)^\times}[j_g(t)]_{\rm c}\,F_B(h_{p,2,t}).
 \tag{1}
$$
Indeed the tree formula has factor $\epsilon$ on the right multiplying $W_2$, and $F_B(h_{p,2,t})=\rho_p^2 W_2(t)=\epsilon W_2(t)$. This cancellation retains the phase of the two holomorphic sources.

Put $K=\mathbf Q(\delta)$ and $\mathcal O=\mathcal O_K+J\mathcal O_K$, $J^2=-1$, $Ja=\bar aJ$. Write $q=u+Jv$ and $n(q)=N(u)+N(v)$. There are an integer $M$ and a function $f:(\mathcal O/M)^\times\to K$, both fixed independently of $p$, such that the following holds at every sufficiently large good split $p$. Extend $f$ by zero to nonunits. Let $\pi=\psi_{17}(\mathfrak p)$, with $v_{\mathfrak p}(\pi)=1$, and $d=p-1$. Set
$$
 P_p(u,v)=\frac{u^{2d}v^d-u^d v^{2d}}{p}.
$$
Then
$$
 \begin{split}
 -12\delta Z_g\equiv {}&
 \sum_{n(q)=p^2} f(q\bmod M)\,P_p(u,v)\\
 &+\sum_{n(q)=p} f(q\pi\bmod M)\,P_p(-\bar v,\bar u)
 \pmod{\mathfrak p}.                                               \tag{2}
 \end{split}
$$
Here $q\pi$ is right multiplication by the actual generator. The second line includes the vertices whose first matrix column is zero modulo $\mathfrak p$. In particular the whole-bad hypothesis forces the sum of these two coefficients to vanish modulo $\mathfrak p$.

## The order and the tame weight

The reduced trace form on $1,\omega,J,J\omega$ has absolute determinant $9$, where $\omega^2+\omega+1=0$. This is a maximal order since $B$ has reduced discriminant $3$. For every element of $B(\mathbf R)$, rounding each of its two complex coordinates to the triangular lattice puts the difference at reduced norm at most $2/3<1$. Right-ideal principality follows by taking an element $q$ of minimal positive norm in an integral right ideal and rounding $q^{-1}x$ for each other element $x$. The norm-one units are $\mu_6$ and $J\mu_6$.

Take $M$ divisible by all bad places of the finite vector and so large that the principal congruence subgroup of the order modulo $M$ acts trivially on $F_B$. At split $p\nmid M$ the local maximal order acts through $\mathrm{GL}_2(\mathbf Z_p)$ in its group of units. An integral index-$p^2$ lattice of cyclic quotient determines the right ideal with local component the matrices mapping the standard lattice into this one and other components maximal. Its generator has norm $p^2$ by the determinant. Conversely the primitive $q$ of norm $p^2$, modulo its twelve right units, are exactly these vertices. At the chosen prime the position Lagrangian used in the original lattice formula is the split line on which $\pi/\bar\pi$ has positive valuation. Both axes have exactly the same position and dual changes of coordinates. In the original ordered pair of axes left multiplication in right $K$-coordinates therefore acts projectively on the position columns as
$$
                 \begin{pmatrix}u&-\bar v\\v&\bar u\end{pmatrix}
                 \quad(K\hookrightarrow K_{\mathfrak p}=\mathbf Q_p).
$$
One can see the use of position, rather than its dual, from conjugation of the translation operators in the Weil representation: a lattice support is sent to the image lattice on translation coordinates. Right $K$-scalar adjustments in a unitary lift act as a common scalar projectively. Hence the columns for a primitive generator span exactly the lattice associated to $h$, up to the prescribed lattice homothety, which is fixed here by the index.

Left multiplication of its adelic representative by $q^{-1}$ gives local units at every good place, and gives $q^{-1}$ at the level primes. Thus $F_B(h)=f(q\bmod M)$, where $f(a)$ evaluates the vector at the inverse of any integral lift of $a$ at those primes and the identity elsewhere. For (2) only the base reduced-norm component is needed: the original idele for $q$ of norm $p^2$ has square reduced norm. Set $f=0$ on all the other components. Every one of the finitely many classes in the base component occurs at a unit slope of a sufficiently large split prime at depth two. Indeed the sphere operator $T_p^2-(p+1)$ applied to the class indicator at the base has main term its positive component average times $p(p+1)$, and error $O(p)$ by the same Jacquet–Langlands and Ramanujan bound as in the actual-vector theorem. Discarding the $2p$ nonunit slopes leaves a positive count. The finite range result on these original slopes then makes $f$ algebraic in $K$ with one fixed common denominator. The base-component test and the value of $f$ each depend only on the residue modulo $M$, after enlarging this fixed integer if needed.

## Reading the two columns

For $a,b\in\mathcal O_K$, the value $P_p(a,b)$ lies in $\mathcal O_K$: the numerator vanishes at both primes over $p$ since their residue fields are $\mathbf F_p$. At the chosen prime its reduction is zero if either argument is a nonunit. If both are units it is $q_p(a)-q_p(b)$, where $q_p(a)=(a^{p-1}-1)/p$ in $\mathbf Z_p$. For any unit $t$ the wild label for $g=1+p$ satisfies $j_g(t)=-q_p(t)\bmod p$, by multiplicativity and the value at $1+p$. Fermat quotients add modulo $p$; $-1$ contributes zero.

If the first column of $q$ is primitive at $\mathfrak p$, it generates its image line modulo $p^2$ since the quotient is cyclic of order $p^2$. When its two entries are units the slope of the defining row $x+ty$ is $t=-u/v\bmod p^2$. Therefore $P_p(u,v)$ gives $-j_g(t)$. If only one entry is a unit, the slope reduces to zero or infinity and this vertex is excluded from (1), agreeing with the zero polynomial value modulo $\mathfrak p$.

If the first column vanishes modulo $\mathfrak p$, write $q=q'\pi$ on the right. This parametrizes the exceptional set without choices and $n(q')=p$. The second column is $\bar\pi(-\bar v',\bar u')$ with $\bar\pi$ a unit. Whenever $q$ is primitive this column is primitive and the same calculation gives the second term of (2), including zero contributions on the two excluded directions. The imprimitive elements $q\in p\mathcal O$ of norm $p^2$ can be included in both sums: their first column contributes zero, and $q'=q/\pi$ is in $\mathcal O\bar\pi$, so its conjugate coordinates also contribute zero. Summing over all generators counts every vertex with its correct common weight twelve times. This proves (2).

## Tame level and varying weight

The two polynomials $pP_p(u,v)$ and $pP_p(-\bar v,\bar u)$ on the real four-space are homogeneous harmonic of degree $3d$: the first is holomorphic in the two standard complex coordinates and the second antiholomorphic. The quadratic form is $|u|^2+|v|^2$. The two shell sums in (2) are respectively the coefficients of indices $p^2$ and $p$ of the weighted theta series of this lattice with these harmonic polynomials divided by $p$. The level is bounded independently of $p$, by passing to the theta series of cosets of $M\mathcal O$. More explicitly the vector-valued theta transformation for the discriminant form of this fixed even lattice (bilinear form from polarization of $n$) is the usual one of weight $2+3d=3p-1$, as follows by Poisson summation with a homogeneous harmonic test polynomial; on the kernel of its finite Weil representation the components are scalar modular forms. The two tame coefficient functions come from one $f$ and the finitely many right multiplications $\pi\bmod M$. The division by $p$ gives integral polynomial **values** at every lattice vector, as proved above, and all Fourier coefficients have fixed denominator dividing a denominator of $f$. The polynomial coefficients themselves need not be integral. The weight grows with $p$. The finite-level weight-two identification of $F_B$ alone does not identify a characteristic-zero eigensystem for these higher-weight theta series.
