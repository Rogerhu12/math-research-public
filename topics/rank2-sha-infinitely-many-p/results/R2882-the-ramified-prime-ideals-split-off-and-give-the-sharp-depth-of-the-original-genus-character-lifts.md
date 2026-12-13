# R2882 — The ramified prime ideals split off and give the sharp depth of the original genus-character lifts

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-ramified-prime-ideals-split-off-and-give-the-sharp-depth-of-the-original-genus-character-lifts.md)。以下保留全部证明正文。

# The ramified prime ideals split off and give the sharp depth of the original genus-character lifts

Let $k=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$ and $p$ be a sufficiently large split prime as in R2878. Write $n=p^m$, $m\ge1$, and choose elementary generators of the strict usual group $B_m$, of orders $p^{a_i}$ ($1\le a_i\le m$). The primes and inverse-character markings in R2878 can be chosen so that the **actual ramified prime ideals** realize the following direct summands. In the notation below $J_b$ is the degree-$p^b$ origin field of the same chosen marking for $m\le b\le 2m$; all these fields are subfields of the single top field $J_{2m}$.
$$
 \bigoplus_{i:\,b\le m+a_i}\langle[\mathfrak Q_{i,b}]\rangle
     \simeq(\mathbf Z/p^b)^{\,\#\{i:b\le m+a_i\}}
                \quad\text{is a direct summand of }\operatorname{Cl}(J_b).
                                                                         \tag{1}
$$
Here $\mathfrak Q_{i,b}$ is the unique prime above the auxiliary $\mathfrak q_i$, and the splitting is provided by actual everywhere-unramified characters. For each full input factor $a_i=m$, in every layer $J_{m+j}$ the order-$p^m$ genus character $\eta_i|_{J_{m+j}}$ admits precisely $j$ further digits in an unramified lift, $0\le j\le m$. In this statement a lift with $s$ further digits is a homomorphism to $\mathbf Z/p^{m+s}$ reducing to the prescribed character in $\mathbf Z/p^m$. No lift with $s>j$ exists, regardless of whether one uses the cochains constructed in R2878.

For a single prime this holds with no new auxiliary ramification beyond the one designated prime and the original bad and wild places. It applies for every large split $p$ and every $m$ even without an extra Tate–Shafarevich class: the two independent rational points already give a full strict factor. For an arbitrary number of prescribed prime ideals one may use a further finite set of tame primes to calibrate the marking as below. All bounds and degrees in (1) stay unchanged.

## Moving the unramified value of the marking

Recall the coefficient characters. The original strict classes have CM character $\psi$. The marking $x$ takes values in $(\mathbf Z/p^{2m})(\psi^{-1})$ and the obstruction dual has character $\theta=\psi^2\bar\psi$. At $\mathfrak q_i$ the chosen arithmetic Frobenius has linear coordinates $(u,u^{-2})$ with $u=1+p^me$, $e$ a unit. The original evaluation table is diagonal with entries $p^{m-a_i}$ times units. All old $\theta$-dual evaluations vanish. Each $\eta_i$ is the base ray character to $\mathbf Z/p^m$, unramified outside $\mathfrak q_i$ and normalized to one on the chosen tame inertia generator $\tau_i$. The marking has $x(\tau_i)=1\bmod p^{2m}$. It follows that every $\mathfrak q_i$ is totally tamely ramified in each $J_b/k$.

At its own prime the restricted $\eta_i$ is unramified in $J_m$. Let $s_i$ be any lift of arithmetic Frobenius there over $k$. At precision $m$ the local $\psi^{-1}$ character is trivial, so the entire local marking is additive. The Frobenius lift corrected by inertia to fix the marked origin is $s_i\tau_i^{-x_m(s_i)}$; its action on the residue field is still arithmetic Frobenius. Consequently
$$
      \eta_i(\mathfrak Q_{i,m})=\eta_i(s_i)-x_m(s_i)
                                      \quad\text{in }\mathbf Z/p^m. \tag{2}
$$
This value is independent of $s_i$ since $\eta_i$ and $x_m$ agree on inertia. For $h\ne i$ the corresponding value is simply $\eta_h(\mathfrak Q_{i,m})=\eta_h(\mathfrak q_i)$. These formulas use Artin reciprocity with the arithmetic Frobenius evaluation convention.

For a single prime, choose any primitive *integral* global mark $x^0$ of inverse character from R2870. Arrange $x^0_m(s_i)=1$ at the same time as the existing Frobenius prescriptions. This follows because $\psi^{-1}$, $\psi$, and $\theta$ are three distinct characters on the tame Cartan at large split $p$. Their translation subgroups separate by the prime-to-$p$ character idempotents used in R2878. The nonzero primitive inverse mark has full residual translation over the linear division field, hence all of $\mathbf Z/p^m$ there. The specified linear element acts trivially on its depth-$m$ coefficient. The scalar lemma, separately on all three weights, shows there is a lift with exactly the requested translation components. Add a multiple of $x^0$ at depth $2m$ to $x$ to give (2) any prescribed value, in particular one. The new marking can be non-strict at an old or wild place. The construction of the unramified central character in R2878 is unaffected: its local correction (8) there uses strictness of the *original* variable class. The marking stays unramified outside the original set and $\mathfrak q_i$.

For arbitrary $t$ the following construction allows independent diagonal values without a constraint $t<p$. First choose $t$ separate auxiliary primes $\mathfrak r_h$ by R2874 at precision $2m$. Its inverse-character marks $z_h$ are strictly zero at all original places and are ramified only at their own $\mathfrak r_h$. In particular each has full inertia translation at that prime over the joint linear field. Thus their joint translation group over the linear field is a full product, also after reduction modulo $n$. At all these primes $\psi(\operatorname{Fr}_{\mathfrak r_h})-1$ and $N\mathfrak r_h-1$ are units. Hence the original classes are locally coboundaries there, local constant $p$-characters are unramified, and the local degree-two constant-coefficient obstruction vanishes.

Choose the main primes $\mathfrak q_i$ successively using the preceding three-weight Chebotarev argument. Prescribe
$$
                  (z_{h,m}(s_i))_{h=1}^t=(\delta_{hi})_{h=1}^t.
$$
For the old dual group used to globalize the first marking at the main primes one may retain the original fixed set $S$. That marking is then unramified at the $\mathfrak r_h$. After adding the $z_h$ no additional ramification is used elsewhere. In choosing $\mathfrak q_i$ require also $\eta_j(\mathfrak q_i)=0$ at all earlier indices $j<i$. The earlier base ray characters can be required to vanish independently: each has full inertia at its own earlier prime, whereas all old linear and translation tests, including the fixed $z_h$, are unramified there. Their joint ray field is therefore disjoint from the other test field. Chebotarev once again supplies positive density at each step.

Start with a global $x$ having the required full inertias at all the $\mathfrak q_i$, as in R2878. Add the multiples of $z_h$ giving each diagonal value in (2) equal to one. This does not change the inertial normalization, original evaluation table or base ray characters. The resulting table
$$
                  \big(\eta_h(\mathfrak Q_{i,m})\big)_{h,i}
$$
is triangular with units on its diagonal. Every principal submatrix is invertible modulo $p$. At the extra $\mathfrak r_h$ the local vanishing and unramified corrections proved above allow (6)–(8) of R2878 to apply with no change at the main primes.

## Characters at each intermediate depth

For each input $y_i$, R2878 constructs a cochain $b_i$ to $\mathbf Z/p^{2m}$ which restricts to an additive character on $J_m$. Its residue modulo $p^m$ is a unit times $p^{m-a_i}\eta_i$ and it is unramified on $J_{2m}$. In the intervening fields it is already unramified at the original old and wild places by the same normalization: the local correction involving $x_m$ is zero on $G_{J_b}$ whenever $b\ge m$. At any extra $\mathfrak r_h$ the residual character is unramified and the coboundary correction for $y_i$ leaves an unramified constant character as above.

On $J_m$ divide the values of $b_i$ by $p^{m-a_i}$ in the cyclic coefficients, obtaining a character $b_i'$ of exponent at most $p^{m+a_i}$. Its residue modulo $p^{a_i}$ is a unit multiple of the corresponding residue of $\eta_i$. At each main prime the original variable $y_i$ is unramified, so even on the base inertia the cochain $b_i$ is additive. Its values on such inertia are divisible by $p^{m-a_i}$ by the specified residue, allowing the same division there. Inertia at a prime of $J_b$ is the kernel of the full order-$p^b$ tame translation. Thus for $m\le b\le m+a_i$ the restriction
$$
                 b_i'|_{G_{J_b}}\bmod p^b
$$
is everywhere unramified: each tame inertia power is a $p^b$th power in the procyclic tame $p$-quotient and its value under an additive character vanishes modulo $p^b$. At the other places unramifiedness was already established. For $b\ge m+a_i$ the entire $b_i'$ is unramified on $J_b$.

The residue degree of $\mathfrak Q_{i,b}$ over $\mathfrak Q_{i,m}$ is one by total ramification. Hence the table of residual evaluations of these new unramified characters on the $\mathfrak Q_{i,b}$ agrees, up to row units, with the preceding triangular genus table modulo $p$. On the subset of indices in (1) the resulting matrix is invertible modulo $p^b$. On the other hand $k=\mathbf Q(\sqrt{-3})$ has class number one, so choose $\pi_i$ generating $\mathfrak q_i$. Total ramification gives the exact ideal identity
$$
                        (\pi_i)\mathcal O_{J_b}
                                    =\mathfrak Q_{i,b}^{p^b}.         \tag{3}
$$
The generators in (1) therefore define a homomorphism from $(\mathbf Z/p^b)^{\#\{i\}}$ into $\operatorname{Cl}(J_b)$. Evaluation against the constructed unramified characters composes with it to the invertible matrix just obtained. Inverting this matrix gives a retraction, proving (1) with the stated prime ideals, including exact orders.

For $a_i=m$, the residue of $b_i'$ equals a unit multiple of the full order-$p^m$ character $\eta_i$. Multiplying by the inverse unit produces a lift of $\eta_i$ to $\mathbf Z/p^b$ for all $m\le b\le2m$. Conversely (2) and residue degree one give $\eta_i(\mathfrak Q_{i,b})=1$. Any lift of $\eta_i$ to $\mathbf Z/p^{m+s}$ takes a unit value on this ideal class and therefore requires its order to be at least $p^{m+s}$. Identity (3) gives $m+s\le b$. This independently bounds all possible lifts and proves the asserted exact depth. For a shorter input the same argument on $\eta_i\bmod p^{a_i}$ gives the exact possible lift up to exponent $p^b$ throughout $m\le b\le m+a_i$.

Finally the prime classes at successive layers satisfy extension of ideals $[\mathfrak Q_{i,b}]\mapsto p[\mathfrak Q_{i,b+1}]$ and norm $[\mathfrak Q_{i,b+1}]\mapsto[\mathfrak Q_{i,b}]$, again by total ramification and residue degree one. Thus these are directly tracked cyclic summands throughout their asserted range, without choosing abstract identifications of class groups.

The ideal identity (3) gives an absolute upper bound on the possible genus lifts, and the constructed classes attain that bound. At rank two it is already attained for one old strict rational direction. The calculation therefore does not separate an extra usual direction by the depth of a single primitive genus character once one old direction has unit evaluation.

- [R2870, primitive integral inverse-character markings](../notes/2026-12-13-inverse-translation-markings-put-all-strict-usual-classes-in-one-ordinary-class-group-of-pure-prime-power-degree.md).
- [R2874, independent tame primes for calibration](../notes/2026-12-13-one-inert-auxiliary-prime-for-an-inverse-marking-and-exact-class-group-coinvariants-at-every-finite-depth.md).
- [R2878, Bockstein lifts and the original evaluation table](../notes/2026-12-13-the-bockstein-of-a-tame-genus-character-raises-the-orders-of-all-strict-usual-factors-in-one-degree-p-to-the-two-m-field.md).
