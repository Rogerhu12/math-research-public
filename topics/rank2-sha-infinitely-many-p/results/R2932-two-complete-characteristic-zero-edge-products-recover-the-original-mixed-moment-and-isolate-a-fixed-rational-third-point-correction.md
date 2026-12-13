# R2932 — Two complete characteristic-zero edge products recover the original mixed moment and isolate a fixed rational third-point correction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-complete-characteristic-zero-edge-products-recover-the-original-mixed-moment-and-isolate-a-fixed-rational-third-point-correction.md)。以下保留全部证明正文。

# Two complete characteristic-zero edge products recover the original mixed moment and isolate a fixed rational third-point correction

Let $K=\mathbf Q(\sqrt{-3})$ and retain the original cubic-marked integral definite Brandt table $f$ for $B:y^2=x^3+2025$. Fix a large study prime $p$, an angular order $n=p^a$, and any distinct first conductors $q_i$ of R2928. Use the coordinate $g_h$, the fixed old vertices $x$, the rational quaternionic maps $\phi_t$ at each first-conductor label $t$, and its integer weight $m_t=g_h\operatorname{ind}_{q_i,n}(u_t)$ as in that result. Write $H_{i,x}=\prod_{t\text{ at }x}\phi_t^{m_t}$. At a second prime $r$, the actual mixed moment $b(q_i,r)$ is the index of the element
$$
                    M_i(r)=\prod_{x,L} H^*_{i,x}(L)^{f(y_{x,r,L})}
                                   \quad \text{in }\mathbf F_r^\times .           \tag{1}
$$
All reductions use one marked prime of $K$ over $r$.

Choose, at each old vertex $y$, a pair $z_y,z_y^*$ of opposite $K$-rational CM eigenlines on the split projective line, disjoint from the finitely many first-conductor marks there. These are third CM markings, fixed before $r$ varies. For $r$ split in their fixed torus class fields and the old data, we construct two actual edge products $W_i(r;z), W_i(r;z^*)\in K^\times$. They use only rational norm-$r$ Brandt arrows, their original neighbor weights and the marked factors already occurring in (1). Their reductions at all sufficiently large such $r$ satisfy
$$
 \begin{split}
         \overline{W_i(r;z)}&=M_i(r)\,\Xi_i(z),\\
         \overline{W_i(r;z^*)}&=M_i(r)\,\Xi_i(z)^{-1},\\
         \Xi_i(z)&=\prod_y
                    \left(\frac{H_{i,y}(z_y)}{H_{i,y}(z_y^*)}\right)^{f(y)}
                          \ \in\mathbf Q^\times.                         \tag{2}
 \end{split}
$$
A fixed characteristic-zero factor on the right is understood through its residue. In particular the product of the two complete readings gives the square of the original residue, and their quotient is the square of the explicit rational correction. Both statements precede taking any discrete logarithm.

More precisely, choose $j^2=-d$ with $d\in\mathbf Q_{>0}$ in the definite quaternion algebra $D=K+Kj$, and use the splitting in which the opposite direction is $z^*=-d/\bar z$. Using a bar inside $K$ now for field conjugation, the two characteristic-zero products satisfy
$$
             W_i(r;z^*)=(-d)^{E_i(r)}\,\overline{W_i(r;z)}^{-1}.        \tag{3}
$$
If $r$ also splits the torus class fields of all first-conductor marks, then
$$
             E_i(r)=(a_r(B)-2)\sum_t m_t f(x(t)).                       \tag{4}
$$
Consequently (2) and (3) give a formula for $M_i(r)^2$ in the reduction of an actual norm-one number $W_i(r;z)/\overline{W_i(r;z)}$ times the rational factor in (3). In (4) the remaining integral sum is the lifted original one-prime first moment. If the usual original $p$-primary group is infinite then this sum is zero modulo $n$ by R2684, so the rational factor is an $n$th power.

