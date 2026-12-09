# The two genuine ordinary projections of the full angular Brandt transfer at the original coefficient

**Status: proved intermediate result.** The original nonvanishing assertion for infinitely many distinct study primes is not proved here.

Use $q=a^2+b^2\equiv13\bmod24,\ \pi=a+bi$ primary, $k=\mathbf Q(\sqrt{-219})$, and the original ray conditions, in particular $q\nmid 219$ and $\left(\frac{-219}{q}\right)=-1$, together with the old data, class labels, halves and dyadic sectors of R57.161. Write $m=p^e\mid q-1$, $p>3$, and retain the generic hypothesis $\pi\not\equiv\pm1\bmod\mathfrak p$ for the chosen study embedding. Work over the unramified coefficient ring $\mathcal O$ containing $i$ and the fourth roots of unity. In the residual field $\pi\bar\pi=1$, so $\pi-\bar\pi$ is a unit. Let $\Lambda=\mathcal O[C_m]$, complete at its unique maximal ideal, and $\Xi(u)=[u]=(1+T)^{J(u)}$ for $u\in\mathbf F_q^\times$. For the degree-two conclusions use $A=(\mathcal O/p^e)[T]/T^3$; the map $\Lambda\to A$ exists because $p>3$. Brackets around nonzero finite-field factors always mean this multiplicative character. Signs have trivial image.

