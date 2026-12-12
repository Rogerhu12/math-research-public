# R2518 — Quadratically many saturated Heegner translates from two absolute split primes and one growing cyclic norm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-quadratically-many-saturated-heegner-translates-from-two-absolute-split-primes-and-one-growing-cyclic-norm.md)。以下保留全部证明正文。

# Quadratically many saturated Heegner translates from two absolute split primes and one growing cyclic norm

Use the [fixed cyclic norm construction](../notes/2026-12-12-unit-heegner-derivative-norms-on-cyclic-groups-of-unbounded-study-prime-power-order-at-one-fixed-split-ideal-prime.md) and its [quantitative congruence sieve](../notes/2026-12-12-uniform-congruence-mixing-for-heegner-derivative-sums-on-closed-isogeny-walks-and-a-bound-on-the-remaining-ramified-classes.md). Fix $E:y^2=x^3+225$, a sufficiently large $p$ with $p\nmid \#E(\mathbf F_{p^2})$, and precision $m\ge1$. Choose the two original auxiliary primes $q,r$ inert in $\mathbf Q(\sqrt{-3})$ and $-1\bmod p^m$. One may use **the same two rational split primes $\ell=7,t=11$** for every $p,m$, by additionally taking $q,r\equiv1\bmod308$ and avoiding $p=7,11$. More generally fix any distinct good $\ell\ge7,t\ge5$ that have trivial reduced-norm component class at the original table level, for example squares modulo $q,r$. Any fixed number $b$ of independent marked ramified ideals can also be retained, avoiding these two primes.

There is a constant $c>0$ depending on the fixed data such that for every sufficiently large $a$, with $h=2p^a$, one can find a maximal Heegner field $F$ and ideal classes $s,u$ above $\ell,t$ respectively with the following properties. Write $A\simeq C_2^b$ for the marked ramified subgroup, $P=\langle s^2\rangle$, $Z=D_qD_rP[qr]$ for the genuine two-prime derivative and $H'=F[qr]$. Then $s$ has exact order $h$ modulo $A$, its order in $\operatorname{Cl}(F)$ is $h$, and for $k=\lfloor c h\rfloor$ the points
$$
                       u^i d s^j Z,\qquad
                      0\le i\le k,\quad d\in A,\quad 0\le j<h                        \tag{1}
