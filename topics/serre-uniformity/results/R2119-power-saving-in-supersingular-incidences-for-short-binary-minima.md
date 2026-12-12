# A power saving in supersingular incidences at skew minima

Use the free ratios and hypotheses of [the uniform supersingular multiplicity bound](R2119-a-uniform-logarithmic-mass-bound-for-all-nonsplit-product-primes.md). Fix $1/4<u\le1/3$. Restrict to profiles with reduced binary minimum $r\asymp p^u$, with fixed implicit constants. Count pairs of such profiles and primes $q>7$, $q\ne p$ of potentially good supersingular reduction at which, at some geometric place, the polarized threefold is a product with either of the following properties.

* Some swapped free ratio has unequal valuations.
* Two vanishing free marks have different rows and different columns, in the sense of [the common valuation theorem](R2119-a-linear-common-mass-bound-for-free-marks-with-different-repeated-and-singleton-labels.md).

**Theorem (proved).** The number of pairs is $O(p^{1+u-\delta})$ for some $\delta=\delta(u)>0$. The argument is uniform in the elliptic curve. Count the profiles of the original family once per binary equivalence class, with the same original graph operator $U$ throughout. The implied constant may depend on the fixed comparison constants in $r\asymp p^u$ and on $u$. It uses the additive energy bound of Kerr, Shkredov, Shparlinski and Zaharescu for modular roots at the single prime $p$.

## 1. The common linear condition on short vectors

Argue by contradiction on a sequence with $p^{1+u-o(1)}$ pairs. Write $\lesssim$ for an inequality up to $p^{o(1)}$. For each $r$ there are at most $p^{o(1)}$ profiles, since a reduced form
$$
                M=\begin{pmatrix}r&s\\s&t\end{pmatrix},
        \qquad rt-s^2=n=2p,\qquad |2s|\le r
$$
requires $s^2\equiv-2p\bmod r$, with $(r,s)\mid 2$ and $4\nmid r$. The supersingular exclusion and the common valuation theorem give $q<2p$. Consequently we may keep $p^{1+u-o(1)}$ incidences with $q=p^{1-o(1)}$ and $p^{u-o(1)}$ distinct $r$ per prime, by a dyadic pigeonhole or by deleting small degrees. For a fixed $q$ use a single geometric place and mark for all incident profiles. Nonzero valuation of some free ratio is invariant under transport if all the free labels are allowed.

In the free-ratio case any lift of Frobenius has negative Cartan sign and an independent fixed projection by [the positive-sign supersingular exclusion](R2119-no-positive-sign-supersingular-product-supports-a-swapped-free-ratio.md). The same conclusion holds in the common-valuation case for the indicated large primes. For positive sign, if all projections are fixed their entries lie in the centralizer field, contrary to §2 of the common valuation theorem. For a positive-sign exchanged triple the fixed row is dependent by the centralizer involution argument. Indeed the fixed projector has entries in the centralizer field, and the integral involution there permutes the projectors with entries in that field. Each such projector is Frobenius fixed in the positive case, so there is only one in an exchanged triple. The unique projector is therefore fixed by the integral involution and its binary mixed entry is rational. The action on $E[2]$ is nonidentity since two planes are exchanged. Thus §1 of the positive-sign exclusion applies, and the extra three marks are swap-fixed. The fixed dependent plane has all its odd free marks confined to a single row or column by §1 of [the ordinary free-orbit calculation](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md) in its quadratic field. This again rules out the specified common vanishing. For negative sign, if all fixed rows are dependent, §3 of the common valuation theorem still excludes this case since its scalarity argument only needs $q>4d$ with $d<2p/r$, as holds here.

Keep the notation $\Pi^2=-q$ and the nonsplit graph operator $U$ on $E[p]$, with $U^2=\delta_0$ and $\Pi U=-U\Pi$. Write $\mathcal O=\operatorname{End}(E)$ for the supersingular fibre. The order $\mathcal O\cap\mathbf Q(\Pi)$ contains $\mathbf Z[\Pi]$ with index one or two. In a reduced basis the graph has binary kernel vector $\kappa$ modulo $p$ with
$$
        \operatorname{adj}(M)\equiv\delta_0^{-1}\kappa\kappa^t\pmod p .
