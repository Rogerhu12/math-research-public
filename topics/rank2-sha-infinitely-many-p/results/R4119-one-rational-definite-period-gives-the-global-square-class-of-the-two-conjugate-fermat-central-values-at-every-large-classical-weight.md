# R4119 — One rational definite period gives the global square class of the two conjugate Fermat central values at every large classical weight

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-rational-definite-period-gives-the-global-square-class-of-the-two-conjugate-fermat-central-values-at-every-large-classical-weight.md)。以下保留全部证明正文。

# One rational definite period gives the global square class of the two conjugate Fermat central values at every large classical weight

Let $K=\mathbf Q(\sqrt{-3})$, let $D$ be the ideal character of the conductor-$27$ Fermat cubic, and let $\nu=\nu_q$ be the cubic ring class character for the rank-two Fermat cubic with $q=19$ or $37$. Write
$$
 A_\xi(m)=\frac{L_K(D^{2m+1}\xi,m+1)}{L_K(D^{2m+1},m+1)},\qquad
 \xi=\nu,\bar\nu .
$$
Use the full primitive finite $L$-functions, including the passive Euler factors. For every sufficiently large positive multiple $m$ of six there is a nonzero rational toric-period quotient $t_q(m)$ such that
$$
             A_\nu(m)A_{\bar\nu}(m)=\frac9q\,t_q(m)^2.                    \tag{1}
$$
In particular the primitive product always lies in the *same rational square class* $q\,\mathbf Q^{\times2}$. The rational height statement below applies also to the ratio of the target to its rank-zero companion. It simultaneously concerns all finite primes and the real place.

### The common rational test vector

Use the unitary normalization of the theta newform of $D^{2m+1}$. Its weight is $2m+2$, its level is $27$ and its central character is trivial. Indeed the unitary change from $D$ is $(D/\bar D)^m$. It is unramified at finite places, trivial on rational ideles, and trivial on a uniformizer at the unique place over $3$ since a generator divided by its conjugate is a sixth root of unity. The three central values above are nonzero for all sufficiently large such $m$, by Greenberg's theorem with the signs and fixed conductors checked in the [classical weight comparison](../notes/2026-12-14-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md).

Transfer to the rational definite quaternion algebra $B=K+KJ$, with $J^2=-1$ and $Jz=\bar zJ$. Its ramification set is $3,\infty$. At $3$ the local representation after unitary normalization is unchanged from weight two and the local toric character is trivial for both conductors $1,q$ (the integer $q$ is a cube in $\mathbf Q_3$). At infinity the toric character is trivial and the definite representation of highest weight $2m$ has a one-dimensional weight-zero line. At split $q$, changing the test character from unramified to ramified of conductor one retains the split quaternion algebra. At every other prime use the original spherical test.

Here is a rational model, including its vector at infinity. On the trace-zero subspace of $B$ take the homogeneous harmonic polynomials of degree $m$ for the rational reduced norm. The action is by conjugation on the argument. The resulting rational representation is the $(2m+1)$-dimensional representation of the compact rotation group at infinity. The pairings and the invariant line of the rational torus $K^\times/\mathbf Q^\times$ are defined over $\mathbf Q$. Choose a nonzero rational invariant functional. On vector-valued definite forms the good Hecke operators and the conditions on finite level have rational matrices: they are given by finite double cosets and conjugation by elements of $B^\times$. At $3$ the invariant line is obtained by imposing invariance under $K_3^\times$ on sufficiently small compact-level invariants. This imposes rational linear conditions, and toric multiplicity one gives dimension one in our local representation. At all other finite places the spherical lines have dimension one. The good Hecke eigenvalues are rational because conjugating an ideal conjugates its ideal character. Strong multiplicity one and the preceding local dimensions give a one-dimensional simultaneous eigenspace in this algebraic modular-form model. Thus a single rational eigenvector, together with the fixed rational invariant functional at infinity, gives rational values on the finite toric classes. Its scale and its norm may depend on $m$ and will cancel.

### The two finite sums and the phase of the ramified period

Let $P_{0,m}$ be the period at the maximal CM order, using the unnormalized sum over proper ideal classes. Let $P_{\nu,m}$ be the corresponding sum over the classes of the order of conductor $q$, weighted by $\nu$. At $q$ move the original spherical vertex to an off-apartment neighboring vertex with stabilizer the units of the order of conductor $q$ in the split torus. These two test vectors are translates with the same automorphic norm; the corresponding conjugate maximal orders have the same volume. All other local vectors are exactly the same. The periods belong to $\mathbf Q$ and $K$, respectively.

