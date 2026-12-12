# R2713 — All moving variables and all old translates in the exact CM Hecke series of the angular table

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-moving-variables-and-all-old-translates-in-the-exact-cm-hecke-series-of-the-angular-table.md)。以下保留全部证明正文。

# All moving variables and all old translates in the exact CM Hecke series of the angular table

Let $K=\mathbf Q(\sqrt{-3})$, $M=720$, $B=E_{2025}$, $\psi=\psi_B$ in the arithmetic convention. Use
$$
       T=d\sqrt{-3}\,(S_A\boxtimes S_C-S_C\boxtimes S_A),
       \qquad T_h=\mathcal W(h)T,\qquad \mathcal W(h)=W(\bar h)
$$
of [the half-range calculation](../notes/2026-12-12-two-fixed-level-cusp-form-sequences-and-a-half-range-rankin-cohen-return-for-the-complete-ordinary-first-digit.md). Here $h$ is any norm-one old quaternion residue modulo $M$, including the identity. Write
$$
        g=D(a,b)=\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix},
        \qquad g^\dagger=\bar g^t,\qquad Ng=Na+Nb.
$$
The following equality holds as entire functions of both variables $z=(z_1,z_2)^t$ for every $m\equiv1\bmod M$:
$$
 \boxed{\quad
 \frac1{12}\sum_{Ng=m}T_{hg}(g^\dagger z)=
           \sum_{N\mathfrak a=m}\psi(\mathfrak a)
                                    T_h(\psi(\mathfrak a)z).
 \quad}                                                            \tag{1}
$$
All ideals are integral. The center reading is the unmarked sum of [the global product calculation, Section 2](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). We keep the normalization at every positive order, including split primes on nontrivial old rays and their products with inert powers.

## The moving split sum

Right unit multiples give the same summand since $\mathcal W(\epsilon)$ acts by substitution by $\epsilon$. We count integral right ideals once. At a split prime $\ell=\rho\bar\rho$ use the normalized unitary operators with primary $\rho$. For a product-line section $S$ under consideration,
$$
 \sum_{Ng=\ell^k\,/\,\mathscr R^\times}
       \big(\mathcal W(g/\rho^k)S\big)(g^\dagger z)
   =\sum_{i=0}^k \bar\rho^{\,k-i}\rho^i
      \big(\mathcal W((\bar\rho/\rho)^i I)S\big)
                                (\bar\rho^{\,k-i}\rho^i z).         \tag{2}
$$
Indeed the argument inside every reduced translate on the left is
$$
                  (g/\rho^k)g^\dagger z=\bar\rho^k z.
$$
The argument inside its translates on the right is exactly the same. All translation multipliers thus match too. The lattice count in (7) of the global product calculation applies with this common variable. A displacement of exact order $\ell^j$ occurs $1+\ell+\cdots+\ell^{k-j}$ times by triangular bases of the image lattices, and lifts at smaller conductors agree up to a period of trivial alternating phase. A full square of displacements at depth $i$ has coefficient $\ell^{k-i}/\rho^k$ on the left and scalar normalization $\rho^{-2i}$ inside the operator on the right. This gives the displayed multiplier, including the zero displacement and imprimitive matrices.

At several split primes use products of the representatives. Local lattice assembly gives one product per right ideal in any fixed prime order. The normalized actions compose in reverse order, as do the adjoints. Apply (2) first to the last factor with the other section and argument fixed. Its central operators commute with the earlier ones, and its argument scalar multiplies the earlier argument. Iteration gives the product of the factors and of the argument scalars in (2).

## Inert factors and the full scalar

Use the Hecke table of derivatives extended by zero off norm one. At total order $j$ the action in the column convention of [the complete good Hecke identities, (20)–(24)](../notes/2026-12-08-one-ordinary-brandt-table-at-every-study-prime-and-the-complete-good-hecke-identities-of-the-original-theta-sections.md) is $\operatorname{Sym}^j(\bar g)$ with translate $hg$. Indeed we have conjugated the quaternion labels and $g^\dagger$ is the required transpose of $\bar g$. At every good inert prime $\ell$ the first operator annihilates the entire table by (23) there on the output coset and by zero elsewhere. The odd orders vanish by simultaneous negation.

The full sums $H_{\ell^k}$ satisfy the lattice recurrence
$$
          H_\ell H_{\ell^k}=H_{\ell^{k+1}}+
                   \ell\,\langle\ell\rangle H_{\ell^{k-1}} .
$$
Here the central integer translates the old label by $\ell$ and the argument by multiplication by $\ell$. Count first index-$\ell$ sublattices containing a prescribed lattice, with $\ell$ extra choices for a lattice contained in the scalar sublattice. The operators commute at coprime indices by lattice factorization. Thus an odd inert valuation kills the left side of (1), when the right side is empty. If $c^2$ is the inert part, its effect is multiplication by $c'=(-1)^{\Omega(c)}c$ and translation of both label and argument by $c$, with $\Omega$ counting prime factors with multiplicity. We may use $c'$ also in both translations since the central sign is a right unit. This choice is primary.

