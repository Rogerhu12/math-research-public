# An unavoidable elliptic contact on the original curve, with no auxiliary neighbor

**Proved.** For every non-CM rational elliptic curve $E$ with a sufficiently large exceptional prime $p$, there is a rational prime $q\ge5$, $q\ne p$, at which
$$
           v_q(J)>0\quad\text{or}\quad v_q(J-1728)>0,
                     \qquad J=j(E).
$$
This is a finite, noncuspidal contact on the **original** curve even when $J$ has poles. A prime ramified in the true Cartan field $K$ outside six always works. If there is none, $q$ can be taken to be 5 or 7.

Consequently the [individual-system theorem with a bounded solvable attachment](R2119-every-specified-hecke-system-on-a-bounded-solvable-attachment-of-the-original-marking.md) and its [localization conclusion](R2119-transporting-the-actual-detected-logarithm-to-every-ordinary-place.md) hold over the smaller actual field
$$
                 \mathbf Q(\mathbf P E[p],\mathbf P E[3^{2s}])
$$
with no $E[2]$ attachment and no two-neighbor. In the source of (2) there, $\Omega$ can always be a singleton. In fact the same argument for odd central characters supplies the logarithm over the actual $3p$ marking in §§2–4 of [the level $9p$ result](R2119-two-odd-central-types-and-a-positive-triple-product-zero-for-every-individual-form.md) without either local good-twist condition. We separate this arithmetic consequence from the analytic conductor condition in §5 of that result.

## Forced contact

By [R15](R15-ramification-splitting-and-cube-numerator.md) the field $K$ is imaginary quadratic and $p$ is unramified in it. A ramified prime $q\ge5$ cannot be a pole: after the split Tate twist the inertia is unipotent modulo $p$, so its projective image in the prime-to-$p$ normalizer is trivial. At a potentially good prime $q\ne p$ the inertia acts by special-fiber automorphisms. If the reduced invariant is neither 0 nor 1728 it acts by scalars, which are in the Cartan. Even at 0 the projective automorphism group has order three, and cannot account for a nontrivial quadratic quotient. Hence every ramified $q\ge5$ is a 1728 contact.

Suppose there is none. The squarefree negative radicand is one of $-1,-2,-3,-6$. The last case has class number two: the primitive reduced positive forms of discriminant $-24$ are $(1,0,6),(2,0,3)$ by the reduction bound $a\le\sqrt{24/3}$. It is excluded by [the all-prime class-two theorem](R2119-the-order-of-a-split-prime-above-two-or-three-in-any-actual-cartan-quotient-field.md). For $-1$ take 7, and for $-2,-3$ take 5. These are inert by the elementary quadratic residue test. They cannot be poles by the necessary congruence $q=\pm1\bmod p$.

If the reduction is not an elliptic contact, choose a good local quadratic twist, for instance the model with coefficients $-3k,-2k$ for $k=J/(J-1728)$. Its mod-$p$ Frobenius lies outside the Cartan, hence has trace zero (a map $x\mapsto u x^p$ on the nonsplit plane). Hasse then gives integer trace zero. For a good short equation $y^2=x^3+Ax+B$ the trace modulo $q$ is the coefficient of $x^{q-1}$ in $(x^3+Ax+B)^{(q-1)/2}$: sum the quadratic character over $x$ by Euler's criterion and use the power sums. At 5 this is $2A$, and at 7 it is $3B$. Thus at 5 the invariant is 0, and at 7 it is 1728, a contradiction. This proves the assertion.

## The actual arithmetic gain

For any full marking at $p3^a$ ($a\ge1$) use the nontrivial marking transformation of determinant one supplied by an extra automorphism of the reduction at the prime just proved. It is not scalar at $p$; its translate of the original marking is different from that marking in characteristic zero. The two specialize to the same noncusp, and are simultaneously defined over an extension of the maximal unramified local field of degree at most three. Indeed inertia after passing to a good model is through the special automorphism group of order four or six, and the common scalar sign acts trivially. Thus the separation has valuation at least $1/3>1/(q-1)$ even at 5. This works also on the scalar quotient, since the transformation is projectively nontrivial. For every nonzero finite marking group stable space of differentials, the saturated reduction has no common zero there by the degree argument of the individual-system theorem. Consequently the corresponding abelian integral is nonzero for at least one differential. This proves the first consequence using precisely the same $W_{2s}$ and the same commutator calculation, with the two-marking factor trivial.

For the second consequence, §§1–2 of the level $9p$ theorem are independent of good reduction of the original curve. In §3 use [Furio–Lombardo, *Serre's uniformity question and proper subgroups of $C_{\rm ns}^+(p)$*, 2023](https://arxiv.org/abs/2305.17780) in place of the good supersingular inertia argument to obtain the full normalizer. Use the present contact for §4; the momentary use of local quadratic twists in the elementary trace test at 5 or 7 did not change the original marking. Thus for every original curve, every such $f$ has actual $R,S$ as there with
$$
 \operatorname{loc}_\ell H^1_f\!\left(\mathbf Q,
    V_\ell(A_f)_{f}\otimes R^\vee\otimes S^\vee\right)\ne0
$$
at every auxiliary embedding, by the logarithm theorem. This conclusion concerns the same $R,S$ as the place varies. It does not use a root-number hypothesis. It also makes no inference from the mere existence of a nonzero abstract point to nonvanishing of a preselected differential.
