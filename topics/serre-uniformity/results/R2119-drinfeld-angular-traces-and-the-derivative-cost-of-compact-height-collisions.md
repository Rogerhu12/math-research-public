# Separation of nonspecial rational components and the cost of a collision in vanishing central derivatives

Let $p>73$ be prime, $p\equiv3\pmod4$, $X=X_{\rm ns}^+(p)$ and $J=\operatorname{Jac}(X)$. Use the simple-central-zero quotient $A$ of R45, and the actual bad vectors $\beta_i$ of R54. Write $R$ for the rational supersingular invariants other than $0,1728$, and put
$$
              k=|R|-\dim_{\mathbf Q}\langle\beta_i-\beta_{1728}:i\in R\rangle .
$$
Let $T=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$, $\iota$ its element of order two. Use the $M=(p+1)/4$ odd inertia labels $\{\nu,\nu^{-1}\}$, where $\nu$ is a character of $T$ with $\nu(\iota)=-1$. Fix a tame generator throughout. A primitive label means that $\operatorname{ord}\nu=p+1$. Let $b_\nu$ count normalized geometric weight-two forms on $J$ at this exact label satisfying $L'(f,1)=0$. All have trivial character, level $p^2$ and Fricke sign plus. Their orders of vanishing are at least three. Count different coefficient embeddings separately.

**Theorem (proved).** For sufficiently large $p$ one has
$$
        b_\nu\ \ge\ k/2\quad\text{for every primitive label},\qquad
        \sum_{\{\nu,\nu^{-1}\}} b_\nu\ \ge\ \frac{p+1}{8}\,k .          \tag{1}
$$
On the full spectrum, even the block of primitive labels gives affinely independent bad vectors on $R\cup\{1728\}$, using one regular principal-series direction for trace compensation. In particular if one primitive label is entirely in $A$, the actual vectors on this set are affinely independent.

More generally, if any two different rational supersingular vertices have the same actual target, **every** primitive label and at least half of all odd labels must have an omitted system. This includes possible collisions of $0$ with a nonspecial vertex. A collision involving $1728$ is already excluded by [the strict Gaussian test](R2119-simultaneous-rational-drinfeld-projections-and-a-strict-gaussian-height-test.md). On the full spectrum, adding all odd labels distinguishes the extra vertex $0$ as well. We do not assume nonvanishing of an entire primitive label in (1).

## 1. The actual diagonal on a Drinfeld component

Let $E_i$ be a special geometric elliptic curve at $i\ne1728$, $R_i=\operatorname{End}(E_i)$, $w_i=|R_i^\times|/2$. Put $m_i=(p+1)/w_i$. Use the compact-type model of the strict Gaussian test. There is a single central component and a Drinfeld tail $D_i$ for each such geometric $i$. The two marked points of that tail are the incoming attachment and the one towards the multiplicity-one leaf. On $D_i$ inertia acts through the cyclic cover of order $m_i$. The characters on $H^1(D_i)$ are the odd characters of $T$ trivial on the order-$w_i$ subgroup, each once, by the Kummer calculation in that test. The central component has inertia of order dividing $(p-1)/2$. The $1728$ leaf is rational and carries no tail. All vertical comparisons below use $1728$ as reference.

Use reduction on the tangent space of $E_i$ for the residue homomorphism $R_i\to\mathbf F_{p^2}$ at the division prime. Denote by $[u]$ the resulting class in $T$ for an endomorphism $u$ of degree prime to $p$. This map on the residue field agrees with the division-algebra residue identification up to conjugation, so reduced trace and norm give the field trace and norm modulo $p$. Let $T_n$, $(n,p)=1$, be the usual unnormalized Hecke operator counting all order-$n$ subgroups. Let $e_\nu$ be the projector on the indicated **unordered** inertia label, including all forms at that label, and let $P_i$ denote projection to the $D_i$ summand of the special $H^1$. Then
$$
 \boxed{\displaystyle
    w_i\operatorname{Tr}(P_i e_\nu T_n)
                   =\sum_{u\in R_i,\,\operatorname{nrd}u=n}\nu([u]).}          \tag{2}
