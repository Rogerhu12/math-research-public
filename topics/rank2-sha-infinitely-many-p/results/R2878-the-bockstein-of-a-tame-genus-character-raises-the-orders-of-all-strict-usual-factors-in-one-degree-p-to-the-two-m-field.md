# R2878 — The Bockstein of a tame genus character raises the orders of all strict usual factors in one degree-$p^{2m}$ field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-bockstein-of-a-tame-genus-character-raises-the-orders-of-all-strict-usual-factors-in-one-degree-p-to-the-two-m-field.md)。以下保留全部证明正文。

# The Bockstein of a tame genus character raises the orders of all strict usual factors in one degree-$p^{2m}$ field

Keep $k=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, a sufficiently large good split $p$, and one ordinary CM character $\psi$ as in R2874. Fix $n=p^m$, write $R=\mathbf Z/n$ and $\widetilde R=\mathbf Z/n^2$. Put $S=\{v\mid 2\cdot3\cdot5\cdot p\}\cup\{v\mid\infty\}$. Write $B_m\subset H^1(G_{k,S},R(\psi))$ for the faithful one-slot image of the entire rational usual $n$-Selmer group strict at $p$. The type of $B_m$ dominates that of $R\oplus\Sha(E/\mathbf Q)[n]$. Choose elementary divisors
$$
                  B_m=\bigoplus_{i=1}^t\langle y_i\rangle,\qquad
                             |y_i|=p^{a_i},\quad a_i\ge1.
$$

There are distinct auxiliary primes $\mathfrak q_1,\ldots,\mathfrak q_t$, a single inverse-character affine field $J/k$ of degree $p^{2m}$, and explicitly specified genus characters $\eta_i$ of $k$ of order $p^m$, each unramified outside its own $\mathfrak q_i$, such that
$$
                   \operatorname{Cl}(J)\twoheadrightarrow
                         \bigoplus_{i=1}^t\mathbf Z/p^{m+a_i}.       \tag{1}
$$
More precisely, for every $i$ there is an unramified additive character of $J$ of order $p^{m+a_i}$ whose reduction modulo $p^{a_i}$ is a unit multiple of $\eta_i|_J\bmod p^{a_i}$. Those characters are jointly independent. Thus the order gain by $p^m$ applies even to an original finite elementary factor shorter than $p^m$. The ray characters are specified by the auxiliary primes and a choice of tame generators. The whole comparison takes place over a field of degree independent of $t$.

There is also a density statement at any fixed precision. Among the eligible single auxiliary primes described below with fixed linear Frobenius and all required old dual evaluations zero, the original evaluation on $B_m$ is uniformly distributed in $\operatorname{Hom}(B_m,R)$, modulo arithmetic conjugation. In particular the relative density where its image contains an element of order at least $p^j$ is
$$
        1-p^{-\sum_i\max(0,a_i-j+1)}\qquad (1\le j\le m).           \tag{2}
$$
On that set a character of order at least $p^{m+j}$ occurs over the single-prime field, with its bottom digits given by the indicated tame genus character. At $m=1$ the guaranteed $p$-divisibility of the genus character has relative density at least $1-p^{-\dim B_1}$. This is a lower bound for its *actual* divisibility; other unramified lifts on the field are possible.

## Selecting the primes and the markings

Work in the joint $\widetilde R$-division field of both CM characters, whose group over $k$ is the full product of the two unit groups by ordinary local CM inertia. Fix $u=1+n e\in\widetilde R^\times$ with $e$ a unit and specify linear Frobenius
$$
                     (\psi,\bar\psi)=(u,u^{-2}).                    \tag{3}
$$
Then $N\mathfrak q=\varepsilon(\operatorname{Fr}_{\mathfrak q})\equiv u^{-1}\bmod n^2$, so $v_p(N\mathfrak q-1)=m$. Write $c_{\mathfrak q}=(N\mathfrak q-1)/n\bmod n$, a unit. The primes split in the entire mod-$n$ CM torsion field. At precision $n^2$ the Cartier dual to $D=\widetilde R(\psi^{-1})$ is $\widetilde R(\theta)$ for $\theta=\psi^2\bar\psi$, and $\theta$ is exactly one on (3).

Choose a finite generating set of $H^1(G_{k,S},\widetilde R(\theta))$. Adjoin its cocycles together with the $y_i$ to the joint linear field. In the latter tuple one may take the original elementary generators at their own precisions and embed them back into $R(\psi)$ by multiplication by $p^{m-a_i}$ in compatible bases. The reduction at individual precision is independent by the socle argument and injectivity of change of coefficients. Alternatively use that global residual invariants of the CM line vanish and that the elementary socle generators in $B_m$ are independent. Over the larger linear field the translation image in these original slots is the whole $\operatorname{Hom}(B_m,R)$: the nonidentity central scalar gives restriction injectivity, residual independence gives all coordinates at precision $p$, and Nakayama gives the mixed-precision product.

