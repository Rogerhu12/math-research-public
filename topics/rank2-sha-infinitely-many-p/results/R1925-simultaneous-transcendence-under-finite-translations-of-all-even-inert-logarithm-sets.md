# R1925 — Simultaneous transcendence under finite translations of all even inert logarithm sets

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-simultaneous-transcendence-under-finite-translations-of-all-even-inert-logarithm-sets.md)。以下保留全部证明正文。

# Simultaneous transcendence under finite translations of all even inert logarithm sets

Use the two fixed rational diagonal rows $f_E,f_R$ for $E:y^2=x^3+225$ and $R:y^2=x^3-1800$ over $K=\mathbf Q(\sqrt{-3})$, with fixed denominators cleared as in [the inert common sign theorem](../notes/2026-12-11-one-sign-on-the-whole-inert-auxiliary-product-and-the-full-depth-diagonal-comparison.md). Let $p$ be **any sufficiently large study prime**, split or inert. Fix a topological generator $\gamma$ of the free local anticyclotomic group $\Gamma\simeq\mathbf Z_p$ and $T=\gamma-1$. At every good inert prime $t$ with $p\mid t+1$ fix a nonzero additive logarithm $\ell_t:C_t\to\mathbf F_p$.

For every finite set $S$ of these primes of even cardinality, **including the empty set**, and $A=E,R$, form the complete residual moments
$$
 H_{A,S}(g)=
   \sum_{(u_t)}\left(\prod_{t\in S}\ell_t(u_t)\right)
                        f_A\left(g\prod_{t\in S}t_{u_t}\right)\bmod p.        \tag{1}
$$
Here $t_{u_t}$ are the first neighbors. The empty moment is the original row. Denote by $F_{A,S}(T)$ the even signed series at inert $p$ and the ordinary stabilized series at split $p$, using (1) on the study-prime ray. These are exactly the series of the inert common sign theorem and [the ordinary comparison](../notes/2026-12-11-ordinary-sign-rigidity-and-the-single-missing-digit-at-an-anomalous-reference-prime.md) after taking the indicated mixed coefficient. The same recurrences define them for every $S$, since all the other local operations commute with the study adjacency.

For any finite list of **distinct** triples $(A,S,u)$ with $u\in\mathbf Z_p$ and nonzero coefficients in $\overline{\mathbf F}_p$, we prove
$$
            \boxed{\displaystyle
                \sum_{A,S,u} c_{A,S,u}(1+T)^u F_{A,S}(T)
                        \quad\text{is transcendental over }
                                    \overline{\mathbf F}_p(T).}              \tag{2}
$$
The list is nonempty. The lower bound on $p$ is independent of the list, even of the cardinalities of its sets. In particular all these series are linearly independent over the fraction field of the finite group-algebra sums $\sum_u c_u(1+T)^u$. Indeed a nonzero finite sum of distinct translates remains nonzero at a sufficiently high cyclic quotient by distinctness of its labels, and denominators can be cleared. The assertion concerns linear independence over that field and transcendence of individual sums. It makes no claim of algebraic independence.

## 1. Separating all auxiliary sets without an alphabet bound growing with the set

Use the fixed old double quotient modulo center with the common full torus stabilizers of the two rows at $2,3,5$. The only norm characters are the trivial character and $\chi_K\circ\operatorname{nrd}$. At the extra inert primes in use take the preimages of the complete compact tori in the projective residue groups. The moments descend to these covers because the log changes by an additive constant and $T_t f_A=0$. The origins do not matter. These levels retain all unit determinants, so the same two norm characters suffice. The same is true on adding at split places stabilizers of finite segments on the standard apartment. All measures below are the finite quotient probabilities from inverse stabilizer sizes or their adelic lifts.

We will use repeatedly the following fact. At a good prime $l$ where the current level is maximal, if a function is constant on the neighbors of every vertex in one prescribed norm component, it is constant on the component containing the endpoints. The adjacency squared graph is connected there. In characteristic zero its eigenvalue $(l+1)^2$ has only the constant eigenspace on this component, since the spherical bound on the complement of the two norm characters is $2\sqrt l<l+1$ by Jacquet–Langlands and Deligne. This is a connectivity argument and the conclusion about functions holds over any field. The input component is the other one at inert $l$ and the same one at split $l$.

