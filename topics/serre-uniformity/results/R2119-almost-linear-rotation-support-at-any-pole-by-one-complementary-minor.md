# Almost linear rotation support at any pole by one complementary minor

**Proved.** Let $p>37$ be an exceptional prime on a non-CM $E/\mathbf Q$, $J=j(E)$ and $T$ the projective nonsplit Cartan of order $n=p+1$. In **each** of the individual CM systems of [the tensor-square theorem](R2119-tensor-squaring-many-unipotent-lines-forces-three-quarter-power-rotation-support-at-any-true-pole.md) and for each coefficient embedding, write $r$ for the number of occurring rotation characters. At $p\equiv1\bmod4$ one may count the rotations paired with **either prescribed** transposition sign or **either prescribed** ternary cubic orientation. In every case
$$
                            r\gg_\epsilon p^{1-\epsilon}.          \tag{1}
$$
In particular, even for arbitrary denominators, an occurring order is $\ge p^{1-o(1)}$. Both conclusions are unconditional in the actual quadratic field, all auxiliary conductors and the arithmetic of $p+1$.

Here is a quantitative version for a pole. Put $w=p,2p,3p$ respectively for the widths in the cited theorem, let $\mathcal A$ be its set of **distinct** primitive norms in $[\sqrt p/10,\sqrt p/5]$ prime to the auxiliary level, and let $S=\sum_{a\in\mathcal A} a$. If $r<p-1$ then
$$
         r\log(3pn)\ \ge\
            \left(1-\frac r{p-1}\right)
                         \frac{S}{w}\log\operatorname{den}(J).      \tag{2}
$$
Only sufficiently large $p$ are needed. The key point is that a whole determinant of the **occurring** space is highly divisible whenever its coordinate set omits leading labels. At a given embedding the valuations over all such omitted labels add. The height cost is proportional to $r$ and the fraction lost on taking the norm is at most $r/(p-1)$.

## 1. One alphabet of additive labels

Work in the dual $p$-type $V$ used for the leading coefficient rows in §3 of the tensor-square theorem. The nontrivial upper unipotent projectors $E_i$ for $i\in\mathbf F_p^\times$ have rank one. Put $D=\sum_{i\ne0}E_i$. Choose an invariant positive definite Hermitian form in characteristic zero. We use the following orthogonal projector $P$ on $V$:

* in the unmarked or binary case take the sum of the occurring $T$-projectors;
* for a transposition take that sum for the prescribed sign;
* for the cubic group take that sum for the prescribed orientation.

Thus $P$ has rank $r$ by multiplicity one and $3nP$ belongs to the integral group ring extended to $\mathbf Z[\zeta_3]$. Indeed the occurring set is invariant under rational conjugation of joint labels by [the joint-label theorem, §1](R2119-simultaneous-ternary-labels-at-every-large-rotation-and-the-rank-in-each-large-ring-subextension.md) and the ordinary class-twist argument in the other cases. After fixing a cubic label we still have invariance under the automorphisms fixing $\zeta_3$. The coefficients of $nP$ in the torus algebra are sums of roots of unity, giving the assertion also if $3\mid n$. In the two cubic cases with opposite orientations the sets of rotations are inverses of one another, so the ranks agree.

Let $V_*=DV$, $W=DPV\subset V_*$ and $r_*=\dim W\le r$. Choose a set $I\subset\mathbf F_p^\times$ of size $r_*$ on which the coordinate projection of $W$ is bijective, interpreting the empty minor as one. In orthonormal eigenline coordinates take the corresponding principal minor
$$
                  \Delta_I=\det((DPD)_{I,I}).
$$
It is nonzero since $DPD=(DP)(DP)^*$ and the rows of $DP$ on $I$ are independent. The definition is intrinsic: it is the coefficient of $\prod_{i\in I}X_i$ in
$$
                 \det(1+(\sum_{i\ne0}X_i E_i)P).                  \tag{3}
$$
This formula also applies over any splitting field and uses no chosen generators of lines.

The number $(3pn)^{r_*}\Delta_I$ is an algebraic integer in $C=\mathbf Q(\zeta_{3p})$. Indeed $p E_i$ is integral in the cyclotomic group ring, so this follows on any full stable lattice, by homogeneity. Membership in $C$ follows by expanding the determinant coefficients by traces of products, since the finite type has rational character. Each embedding maps the minor to the one for the scaled index set $u I$, $u\in\mathbf F_p^\times$, with the same $P$ or its other cubic orientation according to the action on $\zeta_3$. This again follows from (3) and the rational character. In particular all these minors have absolute value at most one by orthogonal projection, and are nonzero. The scaling and the action on the cubic roots vary independently in $\operatorname{Gal}(C/\mathbf Q)$. For the other orientation the image dimension is still $r_*$ by conjugating the rank conditions. We get
$$
 \log|N_{C/\mathbf Q}((3pn)^{r_*}\Delta_I)|
                     \le [C:\mathbf Q]\,r_*\log(3pn).             \tag{4}