$$
This follows in the original matrix basis by the polarization congruence, and is preserved by unimodular change. The choice of $U$ has been fixed throughout the family. For a fixed independent projection row $(f_1,f_2,h)$ put
$$
     d_i=\deg f_i,\quad f_1^* f_2=l+(k/2)\Pi,\quad
     S=\begin{pmatrix}d_1&l\\l&d_2\end{pmatrix},\quad
     \gamma_i=f_i^*h,\quad m=\deg h.
$$
Then $\gamma_i$ lie in the rank-two lattice $A=\{\gamma\in\mathcal O:\Pi\gamma=-\gamma\Pi\}$, and
$$
 \det S=qk^2/4<p/2,\qquad \operatorname{tr}(\operatorname{adj}(M)S)=n-m,\qquad
 d_1\le r,\ d_2\le t,\quad |l|\ll\sqrt p,\quad 0<m<n .             \tag{1}
$$
Here $k,2l$ are integers. These are the projection and determinant estimates from [the supersingular test](R2119-frobenius-fixed-projections-and-the-supersingular-product-test.md). In particular $0<|k|\lesssim 1$. We may retain a single signed $k$ for each $q$.

Write $Q$ for the degree Gram matrix on $A$ in a reduced integral lattice basis, with half-integral entries allowed. Then
$$
                     \det Q=c q
$$
with $c$ in an absolute finite set of positive rational numbers of two-power denominators. Indeed the rational centralizer and anticommuting parts are orthogonal for the norm. Their integral sum has index bounded by $2^4$ in $\mathcal O$, since conjugation by $\Pi$ is the Frobenius action preserving the order. The centralizer Gram determinant is $q$ or $q/4$. The trace-pairing determinant of a maximal order in the quaternion algebra of discriminant $q$ is $q^2$, so the degree Gram determinant of $\mathcal O$ is $q^2/16$. Here one uses the standard supersingular maximal-order theorem of Deuring (see also J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, 2009, Chapter V, §3). Equivalently the trace determinant follows locally from the matrix order away from $q$ and the order $\mathbf Z_{q^2}+\mathbf Z_{q^2}j$ with $j^2=q$ at $q$.

For $\gamma\in A$ put
$$
          \ell(\gamma)=2k^{-1}\operatorname{coeff}_{\Pi}(\gamma U)\pmod p ,
$$
where this is the coefficient in the algebra spanned by $1,\Pi$. Indeed $\gamma U$ commutes with $\Pi$, whose reduction is nonscalar because $p\ne q$ and its characteristic polynomial is separable. The graph equality gives $\ell(\gamma_1)=-\kappa_2$, hence
$$
          \ell(\gamma_1)^2=\delta_0 r,\qquad
          \ell\operatorname{adj}(Q)\ell^t=-4c\delta_0/k^2 \pmod p .               \tag{2}
$$
For the second assertion multiplication by $U$ carries the two-dimensional anticommuting space modulo $p$ isomorphically onto the centralizer and takes the norm to $-\delta_0$ times the norm. The coefficient functional in the basis $1,\Pi$ has dual norm $1/q$. This proves (2), valid also when the centralizer splits at $p$. Factoring through $[p]$ and using the index bound above justify the identifications modulo $p$.

For each incident $r$ choose one root $t_r$ of $\delta_0 r$ once and for all. Changing $\gamma_1$ to its negative when making the next inclusion is harmless. Since $Q[\gamma_1]=d_1m\le 2pr$, each prime gives a progression containing all its incident roots,
$$
            \ell(x,y),\qquad |x|\le X,\quad |y|\le Y,
$$
where if $Q_{11}=p^{s_0+o(1)}$ then $Q_{22}=p^{1-s_0+o(1)}$, $|Q_{12}|\lesssim p^{s_0}$,
$$
 X=p^{(1+u-s_0)/2+o(1)},\quad Y=p^{(u+s_0)/2+o(1)},\quad
 XY=p^{a+o(1)},\quad a=1/2+u,\quad 0\le s_0\le 1/2 .
$$
Pigeonhole the dyadic sizes before taking a subsequence so the exponents are common. We may take common upper bounds $X,Y$ with $X\ge Y$.

