# R2463 — One effective auxiliary isolates the genuine unit angular row and attains all original primary minima

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-effective-auxiliary-isolates-the-genuine-unit-angular-row-and-attains-all-original-primary-minima.md)。以下保留全部证明正文。

# One effective auxiliary isolates the genuine unit angular row and attains all original primary minima

Fix $E:y^2=x^3+225$, its independent rational points $P,Q$, $K=\mathbf Q(\sqrt{-3})$ and the original marked conductor-$r$ Abel construction. Work on a fixed strong split ray of a field $F$ containing the old data of [the exact angular rows and their integral Kummer control](../notes/2026-12-12-simultaneous-integral-kummer-control-of-the-exact-angular-rows-with-one-digit-separation-from-the-old-points.md). Enlarge $F$ if needed to the ray of [the full finite-wild nonvanishing theorem](../notes/2026-12-11-every-finite-wild-character-in-the-exponent-one-ordinary-component-of-the-original-marked-abel-logarithm.md), so that its original trivial-wild shifted Abel sum is nonzero for every sufficiently large study prime. We can include a fixed everywhere-good-reduction field for the CM curve and fixed cyclotomic ramification at $2,3,5$ in $F$. Keep $F/\mathbf Q$ Galois. A further fixed cyclotomic enlargement as in the exact-row construction preserves these conditions.

Take a finite nonempty set of sufficiently large $r$ on this ray. For each choose genuine angular precision $j_r\ge1$, usual-primary truncation $a_r\ge1$, and any unit $z_r\in(\mathbf Z/r^{j_r})^\times$. Use the divided exact rows $Z_b$ of the angular construction, one for each faithful exponent $b\in(\mathbf Z/(r-1))^\times$, with its compatible old coefficient embedding and oriented Tate line. Fix bases of the Tate lines to give meanings to the digits. The $b=1$ row uses exactly the original differential coefficients at their original place. Put
$$
 M=\prod_r r^{j_r},\qquad N=\prod_r r^{a_r},\qquad
 D=\prod_r\varphi(r^{j_r})^2,\qquad
 t_r=\log_r|\Sha(E/\mathbf Q)[r^\infty]|
$$
with $+\infty$ allowed. There is a single good rational prime $q$ splitting in $F(E[M])$, with $q\equiv1\bmod N$, and a compatible choice of Frobenius places such that at every listed $r$
$$
 \begin{split}
  &\langle Z_1,\operatorname{Frob}_q\rangle=z_r\bmod r^{j_r},
       \qquad
       \langle Z_b,\operatorname{Frob}_q\rangle=0\bmod r^{j_r}
                     \quad\text{for all other faithful } b,\\
  &P,Q\ \text{generate }E(\mathbf F_q)/r,\qquad
       \gcd(N,B_2(q))=\prod_r r^{\min(a_r,t_r)}.                      \tag{1}
 \end{split}
$$
Here $B_2(q)$ is the genuine integer binomial moment of the unaveraged definite quaternionic period. Such primes have positive density for fixed data and the least one satisfies the unconditional bound
$$
                           \log q\ll_F D\log(2MN).                     \tag{2}
$$
In particular when all angular digits are residual, imposing the complete faithful angular pattern in (1) retains the quadratic radical bound of [the original two-point frame](../notes/2026-12-12-one-residual-translation-frame-gives-a-quadratic-radical-bound-for-simultaneous-ordinary-tests.md). The global division depths used to define the $Z_b$ do not occur in (2). The primitive angular auxiliary digit in (1) is attained whether $t_r$ is finite or infinite.

## The only possible residual constraints on the old frame

Write $H=G_{F^{\rm ab}}$. On $H$ all the Kummer readings are homomorphisms. Identify $E$ with $E_1$ by the fixed sextic change over $F$, and write $u,v\in\mathbf F_r^2$ for the two rows of values of $P,Q$ on the $\alpha$- and $\rho$-line, respectively. Before imposing angular values the image in $(u,v)$ is the full four-dimensional space. Indeed the two rational points are independent over $K$: the rational and anti-rational parts separate the two coordinates of a CM relation. They remain independent modulo both primes of $K$ in the fixed finitely generated Mordell–Weil group over $F$ outside a finite set. Kummer restriction to $H$ is injective for each residual CM line, since the abelian quotient has a central element acting as a scalar different from one. The two distinct residual characters then split the joint image. These arguments recover the two old rows over the chosen fixed enlargement.

For the exact normalized new $Z_b$ the residual characters of conjugation are $\bar\Psi_{\lambda_b}\bar\vartheta^{-b}$ with $\vartheta=\Psi_\alpha/\Psi_\rho$. As in the exact-row theorem, they are pairwise different. Only the $b=1$ row $x$ can share the type of $v$, and only the $b=-1$ row $y$ the type of $u$. In the first block the residual image in $(v,x)$ is either full or the graph $x=c\cdot v$ of a nonzero linear functional. This follows from surjectivity to $v$ and individually to $x$. In the second block the only possible graph is $y=d\cdot u$ with $d\ne0$. The blocks have independent images by their different characters.

