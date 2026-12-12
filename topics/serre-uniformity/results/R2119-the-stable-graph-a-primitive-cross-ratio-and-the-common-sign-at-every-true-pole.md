# The stable graph, a primitive cross-ratio and the common sign at every true pole

**Theorem (proved).** Use the [actual genus-three spectrum](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) of an exceptional $(E,p)$, $p>37$. For a rational quartic $C$ in that list write $\tau_C$ for the sign twisting its polarized threefold to its rational Jacobian. Reduce the indexing form to
$$
          rX^2-2sXY+tY^2,\qquad 0\le2s\le r\le t,\quad rt-s^2=2p .
$$
Assume $r\ge5$ and $s\ge2$. For **every** prime $q$ with $v_q(j(E))<0$, write $h=-v_q(j(E))$ and let $\psi_q$ be the quadratic character over $\mathbf Q_q$ twisting $E$ to its split Tate form. Then
$$
                       \boxed{\quad\tau_C|_{G_{\mathbf Q_q}}=\psi_q.\quad}       \tag{1}
$$
Thus the product of any two such descent characters is locally trivial at every true pole. The geometric stable fibre consists of three rational components. The vertex of valency four is joined by double edges to both others, with a single edge between those others. On its normalization, the cross-ratio pairing the two attachment pairs has **exact order $p$** in the residue field over the algebraic closure. Here the two branches of each pair are taken in order, up to reversing, so the ambiguity is inversion. We give the order of the arguments explicitly below.

The conditions discard $O_\epsilon(p^\epsilon)$ classes for every $\epsilon>0$. Indeed $r<5$ discards at most two, $s=0$ requires $rt=2p$, and $s=1$ requires $rt=2p+1$. The divisor bound suffices. In particular the assertions apply to a proportion tending to one by Siegel's lower bound. No assumptions on the remaining denominator primes, the binary image at $q$, or the parity of $h/p$ are needed.

## 1. The polarized period lattice

Work first over a completed algebraic closure at $q$. In the true-pole situation $q\ne p$ and $p\mid h$, as in the [simultaneous splitting calculation](R2119-simultaneous-splitting-of-the-main-pole-and-both-elliptic-contact-divisors.md) and its Tate inputs. Write $Q$ for the split Tate parameter, $v_q(Q)=h$. Identify the twist factor with $E$. In the notation of the exact spectrum put $n=2p$ and
$$
             M=\begin{pmatrix}a&nb\\nb&nc\end{pmatrix},\qquad ac-nb^2=1.
$$
First remove the graph at two by the change of elliptic coordinates
$$
              F:(P_1,P_2,P_3)\longmapsto(P_1,P_2+P_3,P_2-P_3).
$$
The remaining quotient of the Tate cube has kernel
$$
            H=\{(0,v+uv,v-uv):v\in E[p]\},
$$
where the original trace-zero $u$ has no eigenline. The pullback of the principal polarization to this intermediate cube has integral matrix
$$
              P=F^{-t}\operatorname{diag}(M,n)F^{-1},\qquad \det P=p^2 .
$$
In particular $H$ meets the toric $p$-torsion trivially: if $v,uv$ both lie in that line then $v=0$.

Consequently the analytic quotient still has torus $\mathbf G_m^3$, and its period group $\Pi$ is obtained from $Q^{\mathbf Z^3}$ by adjoining lifts of $H$. Projection to valuation vectors divided by $h$ is injective on $\Pi$ by that trivial intersection. The principal polarization identifies $\Pi$ with the character lattice $\mathbf Z^3$. On the old periods $Q^d$ the identification is $d\mapsto Pd$, by functoriality of the pullback polarization (the map on tori is the identity). Thus for a character $f$ the corresponding period $\pi_f$ has valuation vector $hP^{-1}f$: take its $p$-th power in the old lattice. Write $\mathcal Q(f,g)=g(\pi_f)$ for the symmetric multiplicative pairing of this polarized torus.

For $f=(x,l,m)$ put $y=l+m$, $z=l-m$. The lattice is $x,y,z$ integral with $y\equiv z\bmod2$, and the valuation quadratic form, divided by $h/p$, is
$$
              p f^tP^{-1}f=\frac{B(x,y)+z^2}{2},
 \qquad B(x,y)=nc x^2-2nbxy+a y^2 .                            \tag{2}