For any subset of $p^{u-o(1)}$ roots their sumset has size at least $p^{2u-o(1)}$. This is Cauchy–Schwarz and Kerr–Shkredov–Shparlinski–Zaharescu, [Energy bounds for modular roots and their applications](https://doi.org/10.1017/S1474748023000397), J. Inst. Math. Jussieu 24 (2025), Theorem 1.1, giving energy $\ll N^{2+o(1)}(1+N^{3/2}/\sqrt p)$ for roots of a fixed multiple of $[1,N]$. Here $N\asymp p^u$ and $3u\le1$.

## 2. A common progression with small loss

Use a small fixed constant $\rho=(u-1/4)/1000$. If the kernel of $\ell$ on $\mathbf Z^2$ contains a nonzero vector of scaled norm $\max(|x|/X,|y|/Y)\le p^\rho$, use the following replacement. Take the primitive vector in its direction, giving $\beta\in A$, of degree $\lesssim p^{1+u+2\rho}$. It remains in the kernel since the initial vector has coordinates smaller than $p$. Its reduction is nonzero and $\beta=\tau U$ modulo $p$ for some $\tau\in\mathbf F_p^\times$, by the definition of $\ell$. For $i=1,2$ put
$$
          z_i=2\operatorname{coeff}_\Pi(\gamma_i\beta^*),\qquad
          D=k^2\deg\beta .
$$
These are integers, since the products commute with $\Pi$. Then
$$
     z_1^2\equiv-Dr\pmod p,\quad
     |z_1|\lesssim p^{a+\rho},\qquad |z_2|\lesssim p^{1+\rho}.
$$
Indeed $q z_i^2\le 4\deg\beta\,d_i m$ and $D\equiv-\delta_0 k^2 \tau^2$. The actual signed $z_1$ is congruent to $\pm\tau k t_r$. Thus all incident roots are in the one-dimensional progression $\eta z$, $|z|\le p^{a+\rho+o(1)}$, where $\eta=1/(\tau k)$, and $D\equiv-\delta_0/\eta^2\pmod p$. Call this the line case. Otherwise keep the original two-dimensional box and call this the plane case. Retain the case with $p^{1+u-o(1)}$ incidences. In either case the boxes are injective on any fixed dilate for large $p$.

Here are details of the common progression argument. All dimensions in this argument are bounded constants, possibly large. For a tuple of primes $J$, the common progression is the set of residues having lifts in every corresponding box. The lifts form a lattice $\Lambda_J$ of integer tuples mapped to the same residue, intersected with the product box. Use Euclidean norms in coordinates divided by their box side lengths. A fixed change of radius costs bounded cardinality factors by lattice packing. Whenever the common incidences number $p^{u-o(1)}$, the common progression has size at least $p^{2u-o(1)}$ by the sumset bound and packing. Write its size as $p^{b+o(1)}$, so $2u\le b\le a+\rho$.

Fix $\varepsilon=\rho/1000$. There exist a tuple $J$ of a fixed number $j\ge1$ of primes and $p^{1-o(1)}$ further primes such that each extension by one of these primes retains $p^{u-o(1)}$ common incidences and loses at most $\varepsilon/(j+1)$ in the progression-size exponent. To see this, take a large fixed tuple length $L$ with $\sum_{i=1}^{L-1}\varepsilon/(i+1)>1$. Indeed if the incidences have density $p^{-o(1)}$ in a rectangle of sizes $p^{1+o(1)},p^{u+o(1)}$, the average number of common columns over $L$ rows is $\ge p^{u-o(1)}$ by convexity of the $L$-th power. Each tuple contributes at most $p^{u+o(1)}$, and repeated rows contribute negligibly. Thus the incidence graph gives $p^{L-o(1)}$ ordered tuples with $p^{u-o(1)}$ common incidences. Every such tuple has a prefix and next member as claimed by the telescoping bound. Pigeonhole the prefix length and then fix the prefix with at least the claimed number of extensions. We can pass to a subsequence for all the finitely many limiting exponents.

Put $e=\varepsilon/(j+1)$. Take independent successive-minimum vectors of $\Lambda_J$ with lengths less than $p^{-2e}$. Write $t_1,\ldots,t_d$ for their common residues and $N_i$ for their inverse lengths. By Minkowski's second theorem and the lattice point estimate by successive minima,
$$
              B=\prod_{i=1}^d N_i\ge p^{b-4\varepsilon-o(1)},\qquad d\le 2j.
$$
The lattice
$$
      L_t=\{h\in\mathbf Z^d:\textstyle\sum h_i t_i\equiv0\pmod p\}
        \quad\text{with lengths }\|(h_i/N_i)_i\|
$$
has determinant $p/B$ and minimum bounded below by a positive constant. Indeed any shorter relation would give a nonzero linear combination in the anchor box mapping to zero, impossible by injectivity.

Each extension lifts these $d$ steps with a common denominator $d_0\le p^{e+o(1)}$. The integral lifts of $d_0t_i$ have coordinates bounded by the new side lengths times $p^{2e+o(1)}/N_i$. For precision let $W'$ be the real span of the vectors in the extension box, and take the saturated lattice in this span. Its scaled determinant is $\le p^{-b+e+o(1)}$, by successive minima. Every sublattice in the anchor lattice has scaled determinant $\gg p^{-b-o(1)}$, by the product of all its minima below one. Projection of $W'$ to the anchor is injective. Otherwise the kernel lattice has determinant at least $p^{\rho-o(1)}$ by the plane kernel hypothesis (or the line kernel bound $p^{1-a-\rho-o(1)}$), a contradiction by multiplying kernel and projected determinants (orthogonal quotient volume is at least the anchor projection volume). The projection contains the selected vectors in its real span, since adjoining a missing vector of length below $p^{-2e}$ would contradict the sublattice lower bound. Its index in its saturation is $\le p^{e+o(1)}$, furnishing $d_0$. The linear graph map to the new coordinates has operator norm at most $p^{e+o(1)}$, by the ratio of the graph determinant to its projected determinant. This proves the lift bounds.

## 3. Counting possible planes

In this section allow losses $p^{O(\varepsilon)}$ only for the explicitly bounded changes of side lengths, indices and $B$ above. We spell out the powers in the final estimates.

First handle extensions on which every selected lift has second coordinate zero. The first-coordinate rows $x$ for these primes, with lengths measured by $\|(N_i x_i)\|$, have length $\lesssim X p^{2e}$, and their reductions span the line of $(t_i)$. All such rows are rationally proportional. In fact the orthogonal lattice of each primitive row is contained in $L_t$, has rank $d-1$ and determinant its weighted length divided by $B$. This determinant identity is the primitive orthogonal lattice formula, obtained by applying Hodge duality to the exterior product of an integral lattice basis (the minors of a primitive basis are coprime). Two different such hyperplanes would span $L_t$ over $\mathbf Q$, forcing $p/B\lesssim(X p^{2e}/B)^2$ by the determinant inequality for sums and intersections and the lower bound on the minimum of $L_t$. This is impossible since $X^2p^{4e}\le p^{1+u+4e+o(1)}<pB$. In dimension one proportionality is automatic. The primitive common row has length $\gg B$ by the same orthogonal formula and the minimum bound. Consequently there are at most $\lesssim X p^{3e}/B$ choices for the first coefficient $\ell_1$, including denominators.

If on any extension the selected second-coordinate row is nonzero, the two rows are independent over $\mathbf Q$. Indeed for proportional rows take the primitive common direction. Its orthogonal lattice is again contained in $L_t$, since at least one scalar is nonzero modulo $p$. Its length would be $\gg B$, contradicting $Yp^{2e}\ll p^{5/12+2e+o(1)}$. On the extensions with zero selected second row, there are two possibilities. If a positive proportion on the exponent scale have $p^{u-o(1)}$ common incident roots whose actual lift has zero second coordinate, fix one common such $r$ and one profile by averaging, keeping $p^{1-o(1)}$ primes. Its lift $x$ is fixed up to sign for each $\ell_1$, by the bound on $X$. Also $X\gtrsim Bp^{-2e}$ forces $s_0\le 1-3u+12\varepsilon$. The number of possibilities for $Q_{11}$ is $\lesssim p^{1-3u+12\varepsilon}$, while $X p^{3e}/B\lesssim p^{(1-3u)/2+7\varepsilon}$. Finally
$$
            rQ_{11}x^2=n d_1(r-d_1)-(r l-s d_1)^2-r^2qk^2/4
$$
by (1) and $m d_1=Q_{11}x^2$. Hence $q$ is determined by these data, $k,d_1,l$. Since $d_1$ divides the nonzero integer $Q_{11}x^2$ by the norm equation, it costs only $p^{o(1)}$ choices given that integer. Their total number is at most
$$
       p^{1/2+(3/2)(1-3u)+19\varepsilon+o(1)}<p^{0.88},
$$
a contradiction. Otherwise, if necessary restrict to $p^{1-o(1)}$ extensions with $p^{u-o(1)}$ common incident roots admitting nonzero second coordinate. Fix a single such root for $p^{1-o(1)}$ extensions by averaging and append it as one more step with $N_{d+1}=1$. Its actual lift multiplied by $d_0$ supplies the extra column, and the two rows are now independent. The lower bound on the minimum of $L_t$ persists because the new coordinate is an integer without scaling. These alternatives are applied after choosing a case of full exponential size, passing to subsequences if needed.

We thus have independent integer rows $x,y$, of weighted lengths $\lesssim Xp^{2e},Yp^{2e}$ in the coordinates scaled by $N_i$. Their plane $W$ has primitive orthogonal lattice $K=W^\perp\cap\mathbf Z^d\subset L_t$ in the reciprocal scaling, with determinant
$$
                  1\ll h\lesssim p^{a+4e}/B=:H_0
$$
by the exterior product formula. In particular the rows remain independent modulo $p$: every two-by-two minor has absolute value $\lesssim p^{a+4e}<p$. For each pair the two coefficients of $\ell$ are therefore determined modulo $p$ once $d_0$ is known.

There are $\lesssim h_*^2$ possible lattices $K$ with $h\le h_*$, for $1\le h_*\lesssim H_0$. To see this, put $D_*=\det L_t=p/B$. Each $K$ is saturated in $L_t$, so corresponds injectively to a primitive rank-two lattice in the metric dual $L_t^*$ of determinant $h/D_*$ by the orthogonal lattice formula. The largest successive minimum of $L_t^*$ is $O(1)$ by duality and the lower bound on the minimum of $L_t$. Write $R\le S$ for dyadic lengths of a reduced basis in that rank-two lattice, so $RS\ll h_*/D_*$. In fact $S\ll1$. The first primitive basis vector in the dual cuts out a lattice $K'\supset K$ in $L_t$ of rank $d-1$ with determinant $\asymp D_* R$. In $K'$ there is a vector of distance $\det K'/h\asymp1/S$ from the real span of $K$, since $K$ is saturated in $K'$. Applying the rows $x,y$ to this vector gives a nonzero element in the kernel of $\ell$, with scaled length $\lesssim p^{2e}/S$. This proves the assertion by the kernel minimum. The dyadic choices for $R,S$ cost only $p^{o(1)}$, since the minimum of $L_t^*$ is $\gg1/D_*$ by the other minima bounds and Minkowski's second theorem.

For a radius $L\ll1$ admitting two independent vectors of $L_t^*$ the number of vectors of length $\ll L$ is $O(D_*L^2)$, by taking the product over the successive minima and using the bounded largest minimum. If this bound applies to both $R$ and $S$, the number of basis pairs is $\ll D_*^2 R^2 S^2\ll h_*^2$. If the first ball has rank one, it has just two primitive choices. For each second vector there are $\gg S/R$ distinct additions of integer multiples of the first of length $O(S)$ generating the same lattice. Thus the lattice count is $\ll D_* S^2 R/S\ll h_*$. This proves the asserted bound.

For fixed $K$, the primitive plane lattice in the $N_i$ scaling has determinant $Bh$. Put $X'=Xp^{2e+o(1)},Y'=Yp^{2e+o(1)}$ for common upper radii for the two rows. Its second minimum is at most $X'$ by independence. Group possible pairs by shears $(x,y)\mapsto(x+j' y,y)$ for integers $j'$. The number of shear classes is at most
$$
                      \ll (X'Y'/(Bh))^2.
