# No Eisenstein constituent at the single nonsplit-normalizer level

**Proved.** Let $p\ge7$, let $X=X_{\mathrm{ns}}^+(p)/\mathbf Q$, and let $J_X=\operatorname{Jac}(X)$. There is no characteristic-zero cuspidal Hecke eigensystem occurring in $J_X$ with a coefficient prime $\mathfrak p\mid p$ such that
$$
                       a_\ell\equiv1+\ell\pmod{\mathfrak p}
                         \quad\text{for almost all primes }\ell.
                                                                  \tag{1}
$$
Consequently the Eisenstein localization at these residual eigenvalues of the entire $2$-old Tate module of
$$
                    J=\operatorname{Jac}
                     \bigl(X_{\mathrm{ns}}^+(p)\times_{X(1)}X_0(2)\bigr)
$$
is zero. The fibre product is normalized throughout.

The proof handles all local types occurring at the nonsplit-normalizer level. It does not assume that an Eisenstein system already has the fundamental cuspidal type found in the earlier binary detection theorem.

## 1. A hypothetical eigensystem and its residual representation

Suppose $f$ supplies (1), with coefficient field $K$ and residue field
$\kappa=\mathcal O_K/\mathfrak p$. Let $A_f$ denote its $\mathrm{GL}_2$-type abelian factor, up to rational isogeny. Its central character is trivial and its automorphic representation is unramified away from $p$.

By Čebotarev and Brauer–Nesbitt, (1) and the determinant of the weight-two representation give
$$
                         \bar\rho_{f,\mathfrak p}^{\,ss}
                                      =1\oplus\chi_p,             \tag{2}
$$
where $\chi_p$ is the mod-$p$ cyclotomic character.

At $p$, the principal congruence subgroup has invariant vectors, and its finite $\mathrm{GL}_2(\mathbf F_p)$-module has a nonzero invariant under the nonsplit normalizer. The depth-zero classification leaves principal series, special representations and depth-zero supercuspidal representations. The local type description and its Galois correspondence are recalled in Loeffler–Weinstein, §§2–3. The case unramified also at $p$ would give a weight-two level-one form, which does not exist.

## 2. Principal series and the normalizer reflection

In the principal-series case the two unit characters are $\chi,\chi^{-1}$, where $\chi$ is a character of $\mathbf F_p^\times$. The principal congruence invariants form
$$
               V=\operatorname{Ind}_{B(\mathbf F_p)}^{\mathrm{GL}_2(\mathbf F_p)}
                                    (\chi\otimes\chi^{-1}).       \tag{3}
$$
This description includes the possibility that the two unit characters coincide.

Identify the two-dimensional vector space with $\mathbf F_{p^2}$, and write $T=\mathbf F_{p^2}^\times$. The quotient $T/\mathbf F_p^\times$ acts simply transitively on the lines. The inducing character is trivial on central scalars. Hence $V^T$ is one-dimensional and evaluation at the line $\mathbf F_p\cdot1$ is an isomorphism on it.

Choose a trace-zero element $\xi$ as the second basis vector. The reflection $s(z)=z^p$ fixes that line and has matrix
$$
                           \begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$
Its action on $V^T$ is $\chi(-1)$. Thus normalizer invariance forces
$$
                       \chi(-1)=1,\qquad
                              \operatorname{ord}(\chi)\mid(p-1)/2.
                                                                  \tag{4}
$$
The local parameter has zero monodromy. The inertia characters on the prime-to-$p$ Tate modules are killed after the totally tamely ramified extension
$$
                 U=\mathbf Q_p(p^{1/e}),\qquad e=(p-1)/2.         \tag{5}
$$
The Néron–Ogg–Shafarevich criterion gives good reduction there. Coefficient conjugation preserves the orders, so (5) works for the whole abelian variety $A_f$.

## 3. The cuspidal and special cases

In the depth-zero cuspidal case the inertial characters are $\theta,\theta^p$, for a regular character of $\mathbf F_{p^2}^\times$. Trivial central character implies $\theta|_{\mathbf F_p^\times}=1$, so their orders divide $p+1$. Monodromy is again zero. In this case choose
$$
                          U=\mathbf Q_p(p^{1/(p+1)}).
                                                                  \tag{6}
$$
The entire $A_f$ has good reduction over $U$.

An unramified twist of Steinberg has finite invariant module $\operatorname{St}$, which is the permutation representation on $\mathbf P^1(\mathbf F_p)$ modulo its constant subrepresentation. Its $T$-invariants vanish by transitivity and exactness of invariants in characteristic zero.