No nontrivial linear combination of the two original rows is constant on the positive part modulo $p$. A constant combination there is zero by summing at the neighbors of a negative vertex at a fixed good inert prime with $p\nmid l+1$. At the identity $f_E$ vanishes and $f_R$ is a unit. The row $f_E$ is nonzero somewhere on the positive part by [the fixed sign calculation](../notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md), with a fixed nonzero value surviving modulo large $p$.

For a fixed set $S$, applying one logarithm to a nonconstant combination preserves nonconstancy on the opposite component. Otherwise vary the frame at that place in $\operatorname{PGL}_2(\mathbf F_t)$. Differences of translates of the log span all line functions of sum zero by Section 2 of the inert common sign proof. Thus every neighbor list before the operation would be constant, contradicting connectivity. Induction proves the assertion for each fixed set and either nonzero combination of rows.

In fact the moments for all sets of a given parity are independent modulo constants on the component of that parity. Induct on the size of their union. In a proposed relation choose a prime $t$ occurring in some set. Isolate the terms containing it. Their sum is one logarithm at $t$ applied to the combination of moments for the sets obtained by deleting $t$. The terms not containing it are spherical there. Hence varying the $t$-frame leaves the isolated sum unchanged. By the preceding paragraph the combination before applying the logarithm at $t$ is constant on the opposite component, so all its coefficients vanish by induction. The remaining relation is handled by the same induction. No principal level is needed at earlier primes in this argument, and no bound on $2^{|S|}$ is used.

## 2. Finite split translations

At any finitely many good split places other than $p$, let $d=(d_l)$ be an integer vector and $a_d$ the product of apartment translations by $d_l$, with a fixed orientation at each prime. Then the functions
$$
                        H_{A,S}(g a_d)
$$
for distinct triples $(A,S,d)$ of even parity are still independent modulo constants on the positive component.

For proof induct on the number of split places. At one such $l$ write the sum as $\sum_j h_j(g a_l^j)$, with $h_j$ spherical at $l$ and involving only the remaining places. Take the largest exponent with terms. Vary the end of the oriented segment at this exponent among all successors of its predecessor, holding the earlier vertices fixed. This is allowed by the compact subgroup fixing the segment up to the predecessor, which is transitive on the forward neighbors. In coordinates on a standard segment the unipotent matrices at the last vertex fixing the backward direction act by all translations on its other neighbors and can be chosen to fix the whole backward segment. Thus the furthest coefficient function has equal values on every list of forward neighbors. Every predecessor and every choice of backward edge occurs by varying $g$, so comparison with a common excluded edge gives equality for the whole neighbor list. The connectivity fact implies that $h_j$ is constant, contradicting induction. A single exponent is immediate by translation invariance of the component.

At ordinary $p$ we use functions of a directed $p$-edge $(x,y)$ in place of vertices. Replace every $H_{A,S}$ by
$$
                   H_{A,S}(y)-\bar\alpha_A^{-1}H_{A,S}(x),        \tag{3}
$$
where the bar denotes the unit root modulo $p$. Independence modulo constants persists. If the combined function were constant, the combination of terminal values would be equal for all endpoints with a common parent, contradicting Section 1 and the split translation argument. We can also vary a further spherical split place as in the preceding paragraph while retaining this edge at $p$.

## 3. Which translations are rational

Identify $\Gamma$ with the principal-unit part of the local unit torus modulo scalars, whose torsion part is $\Delta$ of order $p+1$ or $p-1$. Let $L\subset\mathbf Z_p$ consist of the $v$ such that $\gamma^v$, after some multiplication by $\Delta$, is represented by a global element of $K^\times$ up to local rational scalars. A rational representative has equal valuations at the two places over $p$ when $p$ splits. At each split prime $l\ne p$ take the difference of its two valuations. This gives an injection
$$
                              d:L\longrightarrow\bigoplus_{l\ {\rm split},\ l\ne p}\mathbf Z .
$$
Indeed two possible representatives differ projectively by a torsion element at $p$. Its conjugate ratio is globally a root of unity, so all split valuations agree. If every valuation difference is zero the conjugate ratio is an algebraic unit with complex absolute value one, hence a root of unity. This gives $v=0$. Multiplication of representatives proves additivity.