$$
Indeed if the smaller ball supports two independent vectors this follows directly by the lattice point bounds. Otherwise let $L$ be the first minimum. There are $O(Y'/L)$ choices of the second row and $O(X'^2/(Bh))$ choices of the first even in the doubled ball. Each class meeting the box gives $\gg X'/Y'$ such choices there by shearing, and $Bh/L\ll X'$ by the second minimum bound. This proves the required estimate. Summing dyadically and allowing $d_0$ gives at most
$$
                   p^{2a-2b+20\varepsilon+o(1)}                   \tag{4}
$$
possibilities for representative pairs and denominators.

Choose a representative within the box in each class. After transporting the coefficient functional and norm form to these row coordinates, the coefficients of $\ell$ are determined modulo $p$ by the lifts of the $d_0 t_i$. The shear between two admissible pairs may be larger than $X'/Y'$ if the second row is unusually short. To avoid this, group pairs only into consecutive runs of $\asymp X'/Y'$ shears, with a shorter final run absorbed by using the doubled ball. More explicitly partition the integer shear parameter into disjoint intervals of length $\max(1,\lfloor X'/Y'\rfloor)$. Every interval meeting the box supplies that many pairs in the doubled box. This proves the same estimate (4) for these smaller classes. Hence each transported matrix $Q'$ has entries $Q'_{11},Q'_{12},Q'_{22}$ bounded respectively by
$$
                    p^{s_0},\quad p^{1/2},\quad p^{1-s_0}
