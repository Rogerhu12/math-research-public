# R1875 — Large final rank with all first edges and actual path multiplicities in one-line transport packets

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-large-final-rank-with-all-first-edges-and-actual-path-multiplicities-in-one-line-transport-packets.md)。以下保留全部证明正文。

# Large final rank with all first edges and actual path multiplicities in one-line transport packets

Use $M,p,q,r,\mathcal V,\Lambda_M$ and the actual starting fields $A_M(P,\cdot)$ of [the equal-length path calculation](../notes/2026-12-11-large-rank-after-the-final-lattice-sum-on-equal-length-paths-with-one-actual-initial-edge.md). We keep one fixed starting lattice and its spin returns, as specified precisely below. We now group **all first edges and all paths** using only the endpoint transport modulo $r$ and its action on **one** fixed line modulo $r^2$. There is no $p$-label, choice of first edge, intermediate marking, or division by a multiplicity in the output.

Here is the packet convention. Use the rational spin group acting in the orthogonal space and let $\Gamma$ be the image of its rational elements preserving $M$ away from $q$ and acting as the identity on $M/60M$ at the old completions. Root the $q$-tree at $M$. Consider all nonbacktracking paths of length $n>0$ from $M$ to any $\gamma M$ with $\gamma\in\Gamma$. This $\gamma$ is unique since vertex stabilizers are finite and the congruence at three is torsion-free. Retain the following labels, writing transport in the outgoing convention:
$$
                    \boxed{\quad
                  \big(\gamma_r\bmod r,\ \gamma_r\widetilde S\bmod r^2\big).
                    \quad}                                         \tag{1}
$$
Here $\widetilde S$ is a single fixed lift of a point of the projective line in the unramified Hermitian model at $r$. Given the first entry the second has only $r^2$ possibilities. The first $q$ edge $P$ of a path supplies the same full field $A_M(P,\cdot)$ as before, with all its prescribed weights. Transport it back by the endpoint identification and apply $\Lambda_M$. In each column (1) sum these series over all the paths in the packet with their **actual integer multiplicities**.

For every sufficiently large $r$ one can choose $\widetilde S$, the same for the whole matrix, and an infinite arithmetic progression of even lengths such that the rank of these packet columns is
$$
                              \gg_\epsilon r^{1/2-\epsilon}         \tag{2}
$$
for each fixed $\epsilon>0$. The rows used are the small prime rows of the equal-length calculation. For precision one can use the range (3) there with any fixed $0<\delta<1/4$ and obtain a constant times $r^{1/2-\delta}/\log r$. The choice of line is allowed to depend on the range. At the large lengths in the progression every packet supporting a nonzero column contains arbitrarily many paths as the length grows. In particular the assertion is about rank after genuine summation modulo $p$.

## 1. The reference length and uniqueness at two digits

Put $d=q^2+1$, $Q=q^2$. Take an even integer
$$
                           n_0=\tfrac{39}{10}\log_q r+O(1).
$$
At this length distinct returns have distinct **full** transports modulo $r^2$. To see this, let $K=\mathbf Q(\sqrt{21})$ and realize the spin group as the restriction of scalars of the norm-one group of the even Clifford quaternion algebra over $K$. It is definite at both real embeddings and split over the unramified quadratic completion at $q$. A spin lift $x$ of a return has $q$-elementary divisors $q^{n_0/2},q^{-n_0/2}$ in the model of the equal-length calculation. Hence $q^{n_0/2}x$ belongs to one fixed integral lattice of the rational Clifford space. At the other finite places this uses just compactness of the inverse images of the integral orthogonal stabilizers and the standard integral orders at all but finitely many places. At infinity $x$ lies in a fixed compact set.

If two such transports agree at $r$ modulo $r^2$, their spin lifts can be taken to agree up to sign modulo $r^2$. Indeed the spin action at $r$ is the projective action of $\mathrm{SL}_2$ over the unramified quadratic integers. Its congruence kernel in projective action at this precision consists of scalar reductions, necessarily $\pm I$ for determinant one and odd $r$. Equivalently use the étale spin kernel in the orthogonal action. After choosing the sign,
$$
                   \frac{q^{n_0/2}}{r^2}(x_1-x_2)