The frame condition is $\det(u,v)\ne0$. With $x\ne0$ prescribed and $y=0$, choose $u\ne0$ in $\ker d$ if the second graph occurs, and any nonzero $u$ otherwise. When the first graph occurs the affine line $c\cdot v=x$ has $r$ elements and does not contain zero. It cannot be the line spanned by $u$. Thus some allowed $v$ is independent of $u$. The case without the first graph is immediate. More generally all prescribed $(x,y)$ with at least one nonzero are possible, by this argument and exchange of the slots. The pair $(0,0)$ fails exactly if both graphs occur and $c,d$ are proportional; in that case both old rows would lie on the same line. All remaining faithful values are free.

Lift this residual choice to $H$. The integral one-digit separation theorem lets us correct all higher angular digits without changing either old row: in each of the two possible colliding blocks the image with old coordinates zero contains $r\mathbf Z_r$, while in the other blocks it is the full line. Across different study primes the joint finite image is the product of its projections: all the target groups of these homomorphisms on $H$ are additive groups of their respective prime powers and have relatively prime orders. This produces a single element of $H$ with the prescribed finite data. It fixes the entire torsion and cyclotomic splitting data in (1). For Frobenius representing its class, the finite-field Kummer isomorphism at the split division prime identifies the invertible two-point frame with generation of $E(\mathbf F_q)/r$. The [ordinary anomalous moment and two-point determinant](../notes/2026-12-12-the-ordinary-anomalous-moment-and-the-two-reductions-of-actual-rational-points.md), equivalently the quadratic-radical frame theorem cited above, gives the gcd in (1) at every requested truncation. This step uses the true ordinary anomalous formula, as these auxiliary primes split the residual division field.

## Bounding the conductor without counting the angular rows

Take $B=F(E_1[M])=F(E[M])$. The degree satisfies $[B:\mathbf Q]\le [F:\mathbf Q]D$ by the split CM Cartan. For each $r$, the conductor-$r$ orbit field $F_1$ is in $B$ because it is cut out by the ratio of the two residual CM characters. A divided row to precision $j_r$ has an actual point representative over $F_1$: use the projection onto the $\lambda_b$-primary completion at the indicated finite precision and the integral descent of its global divisions in the exact-row theorem. Taking an actual representative modulo that prime power suffices for its Kummer reading there. The underlying original algebraic point need not have small height after this step.

Let $L$ contain $B$, $\mu_N$, the indicated division fibers of those representatives, and the residual division fibers of the two old points. Take the normal closure over $\mathbf Q$ of this compositum. Then $L/B$ is abelian. All conjugate representatives are defined over $B$, since $B/\mathbf Q$ is normal and $E_1/\mathbf Q$ has both CM division lines over $F$. The full required torsion is in $B$. Consequently the Kummer contributions for a given $r$ have exponent at most $r^{j_r}$ even after taking the joint field of all conjugate rows. At every place away from $r$ these divisions are unramified, because we arranged good reduction over the fixed base and prime-to-residue-characteristic division is étale. These facts are independent of the number of representatives and of their heights.

For a place $w\mid r$ of $B$ put $h=e(B_w/\mathbf Q_r)$. Every local character coming from the Kummer part at $r$ is trivial on $U_{h j_r+\lfloor h/(r-1)\rfloor+1}$ in the local reciprocity description. In fact for $c=\lfloor h/(r-1)\rfloor+1$, the logarithm identifies $U_c$ with the $c$th power of the maximal ideal, so $U_{c+h j_r}=(U_c)^{r^{j_r}}$. This bounds the joint Kummer conductor including conjugates with no dependence on the rank of its translation group. The cyclotomic extension from $\mu_N$ at $w$ factors through the norm to $\mathbf Q_r$ at modulus $r^{a_r}$. On $U_{h a_r}$ the local norm belongs to $1+r^{a_r}\mathbf Z_r$, by the determinant definition of the norm. Thus for the largest norm $\mathcal Q$ of a character conductor of $L/B$,
$$
                      \log\mathcal Q\ll [B:\mathbf Q]\log(2MN).
$$
Here summing $h f_w\log r$ over $w\mid r$ gives $[B:\mathbf Q]\log r$; outside the indicated primes there is no relative conductor.

For completeness $\log\operatorname{rd}(B)\ll_F\log(2M)$. The extension $B/F$ is abelian and unramified outside the listed $r$. Each $F_v$ over such an $r$ is $\mathbf Q_r$. On inertia only the connected $r$-primary CM line ramifies, by the cyclotomic character up to an unramified twist. Thus the local conductor exponent of every character of $B/F$ at $v\mid r$ is at most $j_r$, and the bound follows from the conductor-discriminant formula. We conclude
$$
    \log |D_B|+\log\mathcal Q+[B:\mathbf Q]\log(2[B:\mathbf Q])
                         \ll_F D\log(2MN).
$$
The conjugacy class obtained from the element of $H$ above meets the abelian subgroup $\operatorname{Gal}(L/B)$ of $\operatorname{Gal}(L/\mathbf Q)$. Apply [Thorner–Zaman, Theorem 1.1 and (1.3)](https://arxiv.org/pdf/1604.01750) with that subgroup to obtain (2). The theorem supplies an unramified rational prime. The fixed old ramification in $F$ excludes the bad rational primes, and the class splits $B$ and $\mu_N$ as required. Ordinary Chebotarev gives the asserted positive density. Choosing a prime of $L$ above the rational prime realizes the selected representative of the conjugacy class and hence fixes all residue labels simultaneously.