For the independent choices of $q_1,\ldots,q_m$ of R2928 one can arrange, with **one common set of third markings**, that the $m$ rational corrections in (2) have independent Kummer residues modulo $n$ at the same new $r$, to arbitrary prescribed values. This remains possible while splitting all the torus class fields needed in (2) and (4), and imposing any compatible finite regular baseline unramified at the private primes used below. This independence concerns the quotient of the two opposite readings. Their product in (2) retains the native mixed term.

## Incoming and outgoing local frames

Represent a norm-$r$ arrow from $y$ into $x$ by the rational projective quaternion $\gamma$ for its Brandt double coset in the fixed $g_y,g_x$ frames. Thus for $L$ an outgoing line in the lattice of $x$ one writes $g_x h_{r,L}=\gamma g_y k$ up to center, where $h_{r,L}$ describes the sublattice and $y=y_{x,r,L}$. At $r$ the projective matrix $\gamma$ has an integral representative of determinant valuation one, image line $L$ modulo $r$, and a unique kernel line in the source chart of $y$. The index-$r$ sublattices give every line at $x$ once. Reversal by the projective inverse, integrally represented locally by the adjugate, gives every kernel line at a fixed $y$ once as the incoming arrows vary. The central scalar in the reversed ideal is immaterial at projective level; equivalently split its fixed old class. The neat projective marking makes the rational arrows well defined up to scalar. Exclude the finitely many places of the chosen frames.

For every rational direction $z_y\in\mathbf P^1(K)$ the pair $z_y,z_y^*$ is the two-eigenline pair of an embedded $K$ in $D$. For instance a rational quaternion carries the original direction $0$ to any given $K$-rational direction in this splitting; its other eigenline is the compact conjugate direction. For this torus at $y$ use the finite class field for the intersection of the conjugated old level with its finite ideles, modulo rational torus points and projective scalars. One can equivalently split a sufficiently large fixed ray class field. For $r$ splitting it, the local torus idele of valuations $(1,0)$ is represented by an element of the rational torus, modulo those integral old units. It thus gives a norm-$r$ loop at $y$ whose kernel is $z_y\bmod r$. Its image is $z_y^*\bmod r$, and its characteristic-zero projective map fixes $z_y$ exactly. Interchanging the two torus primes gives the opposite loop. Discard finitely many places where the opposite directions first coincide in reduction. By uniqueness of the incoming arrow with prescribed kernel these are the only exceptional arrows for the corresponding orientation. This argument allows a different fixed CM embedding at each vertex.

For an edge $\gamma:y\to x$ with image line $L_\gamma$, set
$$
        J_{i,\gamma}(T)=
          \prod_{\substack{t\text{ at }x\\
                           \phi_t(L_\gamma)\ne0,\infty\ {\rm modulo}\ r}}
                                           \phi_t(T)^{m_t}\in K(T)^\times,
 \qquad
        W_i(r;z)=\prod_{\gamma:y\to x}
                                     J_{i,\gamma}(\gamma z_y)^{f(y)} .        \tag{5}
$$
This omits exactly the invalid horizontal factors of the **original** second angular sum; it makes no omission dependent on the third direction. All evaluations in (5) are nonzero and finite outside the indicated finite exceptions. For an unexceptional arrow, $\gamma z_y$ reduces to $L_\gamma$ and every retained factor is a unit with precisely its prescribed value. On the one exceptional arrow at $y$, one has $x=y$, $\gamma z_y=z_y$ and $L_\gamma=z_y^*\bmod r$. All factors are retained there, since the fixed third pair avoids all first-prime marks even in reduction for large $r$. Relative to (1) this replaces $H_{i,y}(z_y^*)$ by $H_{i,y}(z_y)$ to the power $f(y)$. The opposite orientation interchanges the roles. This proves the first two equalities in (2), using all norm-$r$ edges.