$$
lies in the same fixed lattice and has real norm $O(r^{-1/20})$. It must vanish. Thus the return endpoints coincide, and the nonbacktracking paths in the tree are identical.

## 2. Most one-digit transports occur with any chosen first edge

The images on $M/pM$ and $M/rM$ are independent finite spin images $G_p,G_r$ by strong approximation as in the equal-length calculation. In particular $G_r=\mathrm{PSL}_2(\mathbf F_{r^2})$ in the action on the directions. Let $Y$ be the quotient of the tree by the kernel in $\Gamma$ of the combined reduction. It is a connected bipartite $d$-regular graph with
$$
                    |Y|=|\Gamma\backslash\mathscr T|\,|G_p|\,|G_r|
                                \asymp_{p,q} r^6 ,
$$
where sizes of graphs count vertices. Above the base vertex its lifts are indexed by all $g=(g_p,g_r)\in G_p\times G_r$.

We use the Ramanujan bound $2q$ on the adjacency spectrum of $Y$ off the two constant-on-parts directions. We recall why it applies to these norm-one congruence quotients. The quaternionic description above and strong approximation identify the vertex functions with compact-open invariants in the definite norm-one adelic quotient, using the two vertex types at $q$. The radius-two Hecke operator at $q$ on either part is adjacency squared minus $d$. Each of these norm-one spaces is obtained by restricting automorphic functions on the multiplicative group of the same quaternion algebra with trivial infinite component. In fact the compact quotient of the norm-one group modulo its infinite group embeds into the multiplicative-group quotient modulo the infinite group. In checking injectivity the rational multiplier must have norm one by its finite components. These quotients are compact totally disconnected spaces, and a locally constant function on the closed subset extends to a locally constant function on the ambient space, hence to one at some finite level. Restrict the resulting finite sum of automorphic constituents. Characters are trivial on the norm-one group. All other constituents transfer by Jacquet–Langlands to parallel weight two and are tempered at $q$ by [Blasius, *Hilbert Modular Forms and the Ramanujan Conjecture*](https://arxiv.org/abs/math/0511007). Their local restrictions are tempered as well, since modulo the center the norm-one image has finite index. Here the local smooth restrictions decompose into finitely many irreducibles by the same finite-index description. On a tree of degree $Q+1$ the radius-two spherical eigenvalue in a tempered representation is $Q(z+z^{-1})+Q-1$ with $|z|=1$, by the spherical Hecke formula. Thus adjacency squared has eigenvalues at most $4Q$ on these constituents. The two exceptional constant-on-parts directions give $\pm d$ by connectivity and bipartiteness.

Fix temporarily a first edge $P_0$ at $M$. For each first edge $P$ let $w_n$ count paths in $Y$ of length $n$ with that first edge, as a vector on the endpoints. If $x,y$ are the source and target of $P$, and $A$ is adjacency, then
$$
      w_1=\mathbf1_y,\qquad w_2=A\mathbf1_y-\mathbf1_x,\qquad
                      w_n=A w_{n-1}-Qw_{n-2}\quad(n\ge3).
$$
The recurrence on an eigenvalue of absolute value at most $2\sqrt Q$ has normalized Chebyshev factors bounded by $n+1$. Removing the two part-constant components therefore gives
$$
        \sum_{v\in Y}\left| w_{n_0}(v)
                -\frac{2Q^{n_0-1}}{|Y|}\mathbf1_{v\text{ on the part of }x}
                            \right|^2
                 \ll_q n_0^2 Q^{n_0}.                               \tag{3}
$$
The mean on the allowed part is $\asymp_{p,q}r^{9/5}$. Restricting the error sum to the fiber over the base vertex, which is a fixed positive fraction of the graph, shows that all but
$$
                         O_{p,q}(r^{-9/5}\log^2 r)                 \tag{4}
$$
of the $g_r$, as a proportion, satisfy both of the following.

* For every $g_p$ there is a return with pair $(g_p,g_r)$ starting with $P_0$.
* The total number of returns with this $g_r$, summed over all $g_p$ and over **all** first edges, is at most $r^{19/10}$.

Indeed the fraction of zero entries for $P_0$ is bounded by the variance divided by the squared mean. For the upper bound exclude entries larger than $r^{19/10}/(d|G_p|)$ in each of the finitely many counts. This costs $O_{p,q}(r^{-2}\log^2 r)$. We refer to the remaining $g_r$ as good.

## 3. A single observed line and the rank after summation

For every good $g_r$ nominate one reference return starting with $P_0$ for each $g_p$ at that $g_r$. At this stage nomination is only for proving the rank. The actual packets will use all returns.

For any two different returns with the same $g_r$ their relative projective transport modulo $r^2$ is $I+rX$ with $X$ nonscalar modulo $r$, by Section 1. It has the same action as the identity on a lifted line exactly if the residual line is an eigenline of $X$. Thus at most two of the $r^2+1$ residual lines fail to distinguish the two returns, independently of the choice of lift. For a uniform random line the probability that even one of the $|G_p|$ nominations collides with another return in its packet is
$$
              \le \frac{2 |G_p| r^{19/10}}{r^2+1}
                             \ll_p r^{-1/10}.
$$
Choose twenty such lines independently. The probability that none separates all nominations at this good $g_r$ is $O_p(r^{-2})$. By averaging there exists a list of twenty lines for which the set of $g_r$ missed by every test, including the earlier exclusions, has proportion at most (4). For every remaining pair $g$ the combined list of packet matrices therefore contains the final sum of the single transport $g$ of the fixed actual $F=A_M(P_0,\cdot)$. This follows from its isolation in at least one packet at the reference length.

Here is the loss in span from discarding the exceptional transports. The translates of $F$ under $G_p\times G_r$ span $\mathcal V$ by the simple-module argument of the equal-length calculation. Take a basis of translates. A uniform common group translate of this basis is still a basis and loses in expectation at most
$$
                       O_{p,q}(r^{1/5}\log^2 r)
$$
members to the exceptions, since $\dim\mathcal V=4r^2$. Thus the codimension of the available span is at most this amount, over the field of characteristic $p$. This counting expectation involves ordinary rational numbers. It needs no group-order division in the coefficient field.

On the rows (3) of the equal-length calculation the full $\Lambda_M$ has rank $\gg_\delta r^{1/2-\delta}/\log r$. Restricting its domain loses at most the displayed codimension. For $\delta<1/4$ the loss is lower order. The combined rank of the twenty packet matrices is therefore at least a fixed positive multiple of that full rank, so **one** of the twenty global choices of line has at least a twentieth of this lower bound. Choose that line and retain any one of its lifts for (1). All labels of the test are now fixed, with every first edge included.

## 4. Actual multiplicities at unbounded lengths

Pass temporarily to the finite graph also recording the transport modulo $r^2$, as well as the auxiliary $p$ reduction. Its directed nonbacktracking transition matrix is invertible modulo $p$. Indeed after permutation of the incoming and outgoing coordinates the blocks at each vertex are the all-ones matrix minus the identity of size $d$. Its determinant is up to sign $d-1=q^2$, a unit. The transition matrix over $\mathbf F_p$ consequently has finite order $h$.

For all $n\equiv n_0\bmod 2h$ every count by first edge, full transported endpoint and last edge is congruent modulo $p$ to its count at $n_0$. The transported field depends only on the first edge and the two residual actions at $p,r$. Hence summing these congruences over the omitted labels shows that the matrix with exactly (1) as its columns is **identical modulo $p$** to the reference matrix. Every actual path contributes with multiplicity one before taking the sums. Moreover the directed graph is irreducible of period two by the elementary argument in the equal-length calculation, so the integer counts in the admissible parity classes tend to infinity by Perron–Frobenius. This proves the claim on genuine multiplicities.

Equation (2) is a lower bound after the full vector sum on $M$, with the remaining columns distinguished by one endpoint packet. It leaves open the sum with all these packets combined, as well as the final sum over receiving classes required for the original usual-primary assertion.