$$
up to $p^{o(1)}$, using $X/Y=p^{1/2-s_0+o(1)}$. The adjugate congruence (2) still holds, since the coordinate change has determinant one. The first coefficient of the transported functional is nonzero. Otherwise its image on the selected step box would have size $\lesssim Y p^{2e}$, less than $B$, whereas a small constant multiple of the step box already gives $\gg B$ different residues by the minimum of $L_t$.

Fix a representative and $d_0$, and count the corresponding forms $Q'$, allowing also the bounded choices for $c$ and $p^{o(1)}$ possibilities for $k$. Write $p^{v+o(1)}$ for their number with these data fixed. If $v\le1/2$ we keep this bound. If $v>1/2$, scale the coordinates by dividing respectively by $p^{s_0},p^{1/2},p^{1-s_0}$ and clear the harmless two-denominators. The homogeneous lattice of the linear congruence (2) has determinant comparable to $p^{-1/2}$ after scaling. Its vectors in the scaled difference box cannot span rank three by the successive minima lattice estimate, since this would give at most $p^{1/2+o(1)}$ solutions. Nor can all solutions lie on one line: such a line would have to vary only the last coefficient, impossible since $\ell_1\ne0$ and $p^{1-s_0}$ allows at most $p^{o(1)}$ lifts of a single residue.

