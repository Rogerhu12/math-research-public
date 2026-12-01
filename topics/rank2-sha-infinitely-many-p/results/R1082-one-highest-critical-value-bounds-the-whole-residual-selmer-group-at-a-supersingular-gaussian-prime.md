# A single highest critical value bounds the whole residual Selmer group at a supersingular Gaussian prime

已证明。对原曲线 $E:y^2=x^3-137^2x$ 的每个充分大的好惰素数 $p$，单个规范临界数 $c_p^+(E)$ 的估价至少是通常 $\operatorname{Sel}_p(E/\mathbf Q)$ 的整个维数。估价等于二便推出原通常 $\Sha(E/\mathbf Q)[p^\infty]=0$。以下使用原 CM 两变量椭圆单位的整行列式、超奇异 Cartier 同余及真正的有限 Kummer 条件。尚未证明有无穷多个素数取到这个估价。

Let $I=\mathbf Q(i)$, $\mathcal O=\mathbf Z_{p^2}$, $k=\mathbf F_{p^2}$ and $p\equiv3\bmod4$ be a good prime, sufficiently large to be prime to $6\cdot137$ and all fixed tame ray indices. Use the CM character $\psi$ on the $\mathcal O$-line $T_pE$ over $I$. Fix its invariant differential from the good model. Write $\Omega\mathbf Z[i]$ for its complex period lattice. For the real lemniscatic model one can choose the positive real generator $\Omega$. The real Néron period, if taken over both components, differs from this generator by a factor $2$. Such a convention does not affect the valuation. The number here is the one using the actual period of the 137-twist,
$$
 c_p^+(E)=(\Omega^+)^{-p}L(\bar\psi^{\,p},p).
$$
The primitive conductor of $\psi^p$ away from $p$ is the conductor of $\psi$, since $p$ is prime to the orders of its finite inertia characters. The claim is
$$
 v_p(c_p^+(E))\ \geq\ \dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q).
 \tag{1}
$$

### 1. The unit determinant before specialization

Work in the tower $\mathcal K=I(E[p^\infty])$, with $G=\Delta\times\Gamma$, $\Delta=\mu_{p^2-1}$ and $\Gamma\simeq\mathbf Z_p^2$. The local tower at the unique prime over $p$ is the full Lubin–Tate tower. These descriptions follow from the good supersingular CM Tate module and its full local inertia image. Write $\omega$ for the Teichmüller character of $\psi\bmod p$. Extend scalars to $\mathcal O$ and use the integral idempotent $e$ for the character $\omega^p$ on the unit modules, with $\delta$ acting on units by its field action. The coefficient ring is $\Lambda=e\mathcal O[[G]]\simeq\mathcal O[[\Gamma]]$. The evaluation $\lambda:\Lambda\to\mathcal O$ sends a group element to $\psi^p$ of that element. This is a surjection of coefficient algebras, including when the principal-unit image of the group character consists of $p$th powers. Use the original full division tower throughout.

Let $C$ be the $e$-part of the global Iwasawa cohomology complex for $\mathbf Z_p(1)$, tensoring with $\mathcal O$. Take the bad primes and $p$ in $S$. Shapiro uses inverse tautological action in the coefficient sheaf. Thus specialization at a character $\rho$ on the unit modules gives the usual global complex with coefficient $\mathcal O(\chi_{\rm cyc}\rho^{-1})$. The same convention applies to the local complex $C_p$. These perfect complexes commute with derived change of coefficients. In the global complex the residual $H^0$ vanishes, since $\chi_{\rm cyc}\omega^{-p}=\omega\bmod p$ on inertia at $p$. The $p$-cohomological dimension is two. A minimal finite free model consequently has degrees 1 and 2. The Euler characteristic for an imaginary quadratic field and a rank-one coefficient gives ranks $m+1,m$ there. Likewise local $H^0$ and $H^2$ at $p$ vanish modulo the maximal ideal, the latter by local duality and $\omega^p\ne1$. The local Euler characteristic gives a model $\Lambda^2[-1]$ for $C_p$. Its degree-one module is $e(U_\infty\otimes\mathcal O)$ for the inverse limit of local principal units. The valuation quotient and the possible roots of unity have trivial and cyclotomic $\Delta$-characters respectively and disappear here.