The two translation types $\psi$ and $\theta$ are different on the tame Cartan. For example the tame scalar pair $(1,v)$ with Teichmüller $v\ne1\bmod p$ acts trivially on the first and by $v$ on the second. The corresponding prime-to-$p$ idempotents separate these two products integrally at all precisions. Thus the translation subgroup of the joint extension is the product of its projections to these two types. The vector of cocycles modulo their joint translation subgroup is a cocycle of the abelian linear group. Its $H^1$ is zero on both weights by a central unit scalar differing from one. Its value on (3) is therefore zero, since (3) acts as the identity on both sets of actual coefficients. It follows that above (3) every original translation occurs with all the old $\theta$ translations zero.

Chebotarev now allows us to choose distinct $\mathfrak q_i$ with local evaluations, after fixing suitable Frobenius representatives and bases,
$$
       y_j(\operatorname{Fr}_{\mathfrak q_i})
                       =\delta_{ij}p^{m-a_i}\quad\text{in }R,       \tag{4}
$$
and zero on all the old dual classes at every $\mathfrak q_i$. The value of any original class at these primes is defined on cohomology since $\psi=1\bmod n$ there. Changing the chosen prime in a linear splitting field changes values by a common unit, which has no effect on the conclusions. More generally conditioning on (3) and neutral old dual translations, all elements in the original translation product have equal counting mass. A property stable under multiplication by arithmetic units is a union of conjugacy classes, so Chebotarev gives precisely this relative distribution. The proportion of values of order less than $p^j$ is $\prod_i p^{-\max(0,a_i-j+1)}$. This proves (2).

For any such list of primes the comparison of local conditions of R2874 produces $x\in H^1(k,\widetilde R(\psi^{-1}))$ strict at $S$, unramified away from $S$ and the indicated primes, with
$$
                             x(\tau_i)=1\quad\text{in }\widetilde R \tag{5}
$$
for normalized generators $\tau_i$ of the tame $p$-inertias. To recall the argument, the image of local restriction in the sum of singular quotients is the annihilator of the old dual Selmer group. It fills all these lines since all old dual evaluations vanish there. Each singular quotient is $\widetilde R$ since $\psi^{-1}(\operatorname{Fr}_{\mathfrak q_i})=N\mathfrak q_i\bmod n^2$. A local unramified value of this marking need not be zero; (5) is the prescribed singular value. The full inertia translation makes the affine group $\widetilde R\rtimes\widetilde R^\times$. Let $J$ be its origin field, of degree $n^2$. At every $\mathfrak q_i$ the inertia acts transitively on that fiber: $J/k$ is totally tamely ramified there. As before $J$ is disjoint from all abelian Galois extensions of $k$, by the abelianization of the affine group and the full linear complement in its point stabilizer.

Class field theory of the fixed imaginary quadratic field supplies the $\eta_i:G_k\to R$ unramified away from $\mathfrak q_i$ with $\eta_i(\tau_i)=1$. Indeed the global unit group and class number have order prime to $p$, and the $p$-part of $\kappa(\mathfrak q_i)^\times$ has order exactly $n$. Hence the $p$-primary part of this ray group is cyclic of order $n$ and is entirely tame inertia. The characters on different primes are independent. Their restrictions to $J$ remain independent since its intersection with the abelian compositum is $k$. Each restriction is unramified even at $\mathfrak q_i$, since the inertia there has already been absorbed by $J$.

## The integral central carry and its sign