In rank two choose two independent integer vectors of the homogeneous lattice with product of scaled lengths $\lesssim p^{-v}$, using the count of differences from one solution. Their cross product $(A_1,A_2,A_3)$ has bounds
$$
                (p^{3/2-s_0-v},p^{1-v},p^{1/2+s_0-v})
$$
up to $p^{o(1)}$. It is nonzero modulo $p$ and proportional there to $(\ell_2^2,-2\ell_1\ell_2,\ell_1^2)$. The relation $A_2^2=4A_1A_3$ holds integrally since both sides are $o(p)$. Hence $\ell$ is proportional modulo $p$ to an integral primitive pair $(x_0,y_0)$ with
$$
          |x_0|\lesssim p^{(1/2+s_0-v)/2},\qquad
          |y_0|\lesssim p^{(3/2-s_0-v)/2}.
$$
Indeed a primitive integral rank-one symmetric form is up to sign an outer square by coprimality. But $(y_0,-x_0)$ is then a nonzero kernel vector for the transported functional, with
$$
             |y_0|/X,\ |x_0|/Y\lesssim p^{(1/2-u-v)/2}=o(1).
$$
Undoing the shear preserves this scaled bound up to $p^{o(1)}$, since the first coordinate changes by at most $O(X'/Y')$ times the second. This contradicts the plane kernel minimum. Thus $v\le1/2$, uniformly by taking a subsequence with maximal count if needed. Combining with (4), and noting that $\det Q'=cq$ determines the prime, the number of extensions is at most
$$
    p^{2a-2b+1/2+20\varepsilon+o(1)}
                \le p^{3/2-2u+20\varepsilon+o(1)} .
$$
This contradicts the required $p^{1-o(1)}$ primes.

## 4. Counting lines by the projection trace

