# The middle factorization and the exact cancellation of the narrow Frobenius kernel

**Status: proved intermediate result.** The statement concerns the complete marked antidiagonal trace at fixed required precision, with the order of choices specified below. It does not prove the original leading coefficient is nonzero.

Work on the genuine antidiagonal from R28, $\gamma_2=\gamma_1^{-1}=\gamma\ne1$. Write $\epsilon$ for its odd-order character on the split ratio. We keep the unmodified spherical dominant at $Q$ and all outside tests of the complete trace. Fix a positive weight $k=2m+1$, $j=m-1$, a Fourier index $n$, and one of the Gaussian norm components of the lower product. Clear its fixed lattice and norm denominators once. The notation below is first for the surviving quaternion $B$ of discriminant 3. The completion of the trace precedes the dominant projection. Thus one either retains all other components until projection or applies this same argument to any separately justified class-number-one component; no vanishing is asserted for one uncompleted narrow piece.

Let $\mathscr O$ be a maximal order of right and left class number one in $B$, $Y_t=\{x\in\mathscr O:\mathrm{nrd}(x)=t\}$, $U=\mathscr O^\times,\ w=|U|$. Write $N$ for the fixed cleared norm corresponding to $n$, and $M$ for a modulus carrying the old Schwartz conditions, harmonic and polynomial at the desired precision. Put $G_M=(\mathscr O/M\mathscr O)^\times$. For $Q$ larger than the fixed norms and prime to all denominators, $Q\mathscr O$ is split. Let $s(x)=x_1/x_2$ in the split basis respecting the original Gaussian orientation. Extend $\epsilon(s(x))$ by zero on the two missing projective directions. Only the following one actual norm-$Q$ table occurs, for *all* $N$ with common old data and precision:

$$
 S_Q(g)=\sum_{\substack{u\in Y_Q\\u\bmod M=g}}
                 \epsilon(s(\mathrm{im}(u\bmod Q))).
$$

We continue to use the quaternionic standard involution $\bar z$. This notation is distinct from the conjugation of a residue-character coefficient.

## The first and last flags with the old norm in the middle

Every $X\in Y_{NQ^2}$ nonzero mod $Q$ occurs exactly $w^2$ times as $u a\bar z$ with $u,z\in Y_Q,\ a\in Y_N$. Its image determines the right ideal of elements with that image contained in the indicated line modulo $Q$, whence a generator $u$, unique up to right units. Its row determines the terminal left ideal and a generator $\bar z$, unique up to left units. The simultaneous division is integral. Locally at $Q$ this is immediate from a Smith presentation $X=P\mathrm{diag}(1,Q^2)R,\ P,R\in\mathrm{GL}_2(O_Q)$. The two ideals give local generators $P\mathrm{diag}(1,Q)$ up to right multiplication by a unit and $\mathrm{diag}(1,Q)R$ up to left multiplication by a unit. Removing both gives a unit middle matrix. Elsewhere the two norm-$Q$ divisors are units. Conversely every such primitive product has precisely these ends. In particular no cyclic permutation of the operator or its two external marked vectors was used.

For a nonzero product mod $Q$, its image is $\mathrm{im}(u)$ and its row is the row of $\bar z$, annihilating $\mathrm{im}(z)$. The inverse character on the latter row is $\epsilon(s(\mathrm{im} z))$: the annihilator has slope $-1/s(\mathrm{im} z)$ and $\epsilon(-1)=1$. These factors enforce both external zero/infinity exclusions. Temporarily extend this pair of endpoint weights to *all* products. For the finite table $F^{(Q)}$ of actual outside weights (including the $a(Q^{-2})$ re-framing), their aggregate is

$$
 \frac1{w^2}\sum_{a\in Y_N}\sum_{g,h\in G_M}
          S_Q(g)S_Q(h)\,F^{(Q)}(g\,a\,Qh^{-1}).                    \tag{1}
$$

Scalars multiplying the given old component, including its horizontal coordinate gauge, and the global wide multiplier $Q^{2-k}$, are to be retained. The product order in (1) is fixed. These finite-table equations are at the chosen precision; before passage to finite tables the same enumeration with the exact old function is an equality of finite sums.

An added product zero mod $Q$ is $X=Qb,\ b\in Y_N$. Fix $b$ and choose $u$ with image $x$, in $w$ ways. There are $w$ choices of $z$ with image $b^{-1}x$. Then $a=u^{-1}bz$ is integral, since $bz$ lies in the right ideal $u\mathscr O$ at $Q$, and it is integral elsewhere too. Its norm equals $N$, and $u a\bar z=Qb$. Conversely these are all representations of that added product, as $u a=bz$. Consequently the precise expression to subtract from (1), prior to the common outside scalar, is