A ramified twist of Steinberg with trivial central character is tamely quadratic. Removing the quadratic character gives semistable toric reduction, split after an unramified extension. The torus-period sequence makes the semisimplified inertia characters on the mod-$p$ representation equal to $1,\chi_p$. Restoring the ramified quadratic twist gives
$$
                  \chi_p^{(p-1)/2},\quad\chi_p^{(p+1)/2}.
$$
For $p>3$ these are incompatible with (2). This excludes the special case. The two potentially good cases (5) and (6) are all that remain.

Notice that both of their chosen ramification indices are prime to $p$ and satisfy
$$
                          \mu_p(U)=\{1\}.                        \tag{7}
$$
Indeed $\mathbf Q_p(\mu_p)$ has ramification index $p-1$, which divides neither $(p-1)/2$ nor $p+1$ for $p>3$.

## 4. Orienting the isogeny lattice

We may replace $A_f$ by a $\mathbf Q$-isogenous $B$ with integral $\mathcal O_K$-action. Choose its local stable lattice at $\mathfrak p$ so that
$$
     0\longrightarrow C=\kappa
       \longrightarrow G=B[\mathfrak p]
       \longrightarrow\kappa(1)\longrightarrow0                 \tag{8}
$$
has constant submodule.

Here is the elementary lattice change if the initial submodule has cyclotomic character. If $\Lambda$ is the initial lattice and
$W\subset\Lambda/\mathfrak p\Lambda$ is that line, replace it by
$$
           \Lambda'=\{x\in\Lambda:
                             x\bmod\mathfrak p\Lambda\in W\}.
$$
Then $\mathfrak p\Lambda/\mathfrak p\Lambda'$ is a subline of
$\Lambda'/\mathfrak p\Lambda'$ and is isomorphic to the old constant quotient
$\Lambda/\Lambda'$. Only this local lattice is changed. The standard correspondence between Galois-stable lattices and rational isogenies realizes the change.