Kummer theory identifies $H^1(C)$ with global $S$-units in the tower on this branch. In $H^2(C)$ the additional terms beyond the inverse limit of $p$-class groups are the valuation/Brauer permutation modules at $S$. At $p$ the decomposition group contains all of $\Delta$. At each bad prime the inertia has nontrivial finite CM character of order prime to $p$, on which $\omega^p$ is nontrivial. Thus the permutation terms have zero $e$-part. The identical argument removes the supported divisors of $S$-units and the prime classes in passing to $S$-class groups. Hence the usual two-variable main conjecture on this branch gives
$$
 \operatorname{char}_\Lambda H^2(C)=
 \operatorname{char}_\Lambda\big(H^1(C)/\Lambda z\big),
 \tag{2}
$$
where $z$ is the actual CM elliptic-unit generator in this component. In particular both modules in (2) are torsion. One may take $z=e\,\eta_{\mathfrak a}$ for a smoothing ideal with $N\mathfrak a-\psi(\mathfrak a)^p$ a $p$-unit. Such an ideal exists since $\omega^{p+1}\ne\omega^p$. The Euler-system relation for two smoothing ideals, with one unit multiplier in $\Lambda$, gives the generator assertion. The conductor at 2 and 137 is retained. On proper tame conductor divisors omitting a ramified prime the inertia projection vanishes. Equivalently one can use the classical class-group/elliptic-unit version of Rubin's theorem on the full division tower. The finite tame part has order prime to $p$. No equivariant conjecture for a finite $p$-part is required. See Rubin, *The “main conjectures” of Iwasawa theory for imaginary quadratic fields*, Inventiones **103** (1991), and the $\Lambda$-theorem of [Johnson-Leung and Kings, §§4–5, especially Theorem 5.2 and §5.4](https://arxiv.org/pdf/0804.2828). For the division-tower unit and the smoothing comparison see [Dee, §3.4, (17)–(18)](https://arxiv.org/pdf/math/9901155).

### 2. The two normalized local rows

In a single parameter on the formal curve, let $D$ be the invariant derivation dual to the chosen differential. If $g_u$ is the Coleman series of a norm-coherent unit $u$, set
$$
 l_j(u)=\frac1{(j-1)!}\left.D^{j-1}\left(\frac{Dg_u}{g_u}\right)\right|_{0},
 \qquad j=1,p .
$$
Both expressions are integral, on the same units and in the same frame. They transform by $\psi^j$ and are extended $\mathcal O$-linearly after tensoring the unit modules. In characteristic $p$, the $p$th power of an invariant derivation is its Hasse scalar times that derivation. Here that scalar is zero. For a unit $g$ put $b=Dg/g$. The characteristic-$p$ identity $(D+b)^p=D^p+D^{p-1}b+b^p$, applied to $g^{-1}Dg=D+b$ as operators, gives $D^{p-1}b=-b^p$. Wilson's formula now gives, on the underlying principal units before extending scalars,
$$
 \overline{l_p(u)}=\overline{l_1(u)}^{\,p}.
 \tag{3}
$$
On tensors one must also conjugate the scalar factor. Precisely, let $\sigma$ apply the nontrivial unramified automorphism to scalars and fix underlying units. It interchanges the $\omega^p$ and $\omega$ idempotents. Then $\bar l_p=\mathrm{Frob}_k\circ\bar l_1\circ\sigma$ on the residual $\omega^p$ branch. The weight-one row is onto: one can use the Lubin–Tate coordinate where $[\pi](w)=\pi w+w^{p^2}$. The coherent unit with series $\beta-w$ for $\beta^{p^2-1}=1-\pi$, $\beta\equiv1\bmod p$, has first row a unit; the entire $\mathcal O$-ideal follows by the action of $\Delta$. A change to the original primitive invariant differential multiplies its first coordinate by a unit. In particular the residual row is onto.