For clarity, the normalizer fixes the real line needed for (1). We can choose the original lattice at each split-quaternion good place from the order generated by $\mathcal O_K,J$, which is maximal away from $3$. In particular $J$ fixes the good base vertices. At $3$ it normalizes $K_3^\times$, so acts by a sign on the one-dimensional trivial toric line. At infinity the rational invariant functional has a sign under $J$ (in the harmonic model it is $(-1)^m$). Their product is $\epsilon_m=\pm1$. In the sum at conductor $1$, left translation by rational $J$ acts by inversion on the toric classes and introduces just this sign. Hence $P_{0,m}=\epsilon_m P_{0,m}$. This period is nonzero by the explicit formula and the nonzero untwisted central value, so $\epsilon_m=1$. At $q$ the split torus units act transitively on the $q-1$ off-apartment neighbors. Transport back from the conjugated neighbor by one such unit $z_q$. Inversion of the toric classes and this translation show
$$
                     \overline{P_{\nu,m}}=\eta_q P_{\nu,m},
                   \qquad \eta_q\in\mu_3 ,
$$
where $\eta_q=\nu(z_q)$ or its inverse according to which translation is used. It is independent of $m$. Since squaring is an automorphism of $\mu_3$, choose $\lambda_q\in\mu_3$ with $\lambda_q^2=\eta_q$. Then $\lambda_q P_{\nu,m}$ is fixed by conjugation. In particular
$$
         t_q(m)=\lambda_q P_{\nu,m}/P_{0,m}\ \in\mathbf Q^\times .
$$
Changing the initial off-apartment vertex makes a compensating change in the unit phase.

Apply [Cai, Shu and Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Theorem 1.8 and its definition of the class-sum period](https://doi.org/10.2140/ant.2014.8.2523) to the two test vectors at the *same* weight. The local character at infinity is identical, hence the entire archimedean factor cancels, as do the Petersson norm and the norm of the definite form. The data at $3$ and all omitted factors there are identical. At $q$ the active base change has its two split factors ramified, while the passive central value includes both of its ordinary Euler factors. The conductor supplies exactly $1/q$ in the ratio of the two class-sum formulas. The unit index $[\mathcal O_c^\times:\mathbf Z^\times]$ changes from $3$ to $1$, so the ratio contributes a further $9$. Finally the two primitive base-change factors at the active character are $L_K(D^{2m+1}\nu,m+1)$ and $L_K(D^{2m+1}\bar\nu,m+1)$, by conjugating ideals in the second factor. This proves (1). The weight-two comparison in the [full split norm table](../notes/2026-12-14-the-complete-split-fermat-product-table-is-an-exact-difference-of-definite-norms-with-all-lower-character-layers-retained.md) has additional deleted local factors; none are used here.

### The rational ratio and the prime-by-prime cost

Fix one allowed weight $m_0$ and write $R(m)=A_\nu(m)/A_{\bar\nu}(m)$. The fixed-period rationality in the classical weight comparison applies also to $\bar\nu$. Thus
$$
 W_q(m;m_0)=
 \frac{t_q(m)}{t_q(m_0)}
 \frac{A_{\bar\nu}(m_0)}{A_{\bar\nu}(m)}\in\mathbf Q^\times,\qquad
             \frac{R(m)}{R(m_0)}=W_q(m;m_0)^2.                         \tag{2}
$$
Consequently the reduced numerator and reduced denominator of $R(m)/R(m_0)$ are the squares of the corresponding coprime integers for $W_q(m;m_0)$, and its absolute logarithmic height is exactly twice $h(W_q(m;m_0))$. In particular (2) halves every finite denominator valuation, including those at old places, in one rational representative independent of the study prime.

At a retained study prime let $r_{q,p}$ be the original central order, using the ordinary Katz comparison or the [inert signed Rubin comparison](../notes/2026-12-14-the-rubin-measure-on-the-entire-supersingular-deformation-disc-and-the-vanishing-first-cm-neighbor-trace-for-the-two-fermat-cubics.md). The nonzero rank-zero companion has order zero. For fixed positive integer $a$, these comparisons and (2) give
$$
 \lim_{j\to\infty}
     \left(\frac{W_q(a j!;m_0)}{W_q(j!;m_0)}\right)^2
           =a^{r_{q,p}}\quad\text{in }\mathbf Q_p .
$$
If $a=p$, the valuation of this one rational quotient is therefore eventually exactly $r_{q,p}/2$. For arbitrary $a$ the equality of squares preserves both possible local signs. It gives neither a globally fixed interpolating sign nor an upper bound of one for the half order at infinitely many primes.