Choose $u\in\mathcal O_K$ with
$$
 v_{\mathfrak p}(u)=1,\qquad
 v_{\mathfrak p'}(u)=0\quad
                    (\mathfrak p'\mid p,\ \mathfrak p'\ne\mathfrak p).
                                                                  \tag{9}
$$
Such a choice follows by approximation, without requiring a principal ideal $\mathfrak p$. The $p$-primary part of $B[u]$ is $G$. The $p$-primary Kummer map for $u$ injects the corresponding localization of
$B(\mathbf Q)/uB(\mathbf Q)$ into the $G$-Selmer group. Its $\kappa$-dimension is at least one, since $B(\mathbf Q)[\mathfrak p]$ contains $C$. For a finite module over the local discrete valuation ring, the dimensions of the uniformizer socle and of the reduction modulo that uniformizer coincide.

We will prove that this Selmer group is zero, contradicting this rational torsion.

## 5. The multiplicative projection is an everywhere-unit class

Let $z$ be a Selmer element. At every $q\ne p$, the variety $B$ has good reduction. The $p$-primary isogeny kernel is finite étale, and its local Kummer image is unramified. Its image in
$H^1(\mathbf Q_q,\kappa(1))$ is therefore a unit class.

At $p$ pass to $U$ from (5) or (6). The good abelian scheme gives a finite flat model $\mathcal G$ of $G$ and a flat local Kummer class. Let $\mathcal C$ be the finite flat closure of $C$, and let
$\mathcal Q=\mathcal G/\mathcal C$. The generic fibre of $\mathcal Q$ is $\kappa(1)$.

There is a morphism
$$
                         \mathcal Q\longrightarrow
                                      \mu_p\otimes_{\mathbf F_p}\kappa
                                                                  \tag{10}
$$
inducing this identification on generic fibres. To construct it, Cartier-dualize. The constant generic sections of $\mathcal Q^D$ extend uniquely to sections over the discrete valuation ring by properness. They define a morphism from the constant group to $\mathcal Q^D$. Cartier duality gives (10).

It follows that the multiplicative projection of $z$ over $U$ is represented by a unit. Valuations on restriction multiply by $e(U/\mathbf Q_p)$, which is prime to $p$, so it is a unit class already over $\mathbf Q_p$.

The global multiplicative projection of $z$ is consequently an everywhere-unit class in
$$
                  (\mathbf Q^\times/\mathbf Q^{\times p})
                                        \otimes_{\mathbf F_p}\kappa.
$$
This group has no nonzero everywhere-unit class, since the ordinary units of $\mathbf Q$ are $\{\pm1\}$ and $p$ is odd. Thus $z$ comes from a character
$$
                         c\in H^1(\mathbf Q,C)
                               =\operatorname{Hom}(G_{\mathbf Q},\kappa).
                                                                  \tag{11}
$$
The lift is unique because $H^0(\mathbf Q,\kappa(1))=0$.

At every $q\ne p$, all three coefficient modules in (8) are unramified. The map on inertia invariants from $G$ to $\kappa(1)$ is surjective, and therefore
$H^1(I_q,C)\to H^1(I_q,G)$ is injective. Since the Selmer class is unramified, $c$ is unramified there.

## 6. The constant kernel is also unramified at p

The flat $\mathcal Q$-torsor associated with the image of $z$ over $\mathcal O_U$ has a generic section. Properness extends the section, so this flat torsor is trivial. The flat $\mathcal G$-torsor lifts to an $\mathcal C$-torsor. By (7), its generic class is exactly $c|_{G_U}$.

If $c$ ramifies at $p$, choose an $\mathbf F_p$-linear coordinate
$\kappa\to\mathbf F_p$ which is nonzero on its ramified image. Quotient $\mathcal C$ by the closure of the kernel of this coordinate and push out the torsor. This gives a rank-$p$ finite flat group scheme with constant generic fibre, and a flat torsor whose generic field is a ramified cyclic degree-$p$ extension of $U$.

The Tate–Oort classification describes the group algebra, after choosing a generator of its invertible module over the local ring, as
$$
                         \mathcal O_U[X]/(X^p-aX),
                 \qquad0\le v_U(a)\le e(U/\mathbf Q_p).           \tag{12}
$$
The generic fibre is constant, so its nonzero points give a $(p-1)$st root of $a$ in $U$. Consequently
$$
                              (p-1)\mid v_U(a).                  \tag{13}
$$
The algebra discriminant has valuation $p\,v_U(a)$. Its flat torsor has the same discriminant ideal, as is seen on a faithfully flat cover trivializing the torsor.

In the principal-series case, $e=(p-1)/2<p-1$. Equations (12) and (13) give $v_U(a)=0$, so the group scheme and its torsor are étale. This contradicts ramification.

In the cuspidal case, $e=p+1$ and (13) gives $v_U(a)\le p-1$. Thus the torsor's integral algebra has discriminant valuation at most $p(p-1)$. On the other hand, the chosen ramified coordinate of (11) defines a cyclic degree-$p$ extension of $\mathbf Q_p$ with lower ramification break $b\ge1$. After a totally tame base change of degree $e$, its different exponent is
$$
                        (p-1)(eb+1)
                             \ge(p-1)(p+2)>p(p-1).               \tag{14}
$$
The formula follows directly from the two different towers. The integral closure has discriminant dividing that of every integral order for its generic field, so (14) contradicts the preceding upper bound.

This proves that $c$ is unramified at $p$ as well. An everywhere unramified odd-order character over $\mathbf Q$ is zero, by the triviality of its class group and the absence of odd-order ramification at the real place. Thus $z=0$. The Selmer group vanishes, contradicting §4.

## 7. The full old localization

Every characteristic-zero constituent of the $2$-old subvariety of $J$ comes from $J_X$. The theorem excludes every prime above $p$ of such a constituent with residual good-prime traces $1+\ell$.

The relevant integral Hecke algebra is finite and torsion-free over $\mathbf Z_p$ inside its characteristic-zero product. A nonzero old localization would have a characteristic-zero specialization above its maximal ideal. This would be one of the excluded constituents. Hence the entire localized old Tate module vanishes.

This assertion concerns the old subvariety itself and all of its isogenous models. It does not assert that a chosen integral old-new decomposition of the full Jacobian is a direct product.

## Sources

* D. Loeffler and J. Weinstein, *On the computation of local components of a newform* (2012), Mathematics of Computation 81, 1179–1200, §§2–3, especially Table 1 and §3.3. [Published paper](https://wrap.warwick.ac.uk/id/eprint/43666/1/WRAP_Loeffler_S0025-5718-2011-02530-5.pdf).
* B. Conrad, F. Diamond and R. Taylor, *Modularity of certain potentially Barsotti–Tate Galois representations* (1999), Journal of the American Mathematical Society 12, 521–567, §3.1 for tame local types. [Authors' paper](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf).
* J. Tate and F. Oort, *Group schemes of prime order* (1970), Annales scientifiques de l'École Normale Supérieure, fourth series 3, 1–21, Theorem 2. [Published paper](https://www.numdam.org/item/ASENS_1970_4_3_1_1_0.pdf).
* The finite-flat local argument is compatible with
[the localized class-group rank bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md), whose proof also fixes the isogeny and Kummer conventions used here.