$$

## 2. Local divisibility of the minor

Fix a true pole $q$ with $d_q=-v_q(J)>0$. Use normalized valuation $v_q(q)=1$ in a sufficiently large local field and the good stable lattice of the tensor-square theorem. All projectors above are integral because $q\ge2p-1$. In additive coordinates we can use integral generators of the individual index lines: they are direct summands of the lattice. The cusp unipotent group can be taken to be the fixed one by a $T$-change on the $p$-marking, since $T$ acts transitively on lines. This does not change $P$, and all indices in the expansion are multiplied by the same nonzero scalar. At three a transposition can be kept fixed as an abstract deck element, since any transposition interchanges the two cubic lines of the cusp.

For each $a\in\mathcal A$ let $i_q(a)$ be the resulting nonzero $p$-index, distinct as $a$ varies. In the cubic case attach $a$ to the orientation of its cubic row at this embedding. In the transposition case or without a ternary condition attach it to the one chosen projector. Denote the attached projector by $P_a$. For an integral generator $e_{i_q(a)}$ of the index line one has
$$
        v_q((1-P_a)e_{i_q(a)})\ \ge\ 2a\,d_q/w,                  \tag{5}
$$
where valuation of a vector refers to the entire lattice. This is the estimate **before** reducing (5) in §3 of the tensor-square theorem. Indeed, on all translated test vectors generating the lattice, the class-inverted leading row after applying the missing projector is bounded by the integrated tail starting at $4a$. Its leading scalar is a unit and the normalized row is primitive. This gives (5) on the dual lattice. For a transposition the cubic row projects to a unit times a primitive vector on either transposition line: its two components are exchanged and $2$ is a unit. For a cubic projector take the component of that very orientation. Applying $D$ to (5) gives the same error for approximation of the coordinate vector by the column $DP_a e_{i_q(a)}$.


Consider any conjugate in (4), using $I'=uI$ and projector $P'$. Let $A$ consist of those $a$ attached to this projector (use the orientation itself for the match) with $i_q(a)\notin I'$. Append to the columns $DP'e_i$ for $i\in I'$ the columns $e_{i_q(a)}$, $a\in A$, and take rows $I'$ followed by the appended indices, in matching order. The determinant is exactly the conjugate minor, by the identity block and the zero block above it. Now replace every appended column by
$$
                         e_{i_q(a)}-DP'e_{i_q(a)}.
$$
This leaves the determinant unchanged: every extra term in the multilinear expansion contains $r_*+1$ or more columns in the rank-$r_*$ image of $DP'$. Estimate (5) applied to the new columns gives
$$
         v_q(\Delta_{I'}(P'))\ \ge\ \frac{2d_q}{w}\sum_{a\in A}a.   \tag{6}
$$
In particular this uses no inversion of a minor over the residue field.

## 3. Averaging the omitted coordinates

Compute the valuation of the norm by summing (6) over all conjugates at the one fixed embedding. For each $a$ the probability of an orientation match is at least $1/2$. Independently, the probability that $i_q(a)$ is omitted from $uI$ is exactly $1-r_* /(p-1)$. Thus the contribution at $q$ to the norm logarithm is at least
$$
            [C:\mathbf Q]\left(1-\frac{r_*}{p-1}\right)
                                  \frac{S}{w}d_q\log q.
$$
The cleared norm is a nonzero rational integer. Sum over poles and compare with (4). Using $r_*\le r$ gives (2).

For a pole we have $\log\operatorname{den}(J)\ge p\log(2p-1)$ by the width and congruence restrictions. Since $S\gg_\eta p^{1-\eta}$ for every $\eta>0$ by the primitive norm count in the cited theorem, either $r\ge(p-1)/2$ or (2) gives (1). Integral invariants are already covered, with almost all rotations, by the real-cusp and joint-label theorems cited there. The order assertion follows by bounding the number of characters of order at most $X$ by $X\tau(n)$.

Inequality (2) is useful also in the transition to very large denominators. It counts all rotations together for each indicated auxiliary label. It gives no comparable lower bound by itself on the number of extensions of one specified character of a nontrivial subgroup of $T$.