$$
Here $B$ is integrally equivalent to the original binary form by a signed interchange. The parity condition reads $z\equiv B(x,y)\bmod2$, as $a$ is odd.

Choose a reduced basis for $B$ as in the theorem and adjoin the negative of its sum. These three binary vectors have pairwise inner products $-s,-(r-s),-(t-s)$. Exactly two have odd norm: parity is a nonzero linear functional modulo two. Label the odd ones $v_1,v_2$ and the even one $v_3$. Write $k_{ij}=-B(v_i,v_j)$, using the bilinear form of $B$. Lift them to the four vectors
$$
                  e_0=(0,0,2),\quad e_1=(v_1,-1),\quad
                  e_2=(v_2,-1),\quad e_3=(v_3,0).
$$
Their sum is zero and any three are a lattice basis, since the binary vectors in any pair form a basis and $e_0$ generates the vertical kernel. The negatives of the off-diagonal pairings in (2) are
$$
       d_{01}=d_{02}=1,\quad d_{03}=0,\quad
       d_{12}=(k_{12}-1)/2,\quad d_{13}=k_{13}/2,\quad d_{23}=k_{23}/2 .   \tag{3}
$$
All but $d_{03}$ are positive by the assumptions. In particular the two orthogonal vectors $e_0,e_3$ have different lengths since their squared norms in (2) are $2$ and $B(v_3)/2\ge5/2$.

## 2. An off-diagonal period of exact order p

Choose the Tate basis $(\zeta_p,Q^{1/p})$ on $E[p]$ and write
$$
                  u=\begin{pmatrix}\alpha&\beta\\\gamma&-\alpha\end{pmatrix}
                  \qquad(\gamma\ne0).
$$
For $e_0$ the character in torus coordinates is $(0,1,-1)$, with $P^{-1}e_0=(0,1/p,-1/p)$ in those coordinates. Take $v=\zeta_p^{1/\gamma}$, so $uv$ is represented by $\zeta_p^{\alpha/\gamma}Q^{1/p}$. The period with this valuation is therefore
$$
          \pi_{e_0}=(1,\zeta_p^{(1+\alpha)/\gamma}Q^{1/p},
                             \zeta_p^{(1-\alpha)/\gamma}Q^{-1/p}).
$$
For $v_3=(x_3,y_3)$ in the original binary coordinates, $e_3$ has torus coordinates $(x_3,y_3/2,y_3/2)$. We obtain
$$
                       \mathcal Q(e_0,e_3)=\zeta_p^{y_3/\gamma}.    \tag{4}
$$
This exponent is nonzero modulo $p$. Indeed $B(v_3)\equiv a y_3^2\bmod p$. The three binary norms are $r,t,r+t-2s$, and
$$
           r+t\le 2p/r+5r/4\le2p/5+5\sqrt{8p/3}/4<p
$$
for $p>37$. Thus (4) has exact order $p$ even after reduction.

## 3. Recovering the stable graph from lengths and the unit

