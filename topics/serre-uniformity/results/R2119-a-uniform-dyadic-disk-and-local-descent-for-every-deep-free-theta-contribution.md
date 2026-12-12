# A fixed dyadic disk for the individual marks and descent at all split primes

Continue the [nearest-target theorem](R2119-one-local-hyperelliptic-target-for-each-deep-excess-of-a-free-mark.md) with $p$ sufficiently large, retaining all its hypotheses. Suppose first that $2$ splits completely in $F$. At a place over two reorder the Legendre frame so that the parameter $\lambda_0$ of the actual source satisfies $v_2(\lambda_0)>0$. Transport the labels along with this reordering. This is possible since all three nonzero two-torsion points are rational over $\mathbf Q_2$ and the residue field has two elements. The absence of a true pole at two and the Legendre formula imply
$$
                        1\le v_2(\lambda_0)\le 4 .
$$

**Theorem (proved).** There is an absolute integer $a>4$ such that in the open disk $v_2(\lambda-\lambda_0)>a$ the oriented operator extends on a single analytic sheet of the Legendre family. Forget the extra eight-frame, retaining the full two-frame. For each mark one has
$$
 v_2(W_m(P))=c_m+\sum_{x}e_m(x)
                         \big(v_2(\lambda_0-\lambda_x)-a\big),
       \qquad -C\le c_m\ll p^2\log(2p).                         \tag{1}
$$
Here the zeros on this sheet appear just once with their characteristic-zero orders, and distinct points have distinct $\lambda_x$.

For every free mark extend the definition of $b_v$ in the nearest-target theorem to places over two when completely split, using these zeros, again keeping only a unique closest smooth hyperelliptic target and using the **unshifted** distance times its order. Then at every place contributing a nonzero term, including at two, $\lambda_{x_v}, j_{x_v}\in\mathbf Q_q$. One has
$$
  \sum_{q\ {\rm completely\ split\ in}\ F}\ \sum_{v\mid q}d_v b_v\log q
       =2H+O\big(\delta_pH+p^2\sqrt{(H+1)\log(2p)}+p^4\log(2p)\big).
                                                                    \tag{2}
$$
The assertion about product specializations and the collision set in the earlier theorem is still restricted to odd primes.

## 1. A disk independent of the odd level

The subset $1\le v_2(\lambda)\le4$ of $\mathbf Q_2$ is compact and consists of potentially good Legendre parameters. At each centre choose a change of Weierstrass variables over a finite extension giving good reduction. Apply the very same change of variables to the variable Legendre equation. The new coefficients are polynomials in $\lambda$ over that field. On writing $\lambda=\lambda_{\rm centre}+2^b z$ with $b$ sufficiently large, they become integral polynomials in $z$ constant modulo the maximal ideal, with unit discriminant modulo that ideal. This gives good reduction over the associated formal disk. Take a finite subcover by such open disks and take $a>4$ larger than all the exponents. The same construction then works centred at every $\lambda_0$ under consideration with $\lambda=\lambda_0+2^a z$. All these assertions hold geometrically on $|z|_2<1$, including after ramified extension.

Over the complete local ring $\mathcal O[[z]]$ of such a good equation, the choice of the operator on $p$-torsion is finite étale. After a finite coefficient extension it therefore extends uniquely from the prescribed value at $z=0$, by henselianity and finite étaleness at that centre. A quadratic twist used in passing to the Legendre equation acts by scalars and has no effect. The generic analytic section so obtained is invariant under local Galois: each conjugate gives a section on the same disk agreeing at the centre since the Cartan sign is trivial. Two such sections of a finite étale cover agree on an open and closed locus, and the disk is connected.

Over characteristic zero the Legendre frame and this operator suffice for the individual functions $W_m$ by §2 of the nearest-target theorem. They are regular there, since the graph isogeny has invertible degree in characteristic zero and the source discriminant does not vanish. Thus each function gives a convergent power series in $z$ on the open unit disk, over a finite extension. There is no assumption that the full two-frame extends as an étale frame in characteristic two. The [potentially good bound](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md) gives $v_2(W_m)\ge-C$ at **every** geometric algebraic local argument in the disk. The same bound holds coefficientwise: on every smaller closed disk of rational valuation radius the Gauss norm is obtained at an algebraic local argument, by reducing the finitely many extremal terms over the infinite geometric residue field. Let those radii tend to one.

The coefficients lie in a discretely valued field and the series is nonzero. Extract a scalar whose valuation $c_m$ is their minimum and apply Weierstrass preparation in $\mathcal O[[z]]$. The roots are precisely the zeros of the regular algebraic function on the chosen sheet in this disk. The unramified parameter in characteristic zero is $\lambda$, so their orders are the orders on the eight-level cover as well. This proves (1) except for the upper bound. In particular $c_m$ bounds the valuation from below throughout this disk.

## 2. A rational test point in every disk

Choose a positive integer $L$ congruent to $\lambda_0$ modulo $2^{a+1}$ and to $2$ modulo $p$, avoiding every $\lambda_x$ of a horizontal target for all the labels and all orderings. One can take $2\le L\ll p^3$ by the Chinese remainder theorem and the $O(p^2)$ count in the [total-height theorem](R2119-a-small-total-height-and-a-uniform-collision-set-for-all-horizontal-theta-targets.md). Take all geometric points with Legendre value $L$ and all marks on the full cover, including the pairing components. This Galois-stable list has $O(p^2)$ entries, contains no zero and includes the present sheet's evaluations.

Here $h(j(L))\ll\log(2p)$ and $j(L)$ is integral at $2,p$. The individual height of each $W$ on this list is $O(\log(2p))$ by (3), (4) and the potential good bound of the [pairwise height theorem](R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks.md). At every remaining denominator prime it suffices to use the lower valuation inequality of (4). The sum of the positive dyadic valuations in this list times $\log 2$ is bounded by the sum of the heights, by grouping conjugates with their local degrees. This bounds $c_m$ from above and finishes (1).

## 3. The nearest term

The shifted distances in (1) are positive. Take a nearest zero if one exists. Every other distance is at most $v_2(\lambda_x-\lambda_y)$ for the nearest zero $x$ and the other zero $y$, and in a tie the nearest term has the same bound with another tied zero. All these costs, with the absolute order bound $M$, are $O(p^4\log(2p))$ by (2) of the nearest-target theorem. There one may include every ordering of the two-frame, increasing the bound by at most a fixed factor. Forgetting the extra eight-frame can only remove repetitions. If the unique nearest target is a product, some other mark $n$ vanishes there. By (1) for both marks the shifted distance is at most
$$
                 C+\min(v_2(W_m(P))^+,v_2(W_n(P))^+).
$$
The pairwise bound summed over the other marks pays for these terms. Restoring the unshifted distance for the single retained term costs at most $aM$ at the place. Taking a positive part in (1) changes the value by at most $C$. If the nearest zero is unique, invariance of the sheet, the frame, the label and the distance under local Galois forces $\lambda_x\in\mathbf Q_2$. The rational $j$ formula gives the same for $j_x$. Substituting these estimates for $D_2(m)$ in (1) of the nearest-target theorem proves (2), with no change needed if two does not split completely.