Let $U=J(B_q)/3$, and $V,W$ be the two reference diagonal coefficients of R57.161. There are two canonical ordinary components, indexed by $\lambda=\pi,\bar\pi$, of the actual nonbacktracking norm-$q$ correspondence. Denote the other root by $\lambda'$. On either component the original zero-to-reference matrix entry has first coefficient $\lambda U/(\lambda-\lambda')$. Both components have an exact rank-one matrix in the marked endpoints. In particular
$
     [T^2]\mathscr K_\lambda(0,0)
            ={\lambda U^2\over16(\lambda-\lambda')^2}
            \quad\text{in }\mathcal O/p^e.                              \tag{1}
$
These assertions refer to the projections. We give the second-order counterexample for the complete unprojected matrix below. We also identify, up to a common normalization, the projected endpoint readings with the original CM toric periods of the dual finite character, and give the first derivative of the quotient of the fixed nontrivial reference periods.

## The quaternion rows and the actual Iwahori correspondence

Choose a symplectic form $\langle x,y\rangle=x^tJ_0y$, $J_0=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, on the fixed split Hamilton space at $q$. Choose nonzero vectors $x_\beta,y_\beta$ such that
$
           \beta=x_\beta y_\beta^tJ_0,\qquad
           \beta^\dagger=-y_\beta x_\beta^tJ_0\bmod q .
$
Here $\beta$ ranges over the $q+1$ genuine norm-$q$ rows, real part $1\bmod4$, imaginary parts even. Both their image lines and their kernel lines enumerate $\mathbf P^1(\mathbf F_q)$ once. Put $W_n(x)=\langle x,nx\rangle$ for an old norm-219 mark. Its discriminant is $-4d$, so it vanishes on none of these nonzero arguments.

Fix one nontrivial old colour character $\chi$, set $d_\beta=\chi(h_\beta)$, $D=\mathrm{diag}(d_\beta)$, and let $e$ denote the column of ones. Define the $(q+1)$-square matrix
$
 M_{\alpha\beta}=
  \begin{cases}
   d_\alpha [\langle y_\alpha,x_\beta\rangle^2],&\alpha\ne\beta^\dagger,\\
   0,&\alpha=\beta^\dagger .
  \end{cases}                                                           \tag{2}
$
The excluded transition is precisely the one for which the pairing vanishes. In a nonbacktracking product $\Gamma=\beta_j\cdots\beta_1$ its intermediate factors are all these nonzero brackets. Taking trace on the traceless matrices gives
$
 -\tfrac12 (m_u\cdot\Gamma^\dagger m_v\Gamma)
 =-\tfrac14 W_{m_v}(x_{\beta_j})\,W_{m_u}(y_{\beta_1})
          \prod_{b=1}^{j-1}\langle y_{\beta_{b+1}},x_{\beta_b}\rangle^2
                     \pmod q.                                           \tag{3}
$
This is the residue of the actual odd $A$-coordinate. Each primitive normalized norm-$q^j$ quaternion occurs once. Indeed its kernel modulo $q$ gives the unique rightmost row; multiplication by that row's adjugate and division by $q$ is integral, retains the normalization since $q=1\bmod4$, and continues inductively. Conversely each listed product has rank one modulo $q$. The colour character is the product of the $d_\beta$'s.

Here $M^t$ is the actual geometric $U_q$ operator, with the convention that the generator of a cyclic auxiliary subgroup is transported by the isogeny. One description uses the class-number-one Hurwitz ideal, or its supersingular elliptic curve in characteristic two. At the other odd primes take the maximal compact subgroup. The eight dyadic states of Tian–Yuan–Zhang Lemma 2.5 are $1+2z$ modulo $\mathbf Z_2^\times(1+4\mathcal O_2)$. Clearing left Hurwitz units leaves only their central stabilizer $\{\pm1\}$ in this normalization. At $q$ attach a nonzero vector modulo the kernel of $\Xi^2$, and let forms have homogeneity $f(a x)=[a]^2 f(x)$. The central sign acts trivially. In the dyadic character $f_\Delta$ with the two indices of $\Delta$ defining $\chi$, transport by $\beta$ multiplies $f_\Delta$ by $d_\beta$: its argument in the additive quotient is $(\beta-1)/2$, and Tian–Yuan–Zhang's reduced-trace formula gives this sign. Taking inverse transport at 2 gives the same sign. The two choices of signs in the corresponding pair agree on these rows. Thus each such character space consists of $q+1$ independent function values $f(x_\beta)$. The $q$-isogenies whose kernel differs from the marked line transport its generator $x_\beta$ to $\alpha x_\beta=\langle y_\alpha,x_\beta\rangle x_\alpha$. Summing them gives exactly $M^t f$. This construction also explains the two compensating changes of gauge when $x_\alpha$ is scaled and $y_\alpha$ is inversely scaled. No division by $q-1$ is used.

At $T=0$, with $P$ the permutation of adjugate rows, $M_0=d e^t-DP$, $d=De$ in this paragraph. The genuine colour counts give $e^td=2a$, independently of the chosen axis. The group generated by $e,d$ is a direct summand: their Gram determinant is $(q+1)^2-(2a)^2$, a unit under the generic hypothesis. It is stable and
$
                 M_0 e=q d,\qquad M_0d=2a d-e.
$
Its orthogonal complement is stable and acted on by the involution $-DP$. Thus the two roots $\pi,\bar\pi$ are simple and disjoint from the two other residue eigenvalues $1,-1$. Hensel factorization of the characteristic polynomial gives true rank-one idempotents $E_\lambda$ for $M$ over the complete local $\Lambda$. The transpose gives the corresponding ordinary-for-this-correspondence eigenspaces on functions. The terminology here concerns these simple branches at the tame prime $q$.

Their eigenvalues over $\Lambda$ are $\lambda [2a]^2$. To see the normalization, specialize at each complex $p$-power character $\xi$ of the tame group (equivalently at the associated algebraic character). For nontrivial $\xi$, square remains nontrivial. At either Gaussian prime $\mathfrak q\mid q$ define the finite Hecke character of $\mathbf Q(i)$ on coprime integral ideals by $(g)\mapsto\xi(g\bmod\mathfrak q)$, with residues in $\mathbf F_q$; it is independent of the unit since $\xi(\mu_4)=1$. Twist the conductor-32 CM Hecke character of infinity type $(1,0)$ by its square, and induce to $\mathbf Q$. The two choices have diamond character $\xi^2$, conductor $32q$, and their $q$-new $U_q$ eigenvalue is the value at the unramified Gaussian prime. This is $\bar\pi\xi(2a)^2$ or $\pi\xi(2a)^2$, since the other primary generator reduces to $2a$. The local representation at 2 differs only by an unramified twist (the Gaussian prime at 2 has residue degree one), so its Hamilton transfer contains each of the same six dyadic characters. At infinity it has weight two and at other odd places it is spherical. Thus both actual CM systems occur in the stated Brandt space by Jacquet–Langlands. Their residues already distinguish the two simple branches; no multiplicity assumption for the rest of the level-$q$ space is needed. At the trivial character use the two ordinary norm-$q$ stabilizations of the level-32 form. Equality of all finite-character values is equality in $\Lambda$, which embeds into the product of its characteristic-zero specializations. In particular a factor $[2a]^2$ is retained even when $J(2a)\ne0$.

## Opposite edges, the two toric endpoint vectors, and a symmetric rank-one pairing

Define functions on nonzero $x$ with homogeneity $[c]^2$ by
$
 H_{r,\chi}(x)=\sum_{\delta_u=0}\zeta^{r t_u}
                     \chi(c_u)[W_{m_u}(x)]\qquad(0\le r<4).
$
In a column use the $q+1$ values at $x_\beta$. Let $s_\beta$ satisfy $x_{\beta^\dagger}=s_\beta y_\beta$. Then $s_{\beta^\dagger}=-s_\beta$. Put $B=\mathrm{diag}(d_\beta[s_\beta]^{-2})P$; this matrix is invertible and symmetric. Moreover
$
             (MB)_{\alpha\beta}=
                   d_\alpha d_\beta[\langle y_\alpha,y_\beta\rangle^2]
                      \quad(\alpha\ne\beta),
 \qquad (MB)_{\alpha\alpha}=0 .
$
It follows that $E_\lambda B=B E_\lambda^t$. In particular the following expression has rank at most one in the two independent vectors for each axis:
$
 \mathscr K_\lambda(x,y)=
    {[-1/4]\over48}\sum_{\chi\ne1} H_{-y,\chi}^t E_\lambda B H_{x,\chi}. \tag{4}
$
The minus on $y$ converts the $\delta=1$ half to the other half using $m\mapsto-m$. All its signs are invisible to $\Xi$. The unrestricted expression with $E=1$ in (4) is exactly the full first primitive group-ring coefficient in (7) of R57.161 by (3); replacing $E$ by $M^{j-1}$ gives the primitive $\beta$-chains of length $j$. Both gauge factors in (4) cancel term by term. The three individual axes give the same bilinear expression by the cyclic permutation from a norm-one Hurwitz unit, acting on rows, generators and all endpoints together. Consequently (4) itself has rank one on these class indices whenever one reference value is a unit.

The endpoint functional has a precise toric meaning to the asserted second-order precision. For the opposite diamond character, write $\bar M=M(\Xi^{-1})$, without changing the residue embedding of $i$. Summing over the complete projective line gives
$
 M\bar M^t=(q-C)1+Cdd^t,\qquad C={(q-1)\over m}\sum_{j=0}^{m-1}(1+T)^j. \tag{5}
$
On the diagonal exactly $q$ terms survive. For distinct rows the ratio of their two linear forms takes each nonzero value once; squaring permutes the tame group. In $A$ the constant, linear and quadratic coefficients of $C$ vanish, since $p>3$ and $m\mid q-1$. Thus $\bar M^t=q M^{-1}$ there (also after specialization at any nontrivial tame character). A column of $E_\lambda B$ therefore gives a genuine opposite-diamond eigenfunction with eigenvalue $\lambda'[2a]^{-2}$ for the actual $U_q$. This is the dual CM system identified above. The norm term in (5) is necessary over the unquotiented integral group ring.

Here are details of the toric test for pairing that eigenfunction $v$ with $H_{r,\chi}$. As a function on $q$-generators $v$ has homogeneity $\Xi^{-2}$. The unramified quadratic torus at $q$ acts transitively on generator lines, and
$
            W_m(tz)=N(t)W_m(z)\qquad(t\in\mathbf F_{q^2}^\times).
$
The corresponding toric functional on $v$ is proportional to $\sum_{\ell\in\mathbf P^1}[W_m(x_\ell)]v(x_\ell)$. The class character of $k$ is multiplied by the unique cyclotomic norm twist with local restriction $\Xi\circ N$ on units at $q$ (take the rational Dirichlet Hecke character with local unit value $\Xi$). This is the central-character compensation for the opposite diamond system; the integral of $v(tz)[N(t)]$ is well defined modulo the central units. The scalar from the initial generator does not depend on the ideal class. More explicitly, clearing the class $t$ by $G_t^{-1}$ sends a generator $z$ to $G_t^{-1}z$. Then $W_{m_t}(G_t^{-1}z)=W_{m_0}(z)/NG_t$. The factor $[NG_t]$ in the local toric integral cancels the value $[5^t]^{-1}$ of the global norm twist on the 5-ideal. The right action at infinity is constant.

To track the dyadic test and the auxiliary generator simultaneously, take one of the three nonzero components of the actual $f$ of R57.161, namely $2\Delta=i+j,\ j+k,\ k-i$; its character on normalized rows is the corresponding $\chi$. Represent the twelve units $s_2=a+b(1+m_0)/2\bmod4$ as $h(1+2z)$ on the left, where $h$ is a norm-one Hurwitz unit modulo sign. The possible $h$'s form the cyclic subgroup of order three in the tetrahedral group, obtained from reduction of $(\mathcal O_k/2)^\times$; each occurs equally often. For these three active $\Delta$, $f_\Delta(s_2)=1$ for every one of the twelve units, by the first row of the unit-sum certificate of R57.161. At class $t$, factor $G_t^\dagger s_2=h(h^{-1}G_t^\dagger h)(h^{-1}s_2)$. The last two factors are in $1+2\mathcal O_2$. Their reduced trace character gives exactly
$
           f_\Delta(G_t^\dagger s_2)=\chi(c(h^{-1}m_t h)).
$
Left clearing by the same $h$ at $q$ changes $W_{m_t}$ to $W_{h^{-1}m_t h}$. Thus the genuine dyadic torus average and the marking of the $q$-generator are taken together.

The other four tetrahedral rotations in each coset are the coordinate sign changes from $\{\pm1,\pm i,\pm j,\pm k\}/\{\pm1\}$. All act trivially on the ordinary line when they act on the generator coordinate: their order is prime to $p$, they commute with the $U_q$ action for this axis by conjugating the set of rows without changing $d_\beta$, and they fix $e,d$ on the two residual ordinary lines. The latter assertion follows because the permutation of image lines is the permutation of the conjugated rows; all generator rescalings specialize to 1. A finite character of a group of order prime to $p$ reducing to 1 on a simple $\Lambda$-line is identically 1. The determinant is one for these sign changes. Consequently enlarging the three dyadic rotations to all twelve gives four times that sum, with no change to its coefficient at any ideal class. This proves directly that $H_{r,\chi}^t v$ is a single class-independent scalar times the toric period of this CM eigenfunction on the stated $k$, with its chosen angular norm compensation and ordinary class character $\omega^r$. All factors used in forming ratios are units at the allowed study prime. At $q$ normalized Haar averaging divides by $q+1$, a unit here. At 2 one can either retain this active component or take their sum to obtain the original $f$: the cyclic dyadic conjugations identify the three terms, and the sum introduces only the fixed factor three. The period assertion is relative to one common normalization per branch and per embedding; no characteristic-zero periods were independently rescaled at different classes.

Finally the $r$ and $-r$ readings on this line agree. For the fixed $\chi$, choose the spin element $R=i+j$, or its cyclic mate, interchanging the two coordinate labels which define $\chi$. It conjugates the row set and preserves $\chi$. Its action on the opposite-diamond eigenspace by $v(z)\mapsto v(Rz)$ squares to $[-2]^{-2}$ and is 1 on the residue line, so it is $[2]^{-1}$. This cancels its determinant on the toric functional: $W_{R^{-1}mR}(z)=W_m(Rz)/2$. Composing this rotation with negation of the old mark preserves the chosen half and sends $t_u$ to $-t_u$, as in R57.161. There is no residual phase in the two ratios.

## The original first coefficients, reference quotient and the zero-to-zero square

In this section all identities are over $A$ or its indicated coefficients. At $T=0$, $H_{r,\chi}=16{\bf1}_{r\ne0}e$. On the full row space,
$
 e^t E_{\lambda,0}={\lambda e^t-d^t\over\lambda-\lambda'},
 \qquad E_{\lambda,0}d={\lambda d-e\over\lambda-\lambda'} .
$
Here $e^tE_{\lambda,0}d=\lambda$ in $\mathcal O/p^e$, since $q=1$ there. In particular $\mathscr K_\lambda(x,y)(0)=16\lambda$ when both class indices are nonzero. For a trivial endpoint write
$
    F_\beta=\sum_{\delta_u=0}\chi(c_u)J(W_{m_u}(y_\beta)).
$
The coordinates can equally be taken at $x_\beta$ if the other endpoint is trivial. One has $\sum_\beta F_\beta=0$: with affine projective representatives the product over all lines of any anisotropic quadratic form $A_0 X^2+B_0XY+C_0 Y^2$ equals $4A_0C_0-B_0^2$. Indeed multiply its values on $(z,1)$ using its conjugate roots over $\mathbf F_{q^2}$, then include $A_0$ from the line at infinity. Here the result is the same $4d$ for every $m_u$. Arbitrary generator scalings disappear by $\sum_u\chi(c_u)=0$. On the other hand $d^t F=U$ for an individual axis, by the unprojected primitive reading in R57.161 (or its three equal physical dyadic character sums). At a zero-first endpoint all derivatives of the projector, the constant in (3), and the other endpoint drop because $H_{0,\chi}(0)=0$. The preceding left-eigenvector formula gives
$
 [T]\mathscr K_\lambda(0,y)=[T]\mathscr K_\lambda(y,0)
             ={\lambda\over\lambda-\lambda'}U\qquad(y\ne0).             \tag{6}
$
The two simple components sum to the original $U$; the remaining old $\pm1$ part contributes zero to this first coefficient.

For two nontrivial endpoints, subtract the two diagonal coefficients at class indices 2 and 1. The two constant vectors are equal, so the projector and common-frame derivatives again cancel. At a changing endpoint the class weights have difference of total zero by (5), and hence the same complete-projective-line product $4d$ kills its unweighted $\beta$-sum. The weighted sum is the already known difference in R57.161. Thus
$
 [T](\mathscr K_\lambda(2,2)-\mathscr K_\lambda(1,1))
             ={\lambda\over\lambda-\lambda'}(W-V).                     \tag{7}
$
Let $\mathscr P_r$ denote the actual reference-normalized toric reading on the opposite-diamond branch just described, so $\mathscr P_1(0)$ is a unit and $\mathscr P_1=\mathscr P_{-1}$. Symmetric rank one in (4) and nonvanishing of this reference at augmentation give
$
 {\mathscr K_\lambda(x,y)\over\mathscr K_\lambda(1,1)}
      ={\mathscr P_x\mathscr P_{-y}\over\mathscr P_1^2}.
$
In particular the exact first derivatives in a single normalization are
$
 { \mathscr P_0\over \mathscr P_1}
      ={U\over16(\lambda-\lambda')}T+O(T^2),\qquad
 { \mathscr P_2\over \mathscr P_1}
      =1+{W-V\over32(\lambda-\lambda')}T+O(T^2).                       \tag{8}
$
Substituting the first ratio twice gives (1). The two different coefficients in (8) are retained. A fixed nontrivial four-class reference and the original $k$-period use the same inert $q$-torus. In comparisons to a split $q$-torus, such as that of $\mathbf Q(\sqrt{-3})$ on this ray, the split smoothing factor and the inert one cannot be identified.

Explicitly at $q=157,p=13,\zeta=5$, replacing $J(A)$ by $[A]$ in the original raw matrix, its constant term on the nontrivial $3\times3$ corner is one and all other constants are zero. In the $(x,y)$ ordering its full second coefficient is
$
           \begin{pmatrix}6&6&8&6\\6&5&2&6\\8&2&4&2\\6&6&2&5\end{pmatrix}.
$
The first coefficient is exactly R57.161. The coefficient of $T^2$ in the raw minor on the first two class indices is $6-2^2=2\bmod13$. The two true projected $(0,0)$ second coefficients are $6,8$ for the roots $2,7$ respectively; the complementary contribution to this entry is $5$. The whole raw minor includes the sum of two distinct simple components as well as the complementary sector, so its value is not obtained by setting the full matrix equal to a single outer product. The certificate also differentiates the genuine transition matrix on $q=421,p=5$ and $q=613,p=17$, for which $J(2a)\ne0$, verifying the positive sign in the eigenvalue $\lambda[2a]^2$ separately from the zero-phase $q=157$ check. Equations (6)–(8) do not yet prove that the first ratio in (8) has nonzero derivative for infinitely many study primes.

## Sources, normalization and reproducibility

The full old lattice and class calculations, including all dyadic marks, are the registered [R57.161](R57-one-hundred-sixty-first-supplement-both-ideal-classes-and-the-original-quartic-toric-periods.md), commit 9cd35c3976bca0835314259fe45d248bab65757c. The original integral row model and augmentation comparisons are R57.54 and R57.55; their precise local smoothing factors are retained in the final paragraph of the proof.

The dyadic quaternionic realization used above is that of Ye Tian, Xinyi Yuan and Shou-Wu Zhang, *Genus periods, genus points and congruent number problem*, 2017, Theorem 2.4, Lemma 2.5 and Appendix A.4–A.5 ([author manuscript](https://web.math.princeton.edu/~shouwu/publications/cn.pdf)). The occurrence of each explicitly constructed CM form uses the classical Jacquet–Langlands correspondence, with its local representation at 2 and its level at q checked above.

Run [r163-the-two-ordinary-angular-brandt-projections.mjs](../scripts/r163-the-two-ordinary-angular-brandt-projections.mjs) with Node; it has no package dependencies. It enumerates the actual norm-q rows and checks the two nonzero-phase CM eigenvalue derivatives, the original second-order raw matrix, its nonzero minor, both original first period ratios and both projected second terms. Root also executed the same source in the available V8 runtime on 2026-12-09 04:32:00 UTC; all assertions passed. The finite checks corroborate the displayed identities; the general proof is the argument above. No generated output file is committed.