In the line case use §2 directly. The further prime gives an integer row of lifts of $d_0 t_i$, of weighted length at most $p^{a+\rho+2e+o(1)}$. Put $D_*=p/B$. Each primitive row $z$ is a scalar multiple of $(t_i)$ modulo $p$, so $z/p$ belongs to $L_t^*$ in the $N_i$ scaling. It is primitive there, since $z$ is integral primitive. If there are two independent such rows, the dual minima bound used in §3 gives at most
$$
                 \lesssim (p/B)(p^{a+\rho+2e}/p)^2
                         \lesssim p^{2\rho+8\varepsilon}
$$
possible vectors, including nonprimitive multiples, at this radius. If not, all rows are proportional. In particular in either case there are at most $p^{2\rho+8\varepsilon+o(1)}$ primitive directions. In this dual argument each nonprimitive row divided by its integer content still reduces to a nonzero multiple of $(t_i)$, since all row entries are smaller than $p$.

Fix a primitive direction and write the lifts of the $d_0t_i$ as $g$ times this row, $g>0$ after choosing its sign. The primitive weighted length is $\gg B$ by the orthogonal formula. Thus
$$
              g\lesssim p^{a+\rho+2e}/B\le p^{1/2-u+2\rho}.
$$
The data of the direction, $d_0$ and $g$ determine $\eta$ modulo $p$. After passing to one dyadic range write $g\asymp p^w$ with $0\le w\le1/2-u+2\rho$, allowing a vanishing error in the exponent.

We record a useful lower bound for the actual $|z_1|$ at many edges. On each extension, within the anchor lattice the common incident roots lie in at most $p^{4\varepsilon+o(1)}$ cosets of the lattice generated by the selected anchor steps. Indeed each coset meeting the anchor box contains $\gg B$ points in a fixed dilate by adding the step box, and that dilate has size $p^{b+o(1)}$. On each coset the actual lifts to the extension interval differ by integer multiples of $g/d_0$. To verify this, note that all the incident lifts belong to the linear graph used in §2. Its values on the selected steps are exactly the lifted row divided by $d_0$. Use the sign of $z_1$ which lifts $t_r$. Thus if all roots in such a coset had $|z_1|\le Z$, their sumset would have size $O(1+d_0 Z/g)$. Using the modular root energy bound once more, we may retain $p^{u-o(1)}$ incidences over all cosets on each extension with
$$
                        |z_1|\ge p^{2u-10\rho}g .                 \tag{5}
$$
More explicitly the roots failing (5) in any coset number at most $p^{u-2\rho}$ for large $p$, by Cauchy–Schwarz with the energy upper bound $p^{2u+o(1)}$ for the whole root set. Summing over the indicated cosets is harmless.

By averaging choose one fixed $r$, and then one fixed profile in its $p^{o(1)}$ possibilities, with $p^{1-o(1)}$ extensions still incident. For fixed direction, $d_0$ and $g$, the residue of $D$ is fixed, nonzero. Moreover $z_1$ is fixed up to sign since $|z_1|<p/2$, and $z_2$ has at most $p^{\rho+o(1)}$ choices. To see the latter assertion the graph gives
$$
 (z_1,z_2)\equiv \tau k(\kappa_2,-\kappa_1)\pmod p,
        \qquad ZZ^t\equiv-D M\pmod p,
        \qquad Z=(z_1,z_2)^t .
$$
Here $\tau$ is the scalar in $\beta=\tau U$ modulo $p$. The congruence of matrices also follows directly from the adjugate identity. The first coordinate does not vanish modulo $p$.

Fix these data. The next argument counts integer lifts of $D$ and the possible binary Gram matrices $S$. It will bound the number of primes by (1). For the alternating form on the two-dimensional anticommuting space given by the $\Pi$ coefficient of $2\gamma\gamma'^*$, its value on $\gamma_1,\gamma_2$ is $mk$, since $\gamma_1\gamma_2^*=m f_1^*f_2$. The two-dimensional determinant identity yields
$$
              z_2\gamma_1-z_1\gamma_2=-mk\beta.
$$
Taking norms and dividing by $m$ gives $d_1z_2^2-2lz_1z_2+d_2z_1^2=mD$. Thus the integral positive matrix
$$
      K=\frac{DM+ZZ^t}{p}=\begin{pmatrix}X_1&Y_1\\Y_1&Z_1\end{pmatrix}