At weight one the kernel of the integral row on local cohomology with coefficient $T_1^*(1)$ is the usual elliptic-curve finite lattice. In detail the dual exponential evaluated on that cohomology is $l_1$ (the weight-one explicit reciprocity law), and its kernel is the integral preimage of $H^1_f(I_p,V_1^*(1))$. For the elliptic curve this is the Kummer lattice of the Tate dual, and the Weil pairing identifies the underlying $\mathbf Z_p$-representation with $T_pE$. The local residual invariants and the residual dual invariants both vanish. Thus reduction of integral $H^1$ is all $H^1$ of the residual representation, and surjectivity of the row identifies the reduced Kummer lattice with its residual kernel. This last step avoids replacing a propagated Kummer condition by an arbitrary crystalline lift. The original formulas are [Dee, Propositions 4.1.2, 4.1.4, (22)–(24)](https://arxiv.org/pdf/math/9901155), applied cohomologically only at $j=1$.

Over $I$ the residual coefficient in $C$ at $\lambda\bmod p$ has character $\chi_{\rm cyc}\omega^{-p}=\omega$. Conjugating coefficients interchanges it with the residual character $\omega^p=\chi_{\rm cyc}\omega^{-1}$ of the weight-one dual. Derived base change and (3) identify their local kernels semilinearly. They therefore have the same global Selmer dimension with the weight-one elliptic finite condition. At $v\mid2\cdot137$, both the residual representation and its Tate dual have nontrivial inertia. The unequal-residue-characteristic Euler characteristic and local duality give zero full $H^1$ on both. At the remaining good primes the global complex imposes unramified cohomology, which agrees with the usual elliptic finite condition. In particular this compares the complete residual Selmer group.

### 3. The square presentation and its evaluation

The functional $l_p$ on $e(U_\infty\otimes\mathcal O)$ is $\lambda$-linear. Choose any lifts to $\Lambda$ of its two coefficients in a free basis of this local module, giving a row $L:C_p\to\Lambda[-1]$. Compose with localization from $C$. In a finite free model let $D_0$ be the $m$ by $m+1$ global matrix and let $\ell$ be this composite row. Put $M=\binom{D_0}{\ell}$. Its determinant and the evaluation $\ell(z)$ generate the same principal ideal in $\Lambda$. Indeed at each height-one prime a Smith basis for $D_0$ has a free kernel generated by one primitive vector $v$. Write $z=h v$. By (2), the valuation of $h$ is the sum of the nonzero Smith valuations. Expanding along $v$ gives $v_{\mathfrak P}(\det M)=v_{\mathfrak P}(\ell(z))$. Both expressions are nonzero since the specialization of $\ell(z)$ below is nonzero. The regular local ring $\Lambda$ is factorial, so their ratio is a unit before specialization. This argument retains the full finite matrix at its closed point.

At $\lambda$ the chosen row evaluates on the same elliptic unit as
$$
 l_p(\eta_{\mathfrak a})
 =12(-1)^{p-1} f^p (N\mathfrak a-\psi(\mathfrak a)^p)
      \Omega^{-p} L(\bar\psi^{\,p},p),
 \tag{4}
$$
with $f$ a generator of the fixed conductor and the same torsion/period generator in the unit construction. The classical logarithmic derivative formula is valid for arbitrary positive derivative order, as follows directly by differentiating the complex elliptic-unit function and passing to its Coleman expansion. See [Rubin, CM lectures, §7, Theorems 7.17 and 7.22](https://swc-math.github.io/aws/1999/99RubinCM.pdf) and [Dee, Theorem 4.3.1](https://arxiv.org/pdf/math/9901155). This is the raw norm-compatible Coleman elliptic-unit series. The $L$-value includes its Euler factor at $p$; no $p$-depleted logarithmic measure or additional Euler multiplier is substituted here. All displayed factors outside the normalized critical value are $p$-units. The Euler product at $s=p$ converges absolutely and is nonzero. In particular
$$
 v_p\big(\det\lambda(M)\big)=v_p(c_p^+(E)).
$$
We used the weight-$p$ logarithmic derivative as an explicit integral row and its value on an elliptic unit. The hypothesis $p>k$ in Dee's Selmer order Theorem 4.3.3 does not include this endpoint, and is not used to infer the displayed equality.

The residual kernel of the square matrix is the residual $H^1$ of $C$ cut by the indicated local row, since the global complex has no degree-zero term. Section 2 identifies its $k$-dimension with the usual $p$-Selmer dimension over $I$ (over $k$). For $p$ odd restriction identifies the $\mathop{\rm Gal}(I/\mathbf Q)$-invariant part with $\operatorname{Sel}_p(E/\mathbf Q)$, including the local Kummer conditions by restriction and norm. Multiplication by $i$ interchanges the two complex-conjugation eigenspaces. The $\mathbf F_p$-dimension over $\mathbf Q$ is therefore exactly the $k$-dimension over $I$. Each zero Smith coordinate modulo $p$ contributes at least one to the valuation of the determinant over $\mathcal O$. This proves (1).

The proven rank of $E(\mathbf Q)$ is two and $E(\mathbf Q)[p]=0$. Consequently $p^2\mid c_p^+(E)$ locally at every prime under consideration. If its valuation equals two, the Kummer exact sequence gives $\Sha(E/\mathbf Q)[p]=0$, and every nonzero $p$-primary group contains an element of order $p$. This gives the asserted full usual conclusion. The frequency of the equality in (1) remains an arithmetic question about the specified full critical values.