Use arithmetic Frobenius, the relation $s\tau s^{-1}=\tau^{N\mathfrak q}$, and the commutator $[s,\tau]=s\tau s^{-1}\tau^{-1}$. For a chosen original $y\in B_m$ seek a global cochain $z:G_{k,S'}\to\widetilde R$, where $S'=S\cup\{\mathfrak q_i\}$, satisfying
$$
   z(gh)=z(g)+z(h)+n\langle x_m(g),g y(h)\rangle,\qquad
   z\bmod n=\sum_i\lambda_i\eta_i,\quad \lambda_i\in R.             \tag{6}
$$
Here $x_m$ is the reduction of the single marking (5), paired with the original character by multiplication. The obstruction to (6) belongs to $H^2(G_{k,S'},R)$. It is the sum of the cup defect and the Bockstein for $0\to R\xrightarrow{n}\widetilde R\to R\to0$ applied to the prescribed residue, with conventions fixed by (6).

In this group global vanishing is detected locally, and the only possible local components are at the new primes. Indeed the kernel is dual to the everywhere strictly locally zero subgroup of $H^1(G_{k,S'},\mu_n)$. A Kummer representative for such a class has all valuations divisible by $n$, including at $S'$, and is therefore a global $n$th power times a global unit since $p$ does not divide the fixed class number. The finite unit group is $n$-divisible at these $p$. Thus the kernel is zero. At fixed old places and at the split $p$-places $H^2(k_v,R)=0$ by local duality and the absence of $\mu_p$ there. At each $\mathfrak q_i$ it is cyclic of order $n$.

At $\mathfrak q_i$ the original $y$ is unramified, and the two linear characters in (6) are trivial at precision $n$. Writing $s_i$ for local Frobenius, the central coordinate of $[s_i,\tau_i]$ in (6) is $-n x_m(\tau_i)y(s_i)=-n y(s_i)$. Since $y(\tau_i)=0$, the coordinate of $\tau_i^{N\mathfrak q_i-1}$ is $(N\mathfrak q_i-1)z(\tau_i)=n c_{\mathfrak q_i}\lambda_i\bmod n^2$. Thus the required coefficient is
$$
                       \lambda_i=-c_{\mathfrak q_i}^{-1} y(s_i).
                                                                         \tag{7}
$$
Conversely this relation suffices locally. One may assign any central lifts of the required residue to Frobenius and tame inertia, and the sole tame pro-$p$ Frobenius relation holds by (7); the prime-to-$p$ parts give no further condition. Equivalently the local Bockstein of the primitive tame character generates $H^2(k_{\mathfrak q_i},R)$ since a character nonzero on the full residual inertia of order $n$ has no lift through the next $n$ digits. Contributions of $\eta_j$ for $j\ne i$ are unramified here and have zero Bockstein locally. Since global restriction has zero kernel, (7) proves the existence of (6).

Over $G_J$ the cocycle $x_m$ vanishes pointwise by the chosen origin. Thus $z|_{G_J}$ is an actual homomorphism to $\widetilde R$. At $\mathfrak q_i$ the restriction of $z$ to inertia is additive already, since $y$ was unramified. It kills inertia of $J$ since (5) makes that subgroup the kernel of a full cyclic tame quotient of order $n^2$. At the other places outside $S$ it is unramified. We give the normalization at $S$ to ensure that the resulting character is everywhere unramified. At finite $v\in S$ choose a primitive $t$ for the strict local $y$, so that $y(g)=gt-t$. The additive local character is
$$
                    z(g)-n\langle x_m(g),gt\rangle .                \tag{8}
$$
Indeed $d(g\mapsto\langle x_m(g),gt\rangle)(g,h)$ in the convention $f(gh)-f(g)-f(h)$ is $\langle x_m(g),g(ht-t)\rangle$. Its multiple $n$ cancels the defect in (6). Formula (8) has the same restriction as $z$ on $G_J$, and its residue modulo $n$ is still the unramified-at-$S$ sum of the $\eta_i$. At old fixed places its inertia is trivial, since there are no constant tame $p$-characters. At the two $p$-places its restrictions to local units take values in $n\widetilde R$. Global characters to $R$ unramified outside $p$ realize arbitrary such two unit components, by class field theory and the finite units and class number of $k$. Subtract $n$ times the corresponding global character from $z$. This preserves (6) and makes the restriction to $J$ unramified also at the two old wild places. Consequently the normalized $z$ gives a character of the ordinary class group of $J$ with the stated residue.

## Depth, independence and transfer

Apply (6) to $y_i$ using (4). Its residue is $p^{m-a_i}$ times a unit times $\eta_i|_J$. Every value of $z|_J$ is divisible by $p^{m-a_i}$ in $\widetilde R$. Dividing the character by $p^{m-a_i}$ in these cyclic coefficients gives a character to $\mathbf Z/p^{m+a_i}$ with the required nonzero primitive residue modulo $p^{a_i}$. It has the full stated order. The socle characters of these $t$ cyclic groups of characters are the distinct $\eta_i|_J\bmod p$ up to units, so independence follows by the finite-module socle test. Dual evaluation gives (1). With a single $\mathfrak q$ the same argument for $y$ of maximal local order proves the assertion following (2).

There is also a specific noncapitulation consequence. Let $J_m$ be the intermediate origin field for the reduction of the marking modulo $n$. Its relative index in $J$ is $n$. The cochain $z$ in (6) is a genuine character already over $J_m$ because $x_m$ is zero there, although it may ramify at the new primes at that intermediate level. The corestriction of the everywhere unramified $z|_J$ to $J_m$ is $n z|_{J_m}$, and hence corresponds, in $n\widetilde R=R$, to $\sum\lambda_i\eta_i|_{J_m}$. By reciprocity this means every class of $\operatorname{Cl}(J_m)$ detected by this explicit genus combination stays nonprincipal upon extension to $J$. This follows by evaluating the higher unramified character on the extended ideal. It describes transfer in the particular affine field, without imposing a principalization hypothesis.

R2874 used one prime inert in the whole scalar field and thus invisible to the original residual evaluations. Here the new primes split at the original precision and the rational evaluation matrix is prescribed. The nonzero local cup itself is used in (7). The existence of the higher tame inertia in $J$ is what converts its Bockstein correction into an ordinary ideal class character. The conclusion concerns divisibility of specified genus characters; an upper bound, independent of the original evaluations, excluding these lifts for infinitely many study primes is still needed to resolve the original finiteness problem.

- [R2870, faithful inverse markings](../notes/2026-12-13-inverse-translation-markings-put-all-strict-usual-classes-in-one-ordinary-class-group-of-pure-prime-power-degree.md).
- [R2874, tame inverse markings and separation of the dual translations](../notes/2026-12-13-one-inert-auxiliary-prime-for-an-inverse-marking-and-exact-class-group-coinvariants-at-every-finite-depth.md).