Every rational quaternion commutes with the involution $T\mapsto -d/\bar T$, as one sees from the matrices with rows $(b,-dc)$ and $(\bar c,\bar b)$. Consequently
$$
       \frac{H_{i,y}(z_y)}{H_{i,y}(z_y^*)}
         =(-d)^{-\sum_{t\text{ at }y}m_t}\,
                                  N_{K/\mathbf Q}\big(H_{i,y}(z_y)\big).
$$
This gives rationality. Apply the same identity factor by factor to (5), where the omission set is independent of the third orientation, to obtain (3) with
$$
              E_i(r)=\sum_{\gamma:y\to x} f(y)
                      \sum_{\substack{t\text{ at }x\\
                                      \phi_t(L_\gamma)\ne0,\infty}}m_t.
$$
If the first marks are split too, each of their two horizontal neighbors returns to its same old vertex by the same torus class argument. For fixed $t$ the sum of $f$ over every other neighbor is thus $(a_r(B)-2)f(x(t))$. This proves (4).

## Simultaneously primitive rational corrections

Take the vertex $y_0$ in R2928 to have $f(y_0)\ne0$ in the chosen norm fiber; its argument applies to any vertex there. For each $i$, take one of the private marked zeros of $H_{i,y_0}$ of order $m_{t_i}$ prime to $p$. All the other functions are units at that mark. Choose different large rational primes $s_i$ split in $K$, away from every fixed field conductor, old data, the $q_j$, bad frames, and the finitely many collisions among the fixed marked directions. At a chosen prime of $K$ over $s_i$, require $z_{y_0}$ to specialize to the $i$th mark with contact of order exactly one, using a smooth local coordinate also if a mark is infinity. At the conjugate prime over the same $s_i$ choose a generic direction where all the functions are units. Choose it also to keep $z_{y_0}$ and $z_{y_0}^*$ distinct modulo $s_i$. At every other chart select the third direction generic at both places, avoiding all marks and their conjugates and keeping the two eigenlines distinct. There is room for the finitely many local exclusions, and weak approximation in $K$ gives fixed directions satisfying all conditions. They may also avoid the marks in characteristic zero.

The norm formula in (2) now gives
$$
          v_{s_i}\Xi_j=0\ (j\ne i),\qquad
          v_{s_i}\Xi_i=f(y_0)m_{t_i}\ \in\mathbf Z_p^\times .          \tag{6}
$$
These private valuations do not force extra ramification of the torus class fields of the chosen directions. Indeed two integral primitive representatives for their two eigenlines with distinct reductions form an integral basis locally at $s_i$. The split torus there is therefore diagonal on the full vertex lattice and its maximal compact units fix that lattice. The old level is maximal at $s_i$. Thus the torus class group quotient is unramified there. Its normal closure is still unramified since both split places were treated. The first-conductor torus fields are likewise unramified at the $s_i$ by choice.

Over the compositum of all finite Galois fields unramified at these $s_i$, adjoining fixed permitted old data if necessary, the valuations in (6) still prove residual independence. All $p$-power roots of unity are already unramified at the $s_i$. Ordinary Kummer theory gives the full product of $\mathbf Z_p(1)$ for these rational numbers. In particular at a finite level one can prescribe all the reductions' power-residue indices at once. Chebotarev supplies positive density of rational split $r$ with a chosen place, full old and marked splitting as above, and any compatible finite regular baseline; one may take the native $-I$ baseline when compatible with the chosen torus fields. To ensure the latter compatibility when choosing the third directions by weak approximation, impose distinct integral eigenlines at both places over an ordinary study prime, or an integral primitive conjugating quaternion at an inert study prime, to give maximal local torus level at $p$. The first $q_i$-fields are already prime to $p$ in conductor. The fixed old fields together with these torus class fields are then unramified at $p$ over $K$, and good large-prime CM inertia at the places over $p$ supplies the regular $-I$ on $A[p^a]$ with cyclotomic determinant one. This establishes the claimed simultaneous regular choices without imposing a condition on the value of (1).