$$
 \sum_{b\in Y_N} F^{(Q)}(Qb)
           \sum_{x\in\mathbf P^1(\mathbf F_Q)}
               \epsilon(s(x))\epsilon(s(b^{-1}x)).                  \tag{2}
$$

There is no remaining unit multiplicity. For example, with all endpoints included and all weights one, (1) before the subtraction has $|Y_N|(Q+1)^2$ terms and (2) subtracts $|Y_N|(Q+1)$, the correct primitive count.

## This backtrack is the exact narrow kernel

Write $b=\left(\begin{smallmatrix}a&b_1\\c&d\end{smallmatrix}\right)$ in the original split Gaussian basis. Suppose all four entries are nonzero modulo $Q$. For the affine coordinate $X=s(x)$, the second inner sum in (2) has character argument $X(dX-b_1)/(a-cX)$. All four excluded preimages of zero or infinity are retained. For any given $t\ne0$ the points in its fiber solve

$$
 dX^2+(ct-b_1)X-at=0.
$$

They are finite, nonzero and do not hit the excluded pole, as $ad-b_1c\ne0$. Their number is $1+(\frac{(ct-b_1)^2+4adt}Q)$. Set $t=(b_1/c)t'$. The constant character sum vanishes and the square $b_1^2$ drops from the Legendre symbol. Thus

$$
 \sum_x\epsilon(s(x))\epsilon(s(b^{-1}x))
  =\epsilon(b_1/c)\,{\cal H}_Q\!\left(\frac{ad}{b_1c};\epsilon\right).       \tag{3}
$$

This is the undivided narrow kernel of the full trace, with exactly the same $4z-2$ coefficient in its quadratic discriminant. Its sign is plus in (3) and minus when removed from (1).

The diagonal entries of $b$ are fixed multiples of $\alpha,\bar\alpha$, and the off-diagonal entries are fixed multiples of $\beta,\bar\beta$. By the chosen norm decomposition $ad$ and $-b_1c$ are the two positive lower binary norms $A,B$ with the **same** overall norm scale. Hence $ad/(b_1c)=-A/B$. In exactly this basis the endpoint weight of a primitive rank-one $X$ is the character of its off-diagonal quotient $X_{12}/X_{21}$. The old scalar converting it to the actual horizontal Gaussian ratio cancels the same scalar in $b_1/c$. Consequently the remaining $\epsilon(b_1/c)$ is precisely the original horizontal ideal mark of the $\beta$-slot, with the same fixed component representative as in the narrow term. Using the reciprocal ratio throughout gives the reciprocal identity. No independent Gauss factor is introduced.

Take $Q$ large compared with the two binary norms of *all* $b\in Y_N$. If $\beta=0$ the matrix is diagonal; the inner sum is a constant character times $\sum_{X\ne0}\epsilon(X)^2=0$, since $\epsilon$ has nontrivial odd order. If $\alpha=0$ the degree-one harmonic of the weight-two Gaussian slot vanishes. If both norms are nonzero, all four entries are units at $Q$ for this fixed $N$. These are precisely the positive pairs $A,B$ occurring in the narrow sums, with the same lattice, multiplicities and old conditions. Any fixed multiplicities from listing ideal generators or component gauges appear identically on both sides.

Finally the factors outside this character match. At each old place the wide vectors are the actual right translates by $a(Q^{-2})$. On scaling a fixed Gaussian pair by $Q$, the two Whittaker arguments scale by $Q^2$; for either old vector $v$ one has identically

$$
       W_{\pi(a(Q^{-2}))v}(a(Q^2t))=W_v(a(t)).
$$