Let $\alpha=\prod \rho^{k_\ell}$ for the split factors. The old scalar $c'\alpha$ has norm one modulo $M$. For their product matrix $g$ the label $hc'g$ factors into $h$, the normalized split operators $g/\alpha$ and this scalar. This uses the old congruence and composition law in the global product calculation, lifting the other old residues at fresh primes away from the given support. The scalar law (6) there is an identity of sections, valid also for the swapped tensor and hence for $T_h$ by centrality. Write $\varepsilon(x)=\psi((x))/x$ for primary $x$. For choices $i_\ell$ in (2) put $\beta=\prod\rho^{i_\ell}$ and
$$
                \gamma=c'\bar\alpha\beta/\bar\beta .
$$
The moving argument after the inert factors and (2) is $\gamma z$. The coefficient outside the resulting $T_h$ is
$$
            \gamma\,\varepsilon(\alpha)^{-1}\varepsilon(\beta)^2
                           =\psi((\gamma)).
$$
Indeed $\varepsilon(c')=1$ and conjugation inverts the finite character. Finally $T_h$ is invariant under simultaneous sixth roots since the central rotation commutes with its old operator and fixes both initial tensors. We may replace $\gamma z$ by $\psi((\gamma))z$. The $(\gamma)$ run once through the ideals of norm $m$, proving (1).

## Fixed-level harmonic output

Let $\mathcal M_h(X^aY^b)=(\partial_1^a\partial_2^b T_h)(0)$. For a homogeneous polynomial $P$ of positive degree $j$ define
$$
     \mathcal H_{h,P}(q)=
       \sum_{Ng\equiv1\bmod M}
             \mathcal M_{hg}\big(P(\bar g(X,Y)^t)\big)q^{Ng}.
$$
For $6\mid j$, differentiation of (1) gives
$$
        \mathcal H_{h,P}=12\mathcal M_h(P) F_j,\qquad
        F_j=\sum_{\substack{\mathfrak a\\N\mathfrak a\equiv1\bmod M}}
                    \psi(\mathfrak a)^{j+1}q^{N\mathfrak a}.        \tag{3}
$$
For other degrees the left side is zero by rotations. The quaternion polynomial is harmonic in the four real coordinates. For fixed $X,Y$ its two arguments are $\bar aX-bY,\bar bX+aY$, so the two mixed derivatives in $\partial_a\partial_{\bar a}+\partial_b\partial_{\bar b}$ cancel. The old coset theta series is a classical cusp form of weight $j+2$ on $\Gamma_1(3M^2)$ by harmonic theta transformation. This also explains the fixed level directly. In (3) the character being powered is the same physical $\psi_B$ in every weight.

## The two-variable integral identity

Take any sufficiently large split study prime $p$, with either embedding into its unramified coefficient completion. No strong ray condition on $p$ is needed. Write $\mu_h$ for the Amice measure of $T_h$ using the same ordinary chart for both slots. Scalar or matrix pushforward is denoted by a subscript star. The entire equality (1), composed with the formal logarithms and the common period, gives
$$
  \frac1{12}\sum_{Ng=m}(\bar g)_*\mu_{hg}
        =\sum_{N\mathfrak a=m}\psi(\mathfrak a)
                                  [\psi(\mathfrak a)]_*\mu_h.       \tag{4}
$$
One may equally test all ordinary polynomial moments and use density. Integrality of the measures is uniform in the finite old list, and the matrices are integral even at $p\mid m$.

Restrict both sides to pairs of units and push forward by $(X,Y)\mapsto X/Y$, calling this operation $\mathcal A$. Nonunit scalars on the right disappear and unit scalars preserve the ratio. Thus as a power series with integral measure coefficients,
$$
 \frac1{12}\sum_{Ng\equiv1\bmod M}
          \mathcal A((\bar g)_*\mu_{hg})q^{Ng}
            =(\mathcal A\mu_h) F_0^{\rm ord},\qquad
 F_0^{\rm ord}=\sum_{\substack{N\mathfrak a\equiv1\bmod M\\
                              v_p(\psi(\mathfrak a))=0}}
                  \psi(\mathfrak a)q^{N\mathfrak a}.                \tag{5}
$$
Its first scalar coefficient is one. Formula (5) includes all $p$-multiple indices. For the initial antisymmetric tensor the logarithmic moment reads the original ordinary derivative, as in [the prime-shell normalization](../notes/2026-12-12-one-divided-polynomial-on-the-prime-shell-and-linear-weight-recovery-of-the-ordinary-angular-logarithm-at-all-depths.md) on the strong ray. Nonzero angular moments for other old translates need not give nonzero moments of the initial tensor.