In the full tame sum a shift by $v\in L$ can thus be removed at $p$ by reindexing $\Delta$ and left multiplication by the inverse global representative. Outside $p$ the remaining right translations are exactly the split apartment shifts, with a common choice of sign for $d$. Inert places give compact torus units modulo center, including those in $S$, and the ramified prime three allows its whole torus. The old primes contain no split place. The same applies on directed $p$-edges since both endpoints are moved.

At every even radius use [Cornut–Vatsal, Corollary 2.10](https://personal.math.ubc.ca/~vatsal/research/Part2.pdf), exactly as in the two sign proofs. Given finitely many shifts, group them modulo $L$. Distinct classes and the distinct nonrational tame representatives inside each class give pairwise distinct elements modulo the $p$-rational subgroup. The six rational tame translates give equal values. All remaining translated coordinates can be independently specified on the positive component, at any fixed finite level away from $p$ needed for the split segments and with the directed edge at $p$ in the ordinary case. These levels still have the same norm components. One may restrict the varying wild label to **any fixed prefix**, taking its representative into the initial ray and using the corresponding open subgroup of principal units. These assertions apply at all sufficiently large even radii, with the threshold allowed to depend on all the finite data.

Consequently any nonempty translated linear combination of the raw even arrays (stabilized arrays at ordinary $p$) is nonconstant even inside any fixed prefix. For a single rational class of shifts use Section 2 for its distinct displacement vectors and hold the other independent coordinates fixed. At ordinary $p$ the extra factors $\bar\alpha_A^{-j}$ at radius $j$ are nonzero and cycle through a finite set. One may restrict throughout to a fixed infinite progression of even radii on which they are constant.

## 4. Exponentially many consecutive patterns, including for a rational generator

Fix the nonempty combination in (2). At even radius $j$ consider its actual array on the cyclic group of order $p^{j-1}$, using the full tame sum of (1) for inert $p$, and the stabilized sum for split $p$. The translation exponent $u$ is taken modulo $p^{j-1}$. Adopt the subsequence in Section 3. We show that for every $m$ and all sufficiently high levels on this subsequence the cyclic coefficient list has at least $\exp(c m)$ distinct blocks of length $m$, with $c>0$ independent of $m$. It suffices to prove this for large $m$.

If no nonzero integer lies in $L$, an index in the block involves only the finitely many classes of the shifts for that index modulo $L$. Two indices can share such a class only when their difference belongs to a fixed finite set, since the integer subgroup injects into $\mathbf Z_p/L$. A positive fraction of the indices therefore have disjoint sets of classes by greedy selection. Their values can be given two choices independently by Section 3. This proves the bound.

Now suppose $L\cap\mathbf Z=b\mathbf Z$ with $b>0$. Restrict to indices $0,b,2b,\ldots$ of the block. The classes of shifts are unchanged. Hold all but one class with terms, and all but one independent tame representative for that class, fixed in the simultaneous specification. Upon transporting the rational translations, the varying part of the list is, up to a common unit,
$$
                             W(g a_{n d(b)}),\qquad n=0,1,\ldots,            \tag{6}
$$
where $W$ is the finite combination in Section 2 for that class, with the edge convention (3) in the ordinary case. Constants in the individual entries coming from held coordinates do not change the number of patterns. Distinct shifts within the class give distinct displacement vectors. In particular $W$ is nonconstant.

Here are details showing positive entropy for these finite patterns. Choose a split prime $l$ with $d(b)_l\ne0$, reversing orientation to make $s=d(b)_l>0$. Write
$$
                      W(g)=\sum_i W_i(g a_l^i)
$$
with each $W_i$ spherical at $l$ and $i\le i_0$ for the largest index having terms. The function $W_{i_0}$ is nonconstant by Section 2, also with all other finite split shifts retained. Choose $g$ by normalized Haar quotient measure on the positive component. All these random variables are functions on finite quotients for a fixed pattern length.

For the entry $n$ in (6), the furthest vertex in the $l$-apartment is at $ns+i_0$. Condition on the quotient remembering the segment up to its predecessor, starting far enough back to contain all earlier vertices, and the required data at the other places. Include one earlier edge even if the pattern starts there. All previous outputs and all the other terms of this entry are now known. Refine by choosing the next forward edge. Before taking stabilizer orbits the choices are uniform among the $l$ successors by the segment stabilizer action. This computes the conditional law also on the quotient, since the mass of each orbit is proportional to its size. Equivalently one averages on the right by the compact subgroup fixing the remembered segment. The remaining value is that of $W_{i_0}$ on the new endpoint, translated at the other split places by $n d(b)$ there.

The mean conditional entropy is bounded below by a positive constant independent of $n$ and the length of the segment. Indeed the forward list for $W_{i_0}$ takes at least two values at some oriented predecessor edge. Otherwise it is constant on each full neighbor list by varying the excluded edge, contradicting the two-step connectivity fact. Such edges form an open set of positive measure. The distribution of the predecessor edge with the other local translations is the same for all $n$ by right translation invariance on this component. At an edge with two distinct values the entropy of the uniform list is bounded below in terms of $l$ alone. This proves the lower bound. Conditioning only on earlier outputs cannot lower it. By the entropy chain rule and the bound by log support size, the number of patterns is exponential in the number of retained indices. For each fixed length, the simultaneous specification of Section 3 realizes all these patterns at all sufficiently high levels: the finite segment stabilizers used at split places have all unit determinants. This proves the claimed bound in the second case as well.

## 5. Passing from the finite coefficient lists to algebraic series

Write $F$ for the series in (2), $N=p^{j-1}$ and $x=1+T$. In the ordinary case the lists just used are the coefficients in the basis $1,x,\ldots,x^{N-1}$ of $F(T)\bmod T^N$. In the inert case, up to a common sign, they are those of
$$
         T^{D_j} F(T)\bmod T^N,\qquad
         D_j=\sum_{2\le i\le j-2,\ i\ {\rm even}}(p-1)p^{i-1}.     \tag{7}
$$
Indeed the removed factor at index $i$ is the cyclotomic polynomial evaluated at $1+T$, reducing to the indicated pure power modulo $p$. Set $D_j=0$ in the ordinary case.

Suppose $F$ were algebraic over $\overline{\mathbf F}_p(T)$. All constants and the coefficients of an algebraic equation belong to some common finite field. By the [Christol–Kamae–Mendès France–Rauzy theorem](https://www.numdam.org/item/BSMF_1980__108__401_0/) its coefficients $c_k=[T^k]F$ are $p$-automatic. We recall why the change of basis and the moving truncation still give uniformly low complexity. The entry at $x^a$ is
$$
          \sum_{0\le k<N-D_j}
              c_k\,(-1)^{k+D_j-a}\binom{k+D_j}{a}.                 \tag{8}
$$
A finite machine reading the $j-1$ digits of $a$ from the least significant end computes (8), with the same machine for all the even $j$. Use an automaton for $c_k$ with least significant digit first and allowing high zero padding, by reversing the regular languages for each output and determinizing. At each step branch over the digit of $k$, keeping its automaton state and the carry for adding $D_j$. The digits of $D_j$ are periodic by position, equal to $p-1$ at odd positions counted from zero and zero elsewhere in the word of length $j-1$ when $j$ is even, or all zero in the ordinary case. Multiply the branch weight by the digit binomial from Lucas's theorem and the digit sign. Signs use digit parity since $p$ is odd. Discard a final carry and multiply by the coefficient automaton output. The sums of weights at each state give a deterministic finite state vector because the field is finite. This implements (8).

At any word length, every aligned block of $p^d$ consecutive indices has a fixed high part and a freely varying low part of length $d$. The high digits act by one of a bounded number of output maps on the finite state space. Thus the number of different aligned blocks at this scale is bounded independently of $d$ and $j$. For $p^{d-1}<m\le p^d\le N$, a cyclic length-$m$ block lies inside two successive aligned blocks and is determined by those blocks and a starting offset. The number of patterns is $O(m)$ with a fixed constant, contradicting Section 4. This proves (2).

In particular the two original mixed series for a fixed auxiliary pair cannot cancel after any nonzero finite combination of wild translations, even together with the empty and other even auxiliary moments. The conclusion concerns their entire reductions. A common factor $T$ in a specified subfamily is compatible with transcendence. The required nonzero specializations at zero for infinitely many study primes are still open.