$$
are jointly independent and generate a $p$-saturated subgroup of $E(H')/\mathrm{tors}$. In particular the order of $u$ modulo $A\langle s\rangle$ exceeds $k$. One obtains $\gg_{\rm fixed}p^{2a}$ independent points using powers of the same two split primes. The full $p^a$-norm rows give the identity matrix in the actual Witt reading at precision $m$. The number of unprescribed ramified rational primes in $F$ is still absolutely bounded independently of the fixed data. An arbitrarily small fixed loss $\gamma>0$ in the exponent suffices for $\gg_{\rm fixed} Q^{1/2-\gamma}/(\log Q)^3$ such distinct fields per $h$, $Q=\ell^h$, by decreasing $c$.

In the preceding fixed-prime result the number of independent translates after the $P$-norm was fixed *before* increasing $a$, with additional split ideal primes chosen to provide them. The present result allows their number to grow linearly with $h$ while keeping both rational primes fixed. We need a uniform gap for varying lengths of $t$-flags and for all Fourier characters of the complete prescription.

## A uniformly nonconstant character on $t$-flags

Take the original quaternionic graph, including the $b$ ramified lines and all the fixed local terminal frames other than the new $t$-flags. The rigid old modular marking removes every nonscalar automorphism. Write $V=W_m^{2^b}$ and $f(x)\in V$ for the actual table of the two-prime derivative at all subset quotients of these lines. As in the saturated-translates theorem one can choose the $b$ ramification primes so that $f$ is onto on the original component, and on every refined component above it. For $b=0$ the base surjectivity needs just one supersingular center with nonzero slope. Both $\ell,t$ preserve the original component; on refined levels they may move norm component by order two. All norm components encountered in what follows map to the same original one.

At $t$ mark a single cyclic subgroup of order $t^K$, and at its first line retain a compatible full projective frame modulo $t$ identifying that line with the first coordinate. The corresponding level has degree $O_{\rm fixed}(t^K)$ over the old graph, because a cyclic subgroup is specified by a nonbacktracking $t$-path of length $K$, and the additional frames modulo $t$ have fixed degree. Let $x_0,x_1,\ldots,x_K$ be the successive old targets of its prefixes. Put
$$
                   f_K=(f(x_0),\ldots,f(x_K))\in V^{K+1}.
$$
We claim there is $\delta>0$ depending on the fixed data, independent of $K$, such that on each relevant $\ell$-parity side
$$
            \left|\mathbb E\,\chi(f_K)\right|\le1-\delta
                      \quad\text{for every nontrivial }\chi\in\widehat{V^{K+1}}.     \tag{2}
$$
Expectations use the uniform measure on vertices. In a fixed refined component the underlying old starting vertex is uniform in its old norm component. Conditional on it, the distribution of $t$-flags is uniform on nonbacktracking paths from that vertex: $\operatorname{SL}_2(\mathbf Z_t)$ is transitive on primitive lines modulo $t^K$, and fixing the determinant-square class of the extra compatible projective frame gives the same number of choices at each line. Thus along those paths directed $t$-edges at each step have their uniform stationary marginal between the appropriate two old components. There are just finitely many old components and they are independent of $K$.

Write $\chi$ as a product of coordinate characters and take the last nontrivial coordinate $j$. If $j=0$, (2) follows from old surjectivity and finiteness. For $j\ge2$, condition through step $j-1$. The average at the last step ranges over the $t$ successors of that incoming edge, excluding its reverse, and all earlier factors have modulus one. For every nontrivial character $\chi_j$ there is at least one incoming edge where two allowed successors give different values of $\chi_j(f)$. Otherwise using $t+1\ge3$ one compares any two outgoing edges at a vertex by an incoming edge forbidding neither; the character would be constant across each vertex's neighbors. The relevant two-sided norm graph for the $t$-edges is connected by Jacquet–Langlands and the weight-two bound, including after making parity copies if the components coincide. Two-step paths connect its entire target side. The character would be constant on that whole side, in conflict with surjectivity. The same argument for $j=1$ uses the unrestricted first outgoing step. Each witnessing old incoming edge (or initial vertex) has a positive fixed stationary measure. The mean of unit phases on it has modulus strictly less than one. Taking the minimum loss over the finitely many old components and characters of $V$ proves (2), regardless of the preceding characters, by the triangle inequality conditioned on the preceding path. Extra coordinates after $j$ have trivial characters.

## Uniform mixing on the entire varying flag space

Consider $\ell$-edges on this $t^K$ level. The two alternating sums of $f_K$ are tracked on directed edges as before. For a pair of Fourier characters $(\chi_0,\chi_1)$ on $V^{K+1}$, write $w_i=\chi_i(f_K)$ on the two parity sides. Let $P_w$ act by weighted nonbacktracking averaging, weighting on arrival; arrival or departure conventions differ only by known initial and final entries. We prove exponential decay
$$
                    \|P_w^h\|\ll_{\rm fixed} \vartheta^h,\qquad
                 0<\vartheta<1, \quad(\chi_0,\chi_1)\ne(1,1),                         \tag{3}
$$
with $\vartheta$ independent of $K$ and of the pair. On each parity side the unweighted vertex angle bound on mean-zero vectors is $\rho=2\sqrt\ell/(\ell+1)<1$, uniformly in $K$. This is the same definite Hecke bound at $\ell$ on the selected norm component orbit. The parity duplication accounts for the constant and alternating-constant eigenspaces. Let $J_t,J_h$ denote the vertex-to-edge isometries by tail and head in this paragraph (the subscript on $J_t$ means tail).

Here are details ensuring a uniform operator bound even though these twisted operators can be nonnormal. Work on one parity at a time and normalize a vector $v_0$ to have norm one. Set $v_i=P_w^i v_0$ and write $v_i=J_t g_i+d_i$ orthogonally. With $r_0=1/\ell$, the exact successor computation gives
$$
              v_{i+1}=J_h(wg_i)+e_i,\quad \|e_i\|=r_0\|d_i\|,\qquad
              \|v_i\|^2-\|v_{i+1}\|^2=(1-r_0^2)\|d_i\|^2.
$$
Suppose $\|v_5\|\ge1-\epsilon$. For $0\le i\le4$ this bounds $\|d_i\|\le\eta=(2\epsilon/(1-r_0^2))^{1/2}$. For $0\le i\le3$ we therefore have
$$
                  \|(1-\operatorname{proj}_{J_t})J_h(wg_i)\|
                                                          \le(1+r_0)\eta .
$$
Since constants lie in both vertex spaces and the angle on their complements is at most $\rho$, $wg_i$ is within $(1+r_0)\eta/\sqrt{1-\rho^2}$ of a constant on its side. The same relations make $g_{i+1}$ within $C_\ell\eta$ of a constant: compare the two successive vertex pullbacks to the constant edge function and project isometrically onto $J_t$. For $i=1,2$ both $g_i$ and $wg_i$ are thus within $C_\ell'\eta$ of constants. The first constant has absolute value at least $1/2$ when $\epsilon$ is sufficiently small, because $\|g_i\|\ge1-\epsilon-\eta$. Dividing by it shows $w$ within $O_\ell(\eta)$ in $L^2$ of a constant at each of the two successive parities. On a side with nontrivial character, (2) implies squared distance to the constants at least $1-(1-\delta)^2$. Choosing $\epsilon$ sufficiently small, independently of $K$, gives a contradiction. Hence each five-step operator has norm uniformly less than one, proving (3). For the trivial Fourier pair the same uniform decay on the complement of parity constants follows directly by the two-step unweighted estimate of the congruence-mixing theorem, using just the mean-zero vertex angle bound. This also identifies the surviving constant part with uniform measure on the required terminal side.

## Long horizontal rows and the discriminant sieve

At the source retain the fixed local data of the cyclic norm theorem. The terminal state must match the initial cyclic $t^K$-line and the relative $t$-frame modulo $t$ must equal a determinant-one diagonal matrix with two distinct eigenvalues, in its adapted basis. Such a matrix exists for $t=11$; in the more general choice take $t\ge5$ with such a matrix (alternatively use the compatible regular split determinant class whenever available). The prescriptions have relative probability $\gg_{\rm fixed}t^{-K}$ on the appropriate norm component: the specified endpoint exists by a diagonal local norm-one unit preserving the whole line, and the total number of refinements of the fixed old state is $O_{\rm fixed}(t^K)$. The normalized uniform terminal probability of forbidding the reverse first edge in cyclically closing again costs at most $1/(\ell+1)$ of this main term. Fix an initial compatible state and sum over its first $\ell+1$ edges.

From (3), pointwise evaluation of a transition after $h$ steps costs at most $O_{\rm fixed}(t^{K/2})$ by normalized $L^2$ evaluation. Fourier inversion for any prescribed two complete tables gives a main term of size at least
$$
                 c_0 Q\,t^{-K}|V|^{-2(K+1)}
$$
and an absolute error $O_{\rm fixed}(Q\,t^{K/2}\vartheta_1^h)$ for some $\vartheta_1<1$. Indeed the phase-zero Fourier term supplies the stationary endpoint contribution divided by the order of the additive group, and the other terms have the uniform bound (3) after normalized Fourier inversion. Corrections for fixing the first edge, for summing on departure, and for the closing-edge condition are bounded old or endpoint unit factors and do not increase the norm estimates. This also works with arbitrarily prescribed entries, not only a delta row.

Choose $K=2k$, $k=\lfloor c h\rfloor$, with $c>0$ sufficiently small. Given any sufficiently small fixed $\gamma>0$, one may ensure $\gg_{\rm fixed}Q^{1-\gamma}$ cyclically nonbacktracking paths satisfy the full prescription and the terminal data, by decreasing $c$. We describe the sieve error because these paths no longer occupy a fixed positive proportion. With a squarefree new prime-to-level modulus $D$ the relative spectral estimate on the complement of the *whole* $t^K$-level pullbacks still saves $Q^{-1/20}$, independently of $K,D$ and of every Fourier pair. The old projection gives the same exact local factor $g(D)=\prod_{\lambda\mid D}2\lambda/(\lambda^2-1)$ times the actual unsieved count $X_h$. Starting evaluation now costs $O_{\rm fixed}(t^{K/2}D^{3/2})$. Thus the error is $O_{\rm fixed}(Q^{19/20}t^{K/2}D^3)$. Sum over $D\le Y=Q^{1/200}$. On making $c,\gamma$ sufficiently small this is $o(Q^{1-\gamma}/(\log Q)^2)$. For the same absolute lower-sieve parameter $v$ as in the congruence-mixing theorem, all the surviving unprescribed prime factors are at least $z=Q^{1/(200v)}$. The total cost of square divisors at larger primes is $O_{\rm fixed}((Q/z+Q^{3/4})(\log Q)^2)$ by factoring $T^2-4Q$ and the fixed-source optimal-embedding bound per trace. This upper bound has **no $t^K$ factor**: starting decorations were fixed and each undecorated cyclic kernel determines all transported prefixes. Take also $\gamma<1/(200v)$. We retain $\gg_{\rm fixed}Q^{1-\gamma}/(\log Q)^2$ closed walks of maximal intersection order with at most the same absolute number of extra ramified primes. For any larger requested loss use the smaller one. All exponents in the cutoff and the bound on additional ramification remain absolute; the permitted $c$ may depend on $p,m$ and the original marked data.

For a fixed surviving field there are at most four possible elements of norm $Q=\ell^h$ with precisely valuations $h,0$ or $0,h$ at its split prime and no other positive valuation, because its units are $\pm1$. The number of optimal embeddings at the old source is $O(h_F)$ by Deuring or the optimal embedding formula, even after forgetting all the levels. The initial markings are fixed and any one composite with cyclic kernel specifies its chain. Thus each field contributes $O(\sqrt Q\log Q)$ walks by the imaginary quadratic class number bound and $|\operatorname{disc}(F)|\le4Q$. This gives the field count in the statement.

At $t$ the terminal endomorphism has distinct eigenvalues modulo $t$ and preserves the marked cyclic line modulo $t^K$. Such a line is necessarily its first eigenline through that full precision: the two integral projectors over $\mathbf Z_t$ are polynomials in the matrix with unit eigenvalue difference, so preserve the line, and reduction selects the first one. Equivalently the graph of a homomorphism between distinct eigensummands is stable only for the zero homomorphism. Thus all the prefixes in the physical table are the actual successive powers of a **single** ideal above $t$ of the maximal order of $F$. The other local maximality and Hodge readings, the cyclic succession at $\ell$ and the complete Mordell–Weil Kummer interpretation are exactly those of the fixed cyclic norm theorem, with no change in the conductor-$qr$ field.

## Independence of the whole rectangle

At the even positions of the length-$h$ $\ell$-cycle prescribe the *sum* of the table to be
$$
         j_m\!\left(N_P\,u^j d Z\right)
                      =\mathbf1_{j=k}\,\mathbf1_{d=1},\qquad
                                           0\le j\le2k,\ d\in A;
$$
here the sum means the even powers of $s$ until its order is identified. At the odd positions prescribe every entry to be zero. At coordinate $j=k$, summing over $A$ shows that the even sum one and odd sum zero force the order of $s$ modulo $A$ to be $h=2p^a$, by the period argument. The endpoint gives $(\pi)=\mathfrak l^h$ and hence the same order of $s$ in the class group. The actual full $P$-norm of the cyclic orbit is now the indicated even sum, independent modulo $p^m$ of the conductor-kernel ambiguity in lifting $s$.

Apply $j_m$ after the test translations $u^{k-i'}d' s^{-\epsilon'}$ to the full norms $N_P u^i d s^\epsilon Z$, for $0\le i,i'\le k$, $d,d'\in A$ and $\epsilon,\epsilon'\in\{0,1\}$. The complete matrix is the identity: the horizontal index is $k+i-i'\in[0,2k]$, equal to $k$ exactly at $i=i'$, and changing the parity by an odd shift uses the zero odd sum. On reducing modulo $p$ the norm of the regular module $\mathbf F_p[P]$ is its socle generator. Injectivity on the resulting $2|A|(k+1)$ socle coordinates yields injectivity of the full free module, proving independence of all (1) modulo $p$ and torsion. This implies the asserted integral $p$-saturation and the lower bound on the order of $u$ modulo $A\langle s\rangle$.

The second direction now has length proportional to the first one without an increase in the number of fixed split primes. Its full order is uncontrolled. The complete Hilbert trace additionally sums the many other classes of the selected maximal fields, so the rectangle alone does not decide the rational usual $p$-primary group.
