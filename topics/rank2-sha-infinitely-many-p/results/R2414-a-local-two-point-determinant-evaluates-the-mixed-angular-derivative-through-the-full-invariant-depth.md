# R2414 — A local two-point determinant evaluates the mixed angular derivative through the full invariant depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-local-two-point-determinant-evaluates-the-mixed-angular-derivative-through-the-full-invariant-depth.md)。以下保留全部证明正文。

# A local two-point determinant evaluates the mixed angular derivative through the full invariant depth

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and work on one CM line over $O$ at a sufficiently large split or inert study prime $r$. Suppose the original usual $r$-primary group over $\mathbf Q$ is finite. The original compact lattice $L$ is then generated over $O$ by the projections of two fixed independent rational points $P,Q$ after excluding the prime divisors of their index. Let $q=\mathfrak q\bar{\mathfrak q}$ be good and split with $a=v_r(q-1)\ge1$. Order the places so that
$$
    b=v_r(\alpha-1)\le v_r(\beta-1),\qquad \alpha\beta=q,
$$
where $\alpha$ is Frobenius on the line at $\mathfrak q$. Take $b>0$. Evaluate the two unramified point cocycles on Frobenius at each place, reducing both rows modulo $r^b$. Let $d_q\le b$ be the truncated valuation of the resulting two-by-two determinant. These are the coordinates of the reductions of the actual points under the local Kummer maps. Changing the chosen local bases multiplies each row by a unit. Equivalently, the conjugate place gives the other CM projection at the first place, with the two embeddings taken after scalar extension when necessary.

Let $e$ be the length of the full $\mathfrak q$-local image of $L$ and $L'$ its kernel. Use [the mixed compact complex](../notes/2026-12-12-the-exact-change-of-the-original-compact-torsion-length-at-a-complementary-pair-of-cm-places.md) strict at $\mathfrak q$ and relaxed at $\bar{\mathfrak q}$. Let $u$ be a primitive additive angular character modulo $r^a$ of conductor $q$. In coefficients $O/r^a$ deform the line by $1+\epsilon u$ with $\epsilon^2=0$. Write $D_u(x,z)$ for the connecting class of $x\in L'$ paired with $z\in L'$ by conjugate Poitou–Tate. The strict place uses the full local cone also for the deformed line. At $r$ the deformation is unramified and uses the [unramified lattice conditions](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md), by projection from the cyclic permutation coefficients.

**Theorem.** There is an adapted basis $x,z$ of $L'$ for which
$$
          \min\{b-e+v_r D_u(x,z),b,a\}=\min\{d_q,b,a\}.           \tag{1}
$$
For $e>0$ the entry through depth $\min(e,a)$ is, up to a unit, the opposite local evaluation on $z$. In particular if $d_q=0$ the entry is a unit. In the split case the mixed pairing is alternating on this lattice, so any basis gives the same valuation.

## The strict null homotopy

By a change of basis in $L$ choose $P_0,Q_0$ with $Q_0$ mapping to zero at $\mathfrak q$ and $P_0$ generating the local image. Take $x=r^e P_0$, $z=Q_0$ in $L'$. If $e=0$, the first row is zero modulo $r^b$, giving the result. Otherwise the first evaluation on $P_0$ has valuation $b-e$ and
$$
        d_q=\min\{b,b-e+v_r(\operatorname{loc}_{\bar{\mathfrak q}}Q_0)\}.
                                                                    \tag{2}
$$
The localization inside the valuation is the unramified Frobenius coordinate. In these formulas the integral points and their $O$-linear combinations are identified with their compact classes.

Put $l=\min(e,a)$. Represent $P_0$ at the strict place by an unramified cocycle with Frobenius value $w$ of valuation $b-e$. Its multiple representing $x$ has local null homotopy
$$
                           h=\frac{r^e w}{\alpha-1}\in O^\times
$$
up to the common cone sign, since evaluation of a coboundary on Frobenius is multiplication by $\alpha-1$. Choose the global cocycle and old local data of $x$ by multiplying those of $P_0$ by $r^e$. All those components vanish modulo $r^l$. The strict null homotopy remains a unit. Indeed the global multiple can be taken exactly as stated since it is represented by a usual class before imposing the change at $q$. At $\mathfrak q$ the coefficient is unramified and a usual cocycle has zero inertia restriction, so evaluation on Frobenius determines the required local trivialization.

Consequently modulo $r^l$ the class is the boundary from this local invariant in the strict cone. Naturality of connecting maps, up to sign, identifies its derivative with the boundary from the local degree-one class $u h$. One can also lift the local degree-zero element unchanged and differentiate its coboundary: the ordinary coboundary is zero at this precision and the new term is $\epsilon u h$. This argument requires no global primitive or compatible lift of $P_0$ through the ramified character.

## Local evaluation

By the localization triangle and its dual, pairing the boundary with $z$ is local Tate pairing with the conjugate restriction of $z$ at $\bar{\mathfrak q}$. That restriction is unramified. Its Frobenius coordinate is defined through depth $l$ because $l\le b\le v_r(\beta-1)$. Both residual lines through that depth and the cyclotomic target are trivial at $q$. A primitive tame character pairs with the unramified generator by a unit, by local reciprocity, since its restriction on inertia is onto. The angular quotient has full inertia at either place by class number one and $r>3$. We have proved
$$
                  D_u(x,z)\equiv u_0\operatorname{loc}_{\bar{\mathfrak q}}Q_0
                            \pmod{r^l},\qquad u_0\in(O/r^l)^\times .
$$
Using (2) gives (1), since $b-e+l\ge\min(a,b)$. For split coefficients the study places are also complementary strict and unrestricted conditions. The relative cup product pairing in degrees one and two is opposite under transpose: conjugating the target Tate generator gives a minus sign, and degree interchange gives a plus sign. Differentiating on two degree-one classes gives $B(dx,z)=B(x,dz)$ for their lifts, with differential divisible by $\epsilon$. Thus the connecting pairing on the kernel is alternating. Equivalently this is the skew row change of [the complementary presentation](../notes/2026-12-12-a-strict-and-a-relaxed-place-give-an-integral-pfaffian-modulo-the-full-tame-norm-even-at-anomalous-conductors.md) on the two free columns. The local computation and (1) did not require integral basicness at the anomalous primes.