$$
This identity uses the same normalization for all $i$. The trace projector can be taken over a splitting field in the Hecke algebra. Indeed the sum of a tame generator and its inverse on $H^1$ is scalar on each two-dimensional geometric system, with value the trace of its tame pair, and these scalars distinguish the pairs. One can project using multiplicity one, or the simultaneous trace of the individual inertia-order theorem. We use the identification by a fundamental tame character of level two. A common inversion does not affect (2).

We detail the correspondence on a tail. Work temporarily with a full $p$-frame and an auxiliary full marking of level at least three prime to $np$, to remove geometric stabilizers. Take $\varpi^{p^2-1}=p$ and fix a formal parameter $z$ of the framed elliptic deformation over the unramified base. On the dense affine part of the full Drinfeld component the frame $(P,Q)$ has coordinates
$$
          \alpha=\overline{z(P)/\varpi},\qquad
          \beta=\overline{z(Q)/\varpi},\qquad
               \alpha^p\beta-\alpha\beta^p=C\ne0.
$$
These are the coordinates in Edixhoven and Parent, [*Semistable reduction of modular curves associated with maximal subgroups in prime level* (2021)](https://doi.org/10.4171/DM/814), Theorem 2.3 and §§2.2.1–2.2.4. See also the coordinate calculation of R376 (376.15)–(376.18). Here $C$ is constant on a chosen Weil component, the constants for the different components being permuted by the determinant. The change from a chosen $(p+1)$st root of $1-\zeta_p$ to $\varpi$ merely rescales the coordinates by a unit. Work with all Weil-pairing components before forgetting the auxiliary marking and taking the normalizer quotient. The affine chart with its finite quotients dominates the indicated Drinfeld component. Using arithmetic action on lifted points, inertia taking $\varpi$ to a multiple with residue $s$ multiplies both coordinates by $s$. The pullback convention gives the inverse. This observation also covers inertia changing the Weil-pairing component, since the coordinates of a moved point are computed with the same fixed denominator. After the normalizer quotient scalar elements of $\mathbf F_p^\times$ disappear, and geometric automorphisms at $i$ remove the subgroup of order $w_i$. The resulting full cyclic action thus agrees with the action of $T$ above.

For a deformation reducing to $E_i$, every subgroup of order $n$ in the special fibre lifts uniquely by finite étaleness. Suppose its special quotient has invariant $i$. Identify that special quotient with $E_i$, obtaining an endomorphism $u$ of norm $n$. On the transported frame the first coordinates are multiplied by the tangent scalar of $u$, since the terms of degree at least two in the quotient isogeny's expansion vanish after division by $\varpi$ and reduction. Use the same special formal parameter at the identified target, choosing the auxiliary marking there freely as it is then forgotten. In particular the determinant coordinate is multiplied by the norm of the tangent scalar, namely $n\bmod p$, as also follows from the Weil pairing. Thus on the normalizer Drinfeld component the target is the translate by $[u]$ of the source point. Changing the special identification acts by an automorphism already removed in the quotient.

To read this calculation on the Jacobian, take differences of lifts of points from a dense open of $D_i$, using the full chart just described and avoiding extra automorphisms in characteristic zero. Their specialization in the compact-type Jacobian is supported on $\operatorname{Jac}(D_i)$. In the Hecke image the kernels going to a different invariant contribute zero to that same coordinate: they retract to the same incoming attachment point at $D_i$, and their number is identical for both sources. The self kernels give the sum of translations just computed. This proves the equality of endomorphisms on that diagonal block since differences on a dense open generate the Jacobian. The argument needs no global correspondence on the chosen regular models. Each kernel counted there has $2w_i$ possible special identifications. On the two inertia lines the traces are the sum of $\nu([u])$ and its inverse divided by $2w_i$ after summing over the endomorphisms. The two sums agree by quaternionic conjugation, giving (2). If the label is absent at the tail the right side is zero by summation over the units, so the formula still holds.

## 2. Height interpretation

For a trace-zero direction supported on the odd inertia labels and regular principal series, the strict Gaussian calculation gives
$$
     k_i(G)-k_{1728}(G)=-\frac{p-1}{p+1}\,w_i\operatorname{Tr}(P_i G).             \tag{3}
$$
Indeed the graph is a tree, the distance to $D_i$ is $2w_i/(p^2-1)$, and (3) uses the actual height comparison of R43 and R57. The principal term makes zero contribution in (3), by [the principal-series theorem](R2119-the-regular-principal-spectrum-has-constant-bad-height.md). We may therefore compensate the holomorphic trace of each $e_\nu T_n$ using a fixed rational regular principal projector in $A$, which exists for sufficiently large $p$ by [the individual CM trace theorem](R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md). All comparisons extend linearly to splitting fields. The same applies to individual geometric systems within each label.

For a vector $c=(c_i)$ supported on $R$, define
$$
             F_{\nu,n}(c)=\sum_i c_i w_i\operatorname{Tr}(P_i e_\nu T_n).
$$
We may also include $i=0$ when explicitly stated. For $c$ in the kernel of the actual target map $c\mapsto\sum_i c_i(\beta_i-\beta_{1728})$ the matrix of these functionals, with rows indexed by $n$ at fixed $\nu$, has rank at most $b_\nu$ on that kernel. In fact the actual active systems vanish separately on the kernel by (3) and trace compensation. Only the omitted systems can contribute, each along a single vector of Hecke eigenvalues. The same rank statement holds over any characteristic-zero splitting field.

## 3. Independent ternary series from the odd class traces

For $i\ne1728$ put
$$
       \Theta_i=\sum_{v\in(\mathbf Z+2R_i)^0}q^{\operatorname{nrd}v},
$$
where the superscript means reduced trace zero. The series at the **rational** $i\ne1728$ are linearly independent. To see this choose for each such $i$ an odd-class orbit reducing to $[i]$ on rational coordinates modulo two as in §3 of the strict Gaussian test. Let $-D$ be its fundamental discriminant, with $D>4$, and let $a=1$ or $2$ be its conductor. By the optimal-embedding count (3) of [the Gross theta rank theorem](R2119-a-linear-family-of-simultaneous-cm-traces-from-prime-level-theta-series.md), the entries
$$
                \tfrac12 [q^D]\Theta_j\quad(a=1),\qquad
                \tfrac12([q^{4D}]-[q^D])\Theta_j\quad(a=2)
$$
are $w_j$ times the reduction multiplicities of this orbit. This use of the count only requires inertness and $p\nmid a$, with the same proof for arbitrary sizes. All $w_j$ here are odd. The resulting integral matrix reduces to the identity modulo two and hence has full rank.

The series have weight $3/2$ on $\Gamma_0(4p)$ with common standard theta multiplier. Therefore for every nonzero linear combination $\Theta_c=\sum_i c_i\Theta_i$ the first nonzero index $m$, allowing zero, satisfies
$$
              m\le 3(p+1)/4 .
$$
Indeed use the weight-six valence bound on the fourth power as in the Gross theta rank theorem. This applies over any number field by embedding into the complex numbers. If supported on $R$ the first index is zero or at least seven: the only possible positive indices are zero or three modulo four, and the coefficients at three and four would require extra units. In fact for any $i\ne1728$ the coefficient at four vanishes.

## 4. First nonzero index and its inertia labels

Suppose first $c$ is supported on $R$. For $m=0$ the index $n=1$ gives $F_{\nu,1}(c)=2\sum c_i\ne0$ at every odd label. For $m>0$ put $n=\lceil m/4\rceil$ and $C_s=[q^s]\Theta_c$. Then
$$
           F_{\nu,j}(c)=0\quad (1\le j<n),\qquad 4n<p.                       \tag{4}
$$
Here and below all indices in the test are prime to $p$. For an endomorphism of norm $j$ and trace $a$ the transformation $v=2u-a$ is a bijection with the pure elements of norm $4j-a^2$ in the ternary lattice. The parity of $a$ is exactly the required one by reduction modulo four. At fixed trace and norm the reduction in the division residue field has the two conjugate values or a repeated scalar. Conjugation of the endomorphism gives the two values with equal multiplicity. Thus all the contributions with $4j-a^2<m$ cancel in (2), which proves (4).

If $m=4n$, only trace zero contributes at $n$ and
$$
                             F_{\nu,n}(c)=-C_m .
$$
If $m=4n-1$, the traces $1,-1$ and zero are the only possibilities left. Take $t\in T$ the residue class of an element of trace one and norm $n$, which exists since $C_m\ne0$. It is defined up to inversion. We get
$$
                      F_{\nu,n}(c)=C_m(\nu(t)+\nu(t)^{-1})-C_{m+1}.             \tag{5}
$$
Indeed both signs of the trace give the same average of the two conjugate weights, and the trace-zero residue class is $\iota$.

For $m\ge7$ in (5) the order $q$ of $t$ is not $1,2,3,4$ or $6$. If $z$ is the ratio of the two eigenvalues, then $\operatorname{ord}z=q$ and
$$
                              2+z+z^{-1}=1/n\pmod p .
$$
For the five orders the left side would be $4,0,1,2,3$, respectively, impossible since $2\le n$ and $4n<p$. As $\nu$ runs through all odd characters, $\nu(t)$ ranges uniformly over a coset of order $q/\gcd(q,2)\ge4$. At most two values can give zero in (5). Thus at least half the unordered labels detect this first index.

For the primitive labels use two simultaneous tests. Fix a primitive $\nu$ and choose $h$ with
$$
        h\equiv3\pmod8,\qquad h\equiv4\pmod9,\qquad
           h\equiv2\pmod l\quad(l\ge5\text{ prime},\ l\mid p+1).
$$
Then $(h,p+1)=1$, $\gcd(h-1,p+1)\mid6$ and $\gcd(h+1,p+1)\mid4$. Consequently $\nu(t)+\nu(t)^{-1}$ and $\nu^h(t)+\nu^{-h}(t)$ are different: equality forces $q\mid h-1$ or $q\mid h+1$. Thus $F_{\nu,n}$ and $F_{\nu^h,n}$ cannot both vanish on $c$. This works for coefficients in a splitting field and does not require the ratio $C_{m+1}/C_m$ to be rational.

The same tests apply to the difference of the two coordinate vectors at $0$ and a nonspecial rational invariant, when $0$ is supersingular. In that case $m=3$, $n=1$, $C_4=0$ and $t$ has order three. The term $\nu(t)+\nu(t)^{-1}$ is always $2$ or $-1$, never zero. This case does not require the two-label argument.

## 5. Rank and collisions

Use the actual kernel on $R$ of dimension $k$ in the statement, extended to a common splitting field. On this kernel the two primitive label tests combined are injective by §4. Hence $k\le b_\nu+b_{\nu^h}$. The two counts are equal by conjugation of the simple-central-zero spectrum and of its complement, giving the first bound of (1). The same injectivity on all of the $R$-space proves the primitive full-spectrum assertion. If zero is supersingular the full odd spectrum separates it from all other vertices as above and by the Gaussian test. In fact all these vertices are affinely independent in the full spectrum: at $n=1$ a dependence involving $0$ has its coefficient there forced to zero by varying the restriction of $\nu$ to the subgroup of order three, while the other coefficients have constant first test. Such restrictions include both the trivial and a nontrivial one.

For the total bound choose a basis of the kernel in echelon form with respect to the ordered coefficients of the $\Theta_i$. Thus the first nonzero indices $m$ are distinct. Group by $n=\lceil m/4\rceil$, assigning $n=1$ to $m=0$. Every group has size one or two, and a group of size two has an index $m=4n$, detected at every odd label. Each singleton is detected on at least half the labels. For a fixed label retain one detected vector per detected group. By (4) their Hecke row values have different first nonzero indices, hence are independent. The number of such groups at this label is therefore at most $b_\nu$. Summing over the $M$ labels, a group contributes at least $M/2$ times its size, proving the second bound of (1).

Finally a collision between two nonspecial vertices gives $k\ge1$ and the specific difference vector is detected by at least half of the labels. A collision between zero and a nonspecial vertex would be detected by every odd label. In either case detection on the full spectrum forces at least one omitted system at the indicated labels, by (3). This proves the theorem.
