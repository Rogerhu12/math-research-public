# Exact ordinary swapped valuations away from complete splitting

Use the actual graph, the notation of [the ordinary free-mark calculation](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md), and the field $F=K\mathbf Q(E[2])$ of the [matching theorem](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md). At a place over $q>7$, $q\ne p$, normalize $v(q)=1$. Assume potentially good ordinary reduction and a nontrivial decomposition group in $F$. Write
$$
           R_{a,b}=\frac{s_{(a,a,b)}}{s_{(a,b,a)}}\qquad
                    (a,b\in E[2]\setminus\{0\},\ a\ne b)
$$
for one retained polarization. The $s$ in this formula are the individual weight-eight forms, hence use sixteenth powers.

**Theorem (proved).** If any of the six valuations is nonzero, the special fibre is a triple elliptic product. Write $n=2p$, $d=e^2$, $m=n-e^2 L=|\Delta|k^2$ as in the ordinary free-mark calculation. In particular $q\mid L/2$. Let $c_0$ be the Serre–Tate parameter of the lifted original elliptic curve over the good extension, $u=v(c_0-1)$. The nonzero valuations are precisely the two in the row $a=N$ of the nonzero nilpotent direction. They have the same sign and value, with
$$
               |v(R_{N,b})|=16\min\{v_q(L/2),u\}
                                 \le16\log_q p .                 \tag{1}
$$
Here $u$ is finite and does not depend on the generator choices. In particular for every fixed $a$ and the other two labels $b,c$ one has
$$
                        v(R_{a,b}/R_{a,c})=0                      \tag{2}
$$
at **all** the indicated ordinary places, including when the reduction is indecomposable.

## 1. The local action

Indecomposable fibres cannot contribute by the matching theorem, and the ordinary free-mark calculation excludes $1+2$. Thus assume a triple with some nonzero valuation. By that calculation $\Delta$ is even, $t=ek$ odd, and exactly four free marks vanish, with the repeated label $N$, since $d=e^2\equiv1\bmod4$.

The local action on the original geometric elliptic fibre is through automorphisms for inertia and a Frobenius isogeny for a lift of arithmetic Frobenius. This follows by the same good-model descent as in [§0 of the supersingular bound](R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations.md), without using the trace. These operators all belong to the commutative endomorphism ring $\mathcal O$ and have degree prime to $2p$. On $p$-torsion they commute with the marked operator by [the exact ordinary criterion](R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold.md). Thus the Cartan sign is trivial on the decomposition group. On $E[2]$ the group acts through the units of $\mathcal O/2=\mathbf F_2[\epsilon]/\epsilon^2$, so nontriviality in $F$ means it fixes $N$ and interchanges $b,c$. Every projector is locally fixed, because the action in the original coordinates is by a common scalar from the CM field on the three factors. The two exchanged marks $(N,N,b),(N,N,c)$ are therefore odd on the same two planes, and have equal valuations. The same holds for their last-two swaps.

The first elliptic plane is the fixed one of the CM involution and the other two are exchanged. Modulo two the involution on the projectors is conjugation by the last-two swap since the CM discriminant is even. This swap preserves the base quadratic refinement and acts on the labels by the same permutation. Thus the two pairs just found occupy the groups odd on $1,2$ and odd on $1,3$, respectively, after a possible relabeling. Within each pair the residual even characteristics on the remaining elliptic factor are distinct, by uniqueness of the odd elliptic refinement. This permits use of [the two-null ideal](R2119-two-theta-nulls-generate-the-mixed-product-ideal-at-a-triple.md).

## 2. Three Serre–Tate exponents

Use the notation $x_i,y_i,z_i,G,D,h$ of §4 of the ordinary free-mark calculation, so $z_i=(x_i)_3$, $y_i^t$ are rows of the inverse basis matrix, $D=\operatorname{diag}(1,1,-1)$, and $h^2=-m$ in the chosen étale embedding. Put
$$
               a_0=v_q(e),\qquad B=v_q(L/2)>0 .
$$
Then $h$ is a unit as $m\equiv n\not\equiv0\bmod q$. The two valuations of $z_2,z_3$ sum to $2a_0+B$. Their minimum is exactly $a_0$. Indeed for $j=2,3$ one has
$$
             h z_j=-e(w_1(x_j)_1+w_2(x_j)_2).
$$
If both valuations exceeded $a_0$, both columns would reduce to the same one-dimensional binary kernel of the primitive row $w^t$ with vanishing third entry, contrary to their independence modulo $q$. Reorder the two columns so that the valuations are $a_0,a_0+B$.

Write $b_{ij}=x_i^tG x_j$. The identity $b_{1j}=-2hz_j$ gives the valuations of $b_{12},b_{13}$. Moreover $x_3$ is a unit multiple of $DG^{-1}y_2$, so $b_{23}$ is a unit multiple of
$$
               x_2^tD y_2=1-2z_2(y_2)_3
                        =1-2m'/n=m/n,\qquad m'=(n-m)/2 .
$$
Thus $b_{23}$ is a unit.

A good extension of ramification index at most six suffices for this elliptic curve after unramified base change. Indeed for an integral short equation $Y^2=X^3+A X+B_0$ and discriminant valuation $v_0$, integrality of $j$ and $j-1728$ gives $3v(A),2v(B_0)\ge v_0$, at least one an equality by the discriminant formula. Rescale by an element of valuation $v_0/12$ to obtain unit discriminant. Its required ramification index divides four or six. Consequently $u\ge1/6>1/(q-1)$ if finite. The parameter is not one, since that would make all mixed parameters trivial and the lift a product. Changing étale generators powers the parameter by a $q$-adic unit and preserves $u$. For $s_{ij}=c_0^{b_{ij}}-1$ the usual logarithm and exponential isometry now gives
$$
             v(s_{12})=u+a_0,\qquad v(s_{13})=u+a_0+B,
                              \qquad v(s_{23})=u .
$$

## 3. No unaccounted higher cancellation

Each of the first two theta-nulls has the same valuation, so that valuation equals their minimum. The two-null ideal gives $u+a_0$ for the pair odd on planes $1,2$. For the pair odd on $1,3$ it gives
$$
          \min(u+a_0+B,\ 2u+a_0)=u+a_0+\min(B,u).
$$
These identities concern ordinary sections before taking powers. Primitive choices of trivializations differ by units, and common Hodge normalizations cancel in the ratio. Taking the sixteenth powers proves (1). All other free marks have nonvanishing reductions and the two rows in (2) with $a\ne N$ consist of units. This proves the assertion.