We explain the two pieces of the Mumford-curve period calculation we use. The curve has totally degenerate Jacobian by the Tate quotient. After stable reduction all components have genus zero, by the description of the connected Picard group of a nodal curve, and the dual graph has first Betti number three. Use split Mumford uniformization after finite extension. The integral cycle lattice of the skeleton with its signed shared-edge pairing is the polarized period lattice with valuation pairing. This identification is functorial for the Galois action, equivalently by the identification of the torus characters with graph homology. See Gerritzen–van der Put, *Schottky Groups and Mumford Curves*, VI.2, and [Morrison–Ren, Theorems 3.2 and 3.18](https://arxiv.org/pdf/1309.5243).

For two oriented simple cycles with disjoint vertex sets their multiplicative period reduces to one. For two edge-disjoint simple cycles meeting just at one vertex it reduces, up to inversion, to the cross-ratio of the corresponding two pairs of directions on that normalized component. In coordinates with directions $A,B$ for the first and $C,D$ for the second this is
$$
                         \frac{(C-A)(D-B)}{(C-B)(D-A)} .           \tag{5}
$$
For detail, in the theta product of Theorem 3.2 just cited, take primitive deck transformations $\alpha_0,\beta_0$ representing the two cycles. Group the factors of the ratio of theta products over double cosets $\langle\beta_0\rangle\backslash\Gamma/\langle\alpha_0\rangle$. The two cyclic subgroups have no conjugate nontrivial intersection since the cycles are distinct simple cycles. In each double coset, factors indexed by $\beta_0^j g\alpha_0^k$ compare the values at $\beta_0^{-j}z,\beta_0^{1-j}z$ of the ratio with zero and pole at $g\alpha_0^k a,g\alpha_0^{k+1}a$ in a projective coordinate. This follows by invariance of cross-ratio. Telescoping in $k$, then $j$, leaves (5) or its inverse at the endpoint pairs of $g$ times the first axis and the second axis. The convergent nonarchimedean product permits this grouping. Disjoint axes give residue one since their ends separate into the two pairs across a positive length segment. In the one-vertex case there is exactly one double coset of meeting axes: choose a lift of that vertex on each axis, and all choices differ by the two cyclic translations since the cycles are simple. At that lift the four reductions are distinct and give (5). This proves both assertions.

Now make a comparison metric graph with three vertices, double edges from the first to the other two, and one edge between those two. The two-edge circuits correspond to faces $0,3$ of a planar embedding, the two triangular faces to $1,2$. Give the edge between faces $i,j$ length $(h/p)d_{ij}$ for the five positive entries of (3). The oriented facial boundaries sum to zero, any three form an integral cycle basis, and their Gram matrix is exactly (3) with the scale restored. Hence its cycle lattice is the one computed above.

To distinguish the possible graphs it suffices to use simple circuits and orthogonality. In any positive metric graph the unoriented simple circuits are intrinsic to the lattice. They are the nonzero vectors up to sign whose only shortest representatives modulo twice the lattice are the vector and its negative. A simple circuit has this property by looking edge by edge at parity, since a cycle supported on it must be a multiple of it. Conversely split an integral flow into coherently oriented simple circuits by repeatedly following a nonzero edge until a vertex repeats and subtracting a circuit. With at least two summands, reversing one gives either a shorter vector or another shortest representative distinct up to sign.

The comparison graph has six such circuits, the two double edges and the four triangles. There is just one orthogonal pair, the double edges $e_0,e_3$. Indeed triangles oriented the same way on the single edge have all other shared edges oriented alike, and a triangle meets each double circuit in one edge. This count also excludes any splitting into nonzero orthogonal cycle summands from a bridge or cut vertex, as circuits in different summands are orthogonal and a splitting of rank three would give at least two orthogonal pairs. A bridge in a stable graph here has positive rank on each side by the valency bound. A loop gives the same exclusion.

For completeness a connected loopless stable genus-three graph has at most four vertices since all valencies are at least three. With two vertices it has four parallel edges and three orthogonal pairs of circuits. With three vertices it necessarily has multiplicities $2,2,1$ by the valencies $4,3,3$. With four vertices it is cubic, either $K_4$ with seven simple circuits or two disjoint double edges joined by a matching (a double edge forces the latter by the remaining degrees). In the matching case its two double circuits are orthogonal and vertex-disjoint. They would have to correspond to $e_0,e_3$ up to order and signs, so their period would reduce to one, contradicting (4). This proves the three-vertex assertion and (5) has the claimed exact order.

## 4. The descent sign

The local Galois action on the character lattice in (2) is the scalar $\psi_q\tau_C$ times the operation fixing $x,y$ and acting on $z$ by the Cartan sign $\varepsilon$. Indeed on the split Tate cube the three original characters transform by the common splitting sign and additionally the third by $\varepsilon$, the change $F$ carrying the latter action to the swap. The last graph quotient does not change the torus, and the Torelli twist multiplies by $\tau_C$.

In the actual graph the four-valent vertex is fixed. The other two are distinguished by the different lengths of their double circuits. Every Galois element therefore fixes all vertices and acts trivially on the rank-one quotient of the cycle lattice by the two double circuits: collapsing each parallel pair to one edge gives an oriented triangle with vertices fixed. On the other hand changing the sign of $z$ alone acts trivially on that quotient, since differences then belong to $\mathbf Z e_0$. Hence $\psi_q\tau_C$ must be trivial on the entire decomposition group, proving (1). This uses the unit in (4) in addition to the metric data. It gives agreement at all actual poles and leaves the global variation of the character open.