This also works inside a coupled finite sum. In the orbital description use the old norm lift multiplied by the rational scalar $Q$. Both variables run through the same norm-one fiber as before, and the horizontal ratio of $\beta$ and its conjugate is unchanged. In the common-similitude model right re-framing and central scaling on a binary plane leave, at most, its local rational-torus character on $Q$. These factors are one here in the product: $s$ restricts trivially to rational ideles, and the weight-two Gaussian character restricts unitarily to $\chi_I$, which is trivial on rational units at all odd old places and satisfies $\chi_{I,2}(Q)=1$ for $Q$ split in $I$. Equivalently one may group by each pair $A,B$ and use the displayed Whittaker equality in the fixed binary orbital normalization. At infinity the scaled degree-one harmonic contributes $Q$; the homogeneous integral Rankin–Cohen polynomial (and likewise its fixed binomial quotient) contributes $Q^{2j}$. Their product $Q^{1+2j}=Q^{k-2}$ cancels the wide multiplier $Q^{2-k}$. The same homogeneity calculation applies to $B^j$ at this fixed positive weight. At a fixed coefficient the exclusion of denominators simply asks that $Q$ be large; clearing the old Fourier width in both binary norms preserves their ratio. The local formulas used here are CFJ §2.1 Lemma 2.1 (PDF p. 4, common binary action), Lemma 2.3 proof (PDF p. 5, diagonal scaling of $X,u$) and Proposition 2.7 proof (PDF p. 8, norm scaling of the shared similitude). The binary orbital integral with $N h_0=t$ is BDP §4.5 Proposition 4.24, (4.5.2), PDF p. 49; there one takes $h_0\mapsto Q h_0$.

Therefore, **the entire narrow sum is exactly the term removed in (2)**, after restoring all common factors. On each component in question the coefficient of the *full* trace is (1) with its original $Q^{2-k}$ and fixed marked gauges. The fourth nonzero Frobenius differences of individual or complete narrow sums are canceled by those of the wide backtracks, even before taking the dominant Petersson projection. This is an equality of the originally marked sums, not a claim that either the narrow sum or the backtrack vanishes separately.

**Order of specialization and the fixed ordinary projection.** The coefficient argument above was for fixed norms, with $Q$ larger than them; it does not commute an infinite list $n p^{t!}$ past that restriction. To read the genuine ordinary central moments at any requested finite precision, first fix $p,h$. In R28's uniform-weight supplement choose a positive supported $m$ sufficiently close to the central ordinary weight to meet that precision, including the fixed scalar, Katz, old-projection and desired finite augmentation losses in that comparison. Work at this *one* positive weight. After the full trace the lower holomorphic form, for every $Q$ on this antidiagonal, belongs to the same finite-dimensional old cusp space at a fixed tame level, together with a fixed $p$-level if using a stabilized realization. The old determinant charts, coefficient field of the fixed input and old refinements are included. An unramified old value of the horizontal character changes a vector in this space; it does not change its open level. Extend scalars to the finite character field when evaluating, or apply the same linear maps coefficientwise to group-ring-valued forms.

On this fixed positive-weight space the requested functional (ordinary projection if needed, chosen upper eigenspace projection, and specified old pairing) is an ordinary finite-dimensional linear functional. All its coefficient directions may be written as fixed linear combinations of a *finite* set of Fourier coefficients in the old charts: the full Fourier expansions separate the space, so a finite list already separates a basis and its coordinate functionals span the dual. Include the finitely many upper vector coordinates if the Schwartz tensor is coupled. The denominators of this finite linear computation may depend on $p,h,m$, but not on $Q$; perform this coefficient computation at sufficiently increased precision at the fixed $m$. Equivalently, on an integral lattice in this one classical space an adequately large finite power of $U_p$ computes the ordinary idempotent to such a fixed precision (the slope-zero part is a unit in the finite endomorphism quotient, and sufficiently large powers annihilate the positive-slope part). Then include the Fourier indices of that *finite* power and the required old eigenspace map. Only **afterwards** choose $Q$ greater than every resulting fixed norm and all cleared lattice denominators on these finitely many charts. The exact cancellation just proved then applies at all indices used by this *whole* functional. This gives the ordinary central comparison at the specified finite precision with this order of quantifiers. No claim for a fixed $Q$ and all $m,h$, and no q-series equality at the omitted $Q$-divisible indices, is needed.

The outstanding variable quantities are the entries of the single ordered endpoint vector $S_Q$ and their actual quadratic reading by the fixed definite theta/pairing. Changing $n$ now changes the fixed $Y_N$ and $F$-evaluation in (1) but introduces no new varying-$Q$ tables $S_{a,Q}$. The argument does not prove the fourth coefficient of (1) is nonzero or bound either original usual Tate–Shafarevich group.

Sources: [the antidiagonal full old-level trace](R28-supplement-the-antidiagonal-trace-to-the-full-old-level.md) and [the ordered two-step norm calculation and explicit class-number-one proof](R28-supplement-two-ordered-norm-Q-vectors-for-the-antidiagonal-wide-coefficient.md). [Cai–Fan–Jiang, §2.1 and proof of Proposition 2.7](https://arxiv.org/pdf/2310.02801); [BDP, §4.5 Proposition 4.24, (4.5.2)](https://www.math.mcgill.ca/darmon/pub/Articles/Research/51.BDP1/paper.pdf).
