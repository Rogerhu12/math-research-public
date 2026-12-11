# Simultaneous reduction indices and one algebraic test point for the mass on any set of true poles

Let $Y=X_0^{\rm ns}(2,p)$ be the normalized mixed curve, $r$ forget the binary line and $\pi:J_Y\to A$ be the optimal quotient for any orbit of newforms of exact level $2p^2$, trivial character and $w_{p^2}=+1$. Write $M=K_f$, $R=\operatorname{End}_{\mathbf Q}(A)\subset M$, $g=[M:\mathbf Q]$. Equivalently one may use the order of good Hecke operators in $M$. Fix a symmetric projective height $h_A$ and associated canonical height $\widehat h$ on $A$, with $h_A\le\widehat h+C_A$ and $C_A\ge0$. Use a relative closed immersion over $\mathbf Z[1/(2p)]$ with origin $[1:0:\cdots:0]$, as obtained by taking a high power of a symmetric relatively ample bundle and choosing a basis over this PID. The Rosati involution fixes $M$, since $\operatorname{End}_{\mathbf Q}^0(A)=M$ is totally real.

Suppose an original exceptional curve at sufficiently large $p$ has at least one true pole of $J=j(E)$. Let $L$ be its binary projective field, an $S_3$-extension, and $y_i$ the three points on $Y$ with the actual marking. Put
$$
       B_i=\pi([3y_i-r^*r(y_i)]),\qquad X=B_1,\qquad W=B_2-B_3,
       \qquad H=\widehat h(B_1)>0.
$$
By [the whole-augmentation theorem](R2119-the-whole-augmentation-of-the-original-small-lines-on-each-individual-mixed-new-quotient.md), $X,W$ are independent over $M$ modulo torsion. We will only use that independence. No upper bound on the standard multiplicity, nor any CM comparison, is needed.

Let $S$ be **any subset** of the true poles. For each $q\in S$ choose a place of $L$ making label one multiplicative. This is possible by transitivity. Write $b_q=-v_q(J)/(2p)$, so $b_q\ge1/2$ and $q\ge2p-1$. Choose a single positive integer $c$ killing the images of $[3d-r^*r(d)]$ for cusps $d$ of $Y$, by Manin–Drinfeld.

## 1. The lattice on the actual standard plane

In $A(L)\otimes\mathbf Q$ identify $(u,v)\in M^2$ with $uX+vW$. Let $\Lambda\subset M^2$ be the inverse image of $A(L)/A(L)_{\rm tors}$. It is a lattice containing $R^2$, by independence and finite generation. Fix a positive integer $t$ killing the torsion in $A(K)$ for all number fields of degree at most six. Such a $t$ exists by Northcott with canonical height zero. For $(u,v)\in\Lambda$ let $Z(u,v)\in A(L)$ be $t$ times any representative, well defined and additive.

Define the intermediate lattice
$$
     I_S=\{(u,v)\in\Lambda: Z(u,v)\equiv0
               \ \text{at every selected place over }S\}.
$$
Put $D=\operatorname{disc}(R)>0$. The three indices of interest are
$$
       cR\oplus R\ \subset\ I_S\ \subset\ \Lambda,\qquad
       T_S=[I_S:cR\oplus R],\qquad U=[\Lambda:cR\oplus R].
                                                                    \tag{1}
$$
In fact on the chosen Tate chart $y_1$ differs from the multiplicative cusp to depth $2b_q$, and $y_2,y_3$ from the **same** other cusp to depth $b_q$. These are the charts of §2 of the whole-augmentation theorem. The morphism $y\mapsto\pi([3y-r^*r(y)])$ extends on the good model by the Néron property. Consequently $cX$ belongs to the formal group to depth at least $2b_q$, and $W$ to depth at least $b_q$. Here depth is the minimum of the valuations of integral formal parameters, with $v_q(q)=1$. These bounds persist under all endomorphisms in $R$, which proves the inclusions in (1). No leading coefficient test is needed.

**Theorem.** For every such $S$ one has
$$
     \boxed{\displaystyle
       \sum_{q\in S} b_q\log q
          \ \le\ 24t^2H c D^{1/g} T_S^{-1/g}
                       +6 C_A+\log T_S .}                         \tag{2}
$$
Let $\mu_A>0$ be a lower bound for the canonical height of all nontorsion points over fields of degree at most six, again by Northcott. Then
$$
                     T_S\le U\le
                    \left(\frac{4 H c D^{1/g}}{\mu_A}\right)^g .    \tag{3}
$$
In particular $\log T_S=O_A(\log(2+H))$, with the curve and quotient fixed. The size of the support primes does not occur on the right. The index $T_S$ measures how many additional classes in the saturation of the plane vanish on this support.

*Proof.* Equip $M^2$ with the supremum norm in both sets of real embeddings. The height pairing makes $MX$ and $MW$ orthogonal: the transposition fixing label one fixes the former and negates the latter. The conjugate $B_i$ have equal height and sum zero, so $\widehat h(W)=3H$. Self-adjointness gives
$$
            \widehat h(uX+vW)
                \le H\big(\|u\|_\infty^2+3\|v\|_\infty^2\big).