$$
satisfies
$$
                X_1 d_2-2Y_1 l+Z_1 d_1=2D.                       \tag{6}
$$
This uses $n=2p$ in (1). We also have, with $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$,
$$
      \det K=D T,\quad T=\frac{nD+\operatorname{adj}(M)[Z]}{p^2},
      \qquad 2K=T M-LL^t,\quad L=MJZ/p .
$$
Both $T$ and $L$ are integral since $p\nmid D$ and $ZZ^t\equiv-DM\bmod p$. The displayed bounds imply $0<T\lesssim p^{u+2\rho}$. Put $h=\gcd(X_1,Y_1)$, $h_0=\gcd(X_1,Y_1,Z_1)$. Then $h_0\mid 2T$. Indeed $TM\equiv LL^t\bmod h_0$ and $M$ has elementary divisors $1,2p$. At any prime $\ell$ with $v_\ell(h_0)>v_\ell(T)$, divide by $\ell^{v_\ell(T)}$ after diagonalizing the two sides over the local ring, or use Smith invariants. More directly the common valuation of the entries of $LL^t$ must equal $v_\ell(T)$, and division gives an integral matrix of rank at most one congruent to a unit times $M$ modulo $\ell^{v_\ell(h_0)-v_\ell(T)}$. Determinants force this last exponent at most $v_\ell(2p)$. Here $p\nmid h_0$ because $T<p$ and $p\nmid D$.

For fixed $K$, reducing (6) modulo $X_1$ bounds the possibilities by
$$
         \ll (1+p^u h_0/h)(1+\sqrt p\,h/X_1).                    \tag{7}
$$
Indeed $d_1$ occupies at most one residue modulo $h/h_0$ and then $2l$ at most one modulo $X_1/h$, while $d_2$ is determined. There is no loss for half-integral $l$.

If $L_1\ne0$, then $h\mid z_1^2 L_1^2$. In fact $z_1^2\equiv-Dr$ and $L_1^2\equiv Tr$ modulo $h$, and $h\mid DT$. Thus only $p^{o(1)}$ values of $h$ occur because $Z,L$ are already fixed. Group $D$ into dyadic ranges of length comparable to $p^{1+v}$, $0\le v\le u+2\rho+o(1)$, putting $D\le p$ in the first range $v=0$. As $D$ increases in steps of $p$, $X_1,Y_1$ increase by $r,s$. Hence $h$ allows $O(1+p^v/h)$ values of $D$ by $(r,s)\mid 2$. For all ranges
$$
            X_1\gg p^{4u-1-20\rho+2w}
$$
by (5), and for $v>0$ we also have $X_1\gg p^{u+v}$. Summing (7) over a fixed range and $h$ gives
$$
          \lesssim p^{u+v}+p^{1/2}
             + p^{3/2-2u+22\rho-2w}.                        \tag{8}
$$
For clarity the contribution without $\sqrt p\,h/X_1$ is $O(p^{u+v})$. For that second term the single lift contributes $\ll \sqrt p(1+p^u h_0/X_1)$, using $h\le X_1$. Use $h_0\le 2T$ and (5). For the $p^v/h$ extra lifts use $h_0\le h$ and $X_1\gg p^{u+v}$, and when $v=0$ there are only boundedly many single lifts.

If $L_1=0$, then $2X_1=Tr$, $2Y_1=Ts$ and $h\asymp T$. Also $h_0\mid 2T$ and $h_0\mid 2L_2^2$, with $L_2\ne0$ fixed. As $D$ varies, $T$ is injective. The sum of (7) in this case is
$$
          \lesssim (1+p^{1/2-u})
                \left(p^{u+2\rho}+p^u\sum_{1\le T\lesssim p^{u+2\rho}}
                         \frac{\gcd(T,L_2^2)}{T}\right)
              \lesssim p^{1/2+2\rho}
$$
by the divisor bound.

Finally multiply (8) and the last bound by at most $p^{w+3\rho+10\varepsilon+o(1)}$ for directions, denominators, $g$ and the second lift. The first exponent in (8) becomes at most $1/2+u+7\rho+10\varepsilon<1$, and the last at most $3/2-2u+25\rho+10\varepsilon<1$. The middle term and the estimate in the $L_1=0$ case also have exponents strictly below one. This contradicts the $p^{1-o(1)}$ extensions and proves the claim.
