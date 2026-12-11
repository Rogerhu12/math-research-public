# Two disjoint nearly square-root matchings for every original exceptional point

**Proved.** Fix $0<\epsilon<1/2$ and $c>0$. At every actual sufficiently large exceptional prime $p$ of a non-CM $E/\mathbf Q$ take a family of at least $cp$ different original rational [fourfold polarization classes](R2119-the-exact-rational-principal-spectrum-on-a-fourfold-with-no-geometric-jacobians.md), with one adjacent surface slope chosen for each class. There is **no condition on the height or denominator**. One can select two lists, each of length at least $\lceil p^{1/2-\epsilon}\rceil$, of incidences
$$
                              (\alpha,q,m,\Delta)
$$
with the following properties.

* Across the two lists together, the fourfold labels are distinct, the rational primes $q\nmid 6p$ are distinct, the primitive norms $m$ are distinct, and the imaginary quadratic order discriminants $\Delta$ are distinct.
* $v_q(J)\ge0$ and the specified graph surface splits after good reduction. One list has even trace, hence the corresponding fourfold decomposes. The other has odd trace, hence at $q$ the binary image of the decomposition group has order at most two and its sign equals the actual Cartan quotient character.
* Each splitting specializes from a characteristic-zero CM graph with the same projector data. One has
$$
        p^{1-\epsilon}<m\le|\Delta|<p^2,\qquad
        (\Delta/p)=-1,\qquad v_q(H_\Delta(J))>0.
$$
In the odd list additionally $\Delta\equiv1\bmod8$.

In fact outside $o(p)$ slopes the two height sums remain asymptotically $(1/3)H$ and $(1/2)H$ after removing **any prescribed** sets of at most $3p^{1/2-\epsilon}$ primes and of as many primitive norms, and removing all $m\le p^{1-\epsilon}$. The exceptional slopes may depend on the sets, with uniform bounds on their number. This last assertion also holds for the whole set of marked slopes.

## 1. Few slopes can use a prescribed large norm anywhere

For a positive splitting depth let $m$ be the squared length of the primitive pure generator $g$ as in [the truncated projector theorem](R2119-extracting-primitive-lifts-from-deep-polarized-splittings-over-truncated-valuation-rings.md). With $2F-\operatorname{Tr}F=z g$, write
$$
             (p-2k)^2+(\operatorname{Tr}F)^2+m z^2=p^2 .            \tag{1}
$$
For any given $m$ the bound on the number of slopes supported by that $m$ is valid **even in the union over all primes**:
$$
                 \#\{\alpha:\exists q,\ m_{\alpha,q}=m\}
                              \ll_\nu p m^{-1/2+\nu}.                \tag{2}
$$
Indeed (1) is independent of $q$, and the possible actions of $g$ on the original marking are the two signs of the square root of $-m$ in the same fixed nonsplit Cartan. For each signed representation and choice of this sign the slope is given by $(\operatorname{Tr}F+z g)/(2k)$ in the marked algebra. At $p$ this statement uses the extended field of finite flat endomorphisms, still acting faithfully. The [uniform ternary representation bound](R2119-a-uniform-square-root-saving-in-the-primitive-cm-direction-by-comparing-two-neighbor-primes.md) proves (2).

## 2. Removing a small cover from both height sums

Use [the two arithmetic height identities](R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces.md). Put $M=p^{1-\epsilon}$. The sum over all slopes of the contributions of primitive norms at most $M$ is $o(pH)$ by (2) of the truncated projector theorem with $\nu=\epsilon/8$. At two one may use the whole splitting contribution plus a bounded term for each slope, whose total is $O(p)$. Thus for all but $o(p)$ slopes deleting these terms costs $o(H)$, by the elementary averaging inequality (take a threshold equal to the square root of the relative total error times $H$).

For the prescribed larger norms discard every slope in (2) for any of those norms. The number discarded is
$$
              O_\epsilon(p^{1/2-\epsilon}p M^{-1/2+\epsilon/8})=o(p).
$$
For the prescribed primes include also $2,3,p$, increasing the number by at most three. At each such prime all depths with
$$
                           t_{\alpha,q}\log q>4\log p+\log 4
$$
come from one primitive direction by the commutator argument of the truncated projector theorem. If its norm exceeds $M$, discard all the slopes using that direction. By (2) the same $o(p)$ estimate applies. Otherwise these deep terms were already removed. Every remaining slope loses at most $O(p^{1/2-\epsilon}\log p+1)=o(H)$ from all the remaining shallow terms combined, using $p\ll H$ for large $p$. The possible dyadic error is bounded. The uniformity of every discarded count proves the stronger height assertion.

## 3. Selection and the actual discriminants

Build the lists one incidence at a time, first for even trace and then for odd trace. At each step prescribe all previously chosen primes and norms, and remove all previously used fourfold labels. The prescribed sets have the required sizes for sufficiently large $p$. There are still $cp-o(p)$ choices of a label for which the desired remaining height sum is positive. The positivity supplies a prime outside the prescribed set and a primitive norm larger than $M$ outside its prescribed set. This works through the last selection, since a slope determines the fourfold label.

For the selected direction take the optimal order
$$
             \mathcal O=\mathbf Q(g)\cap\operatorname{End}(\overline E_q)
$$
in the geometric endomorphism ring after good reduction. As in the single-direction argument, its discriminant is $-m$ or $-4m$, and $m$ is determined by this discriminant: it equals $|\Delta|$ for odd $\Delta$, and $|\Delta|/4$ otherwise. In particular the selected discriminants are distinct. The endomorphism $F$ lies in $\mathcal O$, and its order has discriminant
$$
                 (\operatorname{Tr}F)^2-4k(p-k)=-m z^2=\Delta f^2
$$
for some integer $f\ge1$. This proves $|\Delta|<p^2$ by (1), and inertness follows from the nonsquare action of the generator. For odd trace the left side is $1\bmod8$ since $k(p-k)$ is even, giving the claimed congruence.

By Deuring's lifting theorem applied to a generator of $\mathcal O$ the special endomorphism and hence $F$ lift on a CM elliptic curve with exactly that endomorphism order, by optimality (M. Deuring, *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*, 1941). Prime-to-$q$ torsion transports the marking, and the norm and congruence of $F$ give the same polarized splitting on the lift by [the graph test](R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md). This also gives the class-polynomial assertion. Finally the even-trace implication is the paired decomposition theorem via the same graph test, and the odd-trace sign assertion follows from [the local sign argument, §4](R2119-a-conic-unit-equation-for-many-odd-trace-contacts-and-local-agreement-of-the-two-sign-fields.md), which only uses the specialized odd-trace projector.