$$
Here the height is extended to the real span of the Mordell–Weil group. The action of any element of $M$ has operator norm at most the maximum absolute value of its embeddings.

The covolume of $I_S$ in $\mathbf R^{2g}$ is $c^g D/T_S$. Minkowski on a cube gives a nonzero pair in $I_S$ of norm at most $(c^gD/T_S)^{1/(2g)}$. The same argument on $\Lambda$ with $U$ in place of $T_S$ and the lower bound $\mu_A$ on any representative gives (3). For the selected short pair in $I_S$ the single algebraic point $Z=Z(u,v)$ has
$$
             0<\widehat h(Z)\le4 t^2HcD^{1/g}T_S^{-1/g}.
$$
At every selected place $Z$ is formal and $[T_S]Z$ is $t$ times an integral combination of $cX,W$ by (1). Its depth is at least $b_q$. On this formal group multiplication by $T_S$ increases the depth by exactly $v_q(T_S)$, since $[L:\mathbf Q]\le6<q-1$. Indeed integration of invariant differentials gives a logarithm isometry on that ball, as the terms of degree $d$ have denominators dividing $d$. Thus $Z$ has depth at least $b_q-v_q(T_S)$.

Use one affine projective coordinate of this nonzero $Z$ which is not zero. It vanishes at the origin and is integral there at every selected place. The product formula for this same coordinate at all the selected places bounds the sum of the depths times $\log q$ by $6h_A(Z)$, dropping local degree factors at least one. Adding $\sum_{q\in S}v_q(T_S)\log q\le\log T_S$ proves (2). $\square$

## 2. Consequences for the combined residue image

For fixed curve and quotient, $\widehat h(B_1)\ll_A 1+h(J)$ by height comparison on the projective curve $Y$ for its finite map to the invariant line. Thus if
$$
                      \sum_{q\in S} b_q\log q\ge\epsilon h(J)
$$
for a fixed $\epsilon>0$, (2) and (3) give $T_S\ll_{A,\epsilon}1$. Equivalently, the image of the simultaneous reduction map
$$
                  \Lambda\longrightarrow
                \prod_{q\in S} A(k_q),\qquad (u,v)\mapsto
                       (\overline{Z(u,v)})_{q\in S}
$$
has order at least $U/O_{A,\epsilon}(1)$, where $k_q$ denotes the selected residue field. This holds separately on every subset meeting the displayed mass threshold and for every allowed choice of places. In particular at split primes one may choose the two nonmultiplicative labels in either order independently.

Here is a version with a fixed reference pair. Suppose $P_i\in A(L)$ are a nontorsion equivariant trace-zero triple and $s\in R$ nonzero satisfies $sP_i=dB_i$ modulo torsion with a positive integer $d$. Write $X_0=P_1,W_0=P_2-P_3$. The module $(d/s)R^2\subset\Lambda$ contributes the points generated by $tX_0,tW_0$. Its subgroup $(d/s)(cs)R^2=cdR^2$ is in $cR\oplus R$, of index $(cd^2)^g$ there. Hence the kernel of the simultaneous reduction map from $(R/csR)^2$ on $tX_0,tW_0$ has size at most
$$
                              (cd^2)^g T_S .                       \tag{4}
$$
Indeed that kernel identifies with $((d/s)R^2\cap I_S)/cdR^2$. Thus for a mass-carrying support and bounded $d$, all but a bounded index of the two copies modulo $s$ must survive together. This uses the residue image itself and does not bound its order merely by the product of the orders of the full groups of points.

## 3. One direction without the cuspidal exponent

For the direction $W$ alone let $\Lambda_W=\{v:(0,v)\in\Lambda\}$, $I_{W,S}=\{v:(0,v)\in I_S\}$ and $T_{W,S}=[I_{W,S}:R]$. Using the $g$-dimensional cube of covolume $\sqrt D/T_{W,S}$ in the same proof gives
$$
       \sum_{q\in S} b_q\log q
             \le18t^2 H D^{1/g}T_{W,S}^{-2/g}+6 C_A+\log T_{W,S}.
                                                                    \tag{5}
$$
At every true pole where the binary quadratic pair is ramified, the local inertia transposition negates the entire $W$-line. If $(0,v)\in\Lambda$, the point $Z(0,v)$ is negated exactly, since $t$ kills torsion. Thus its reduction is killed by two. On a support consisting of such primes one has $2\Lambda_W\subset I_{W,S}$, and $T_{W,S}\ge[\Lambda_W:R]/2^g$. Equivalently a mass-carrying set of these poles requires that the saturation index in this single direction be bounded.

These estimates allow a varying cubic or binary field. The constants still depend on the modular quotient, and the argument supplies no unconditional lower bound on $T_S$ for an arbitrary support.
