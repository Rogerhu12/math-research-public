# R2434 — The full ordinary denominator law without deleting anomalous primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-ordinary-denominator-law-without-deleting-anomalous-primes.md)。以下保留全部证明正文。

# The full ordinary denominator law without deleting anomalous primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $q$ vary through the good split rational primes. Use
$$
        D(q)=\frac{q-1}{\gcd(q-1,B_2(q))},\qquad
        t_r=\log_r|\Sha(E/\mathbf Q)[r^\infty]|
$$
with $+\infty$ allowed and the integral moment in [the common anomalous scalar](../notes/2026-12-12-the-same-integral-scalar-at-every-ordinary-conductor-including-the-anomalous-ones.md). Take any finite list of sufficiently large **split** study primes $r$. No regularity restriction on $q$ is imposed.

**Theorem.** Given $v_r(q-1)=a_r\ge1$ for the listed primes, in natural relative prime density
$$
 \big(\min(a_r,v_r B_2(q))\big)_r
       \ \stackrel{\rm law}{=}\ \big(\min(a_r,t_r+2W_r+2Z_r)\big)_r ,
                                                                    \tag{1}
$$
where all variables on the right are independent, with tails for $j\ge1$
$$
          \Pr(W_r\ge j)=\frac{r^{-2j}}{\varphi(r^j)},\qquad
          \Pr(Z_r\ge j)=r^{-j}.
$$
Consequently in the unconditioned split sample the events $r^h\mid D(q)$ are independent across distinct listed $r$, with relative density
$$
        \frac{r^{1-h-t_r}}{r-1}
        \frac{1-r^{-1}}{1-r^{-3}}
        \left(1-\frac{(1-r^{-2})r^{-2}}{(r-1)(1-r^{-5})}\right)
                      \qquad(h\ge1).                               \tag{2}
$$
In particular the anomalous contribution cannot be calculated merely by replacing the regular fraction by one in [the regular denominator law](../notes/2026-12-12-the-exact-independent-denominator-laws-of-one-integer-quaternionic-moment-over-varying-auxiliary-primes.md).

## The two local rows

Fix one $r$, write $a=a_r$, and ignore $t_r=\infty$ where full divisibility is already proved. Take the smaller valuation of the two CM Frobenius eigenvalues minus one as $b$, choosing this place as the strict place and the conjugate as relaxed. Then $0\le b\le a$. Given the determinant congruence and even its specified next nonzero digit, for $1\le j\le a$ we have
$$
                        \Pr(b\ge j)=1/\varphi(r^j).
$$
This follows by uniform distribution in the split Cartan: one eigenvalue is uniform in the units and the other is its inverse times the determinant. Fixing which of the two valuations is smaller uses only the linear data.

Work over $K$ with a choice of prime above $q$. On fixing the linear data, the two rows of the evaluations of $P,Q$ are independent uniform pairs modulo $r^a$, before reducing them into Frobenius coinvariants. For this assertion one can also fix the old radical data in the proof below. This is the simultaneous Kummer surjectivity in the regular denominator law: the two CM projections give the two lines, with the second at the conjugate place transported by complex conjugation. We use coefficients only through $a$ for evaluations, with linear data allowed through $a+1$. At the strict place let the image length be $e$, so $w=b-e$ is the minimum of the two coordinate valuations truncated at $b$. Thus $\Pr(w\ge j\mid b)=r^{-2j}$ for $j\le b$.

Fix the strict row and choose $P_0,Q_0$ as in the common scalar formula. Conditional on this row, the relaxed evaluation of $Q_0$ is uniform modulo $r^b$. For $e>0$ the [strict null homotopy](../notes/2026-12-12-a-local-two-point-determinant-evaluates-the-mixed-angular-derivative-through-the-full-invariant-depth.md) shows that the valuation of the mixed entry $D'_q$ through depth $e$ is the valuation of that relaxed evaluation through depth $e$. In particular the probability of vanishing through depth $e$ is $r^{-e}$. At $e=0$ this last assertion is automatic.

## The remaining digits in a fixed evaluation fiber

We justify that even after fixing both rows the mixed entry is uniformly translated by $r^e(O/r^a)$. This is needed only through depth $a$ and concerns actual obstructions with a strict local trivialization. Use the division fields, the radicals of old prime generators and the power-residue marking as in the regular denominator law. We give the details of the change at the exceptional pair.

On $K$ let $x$ be the cocycle of $r^eP_0$ on the chosen CM line, and let $z^c$ be the conjugate pullback of the cocycle of $Q_0$ on that line. Take a finite primitive $f$ with
$$
                          df=x\cup z^c
$$
under coefficient multiplication into the Tate twist modulo $r^a$. Such a primitive exists by the vanishing of the local cups for these usual point classes and injectivity for the Brauer group. One can start with primitives for the four pairs of the fixed basis and take linear combinations. In particular all data can be chosen on a single finite quotient for fixed depths, since there are only finitely many basis choices modulo the depth. Include their conjugates. Choose the old set of places to contain all ramification. Outside it the varying prime and its conjugate have unramified point cocycles. Fix arithmetic Frobenius lifts at the two places related by conjugation. On the chosen fiber add fixed coboundaries to the two original cocycles to make both zero at the strict place. This is possible since their values there are multiples of $\alpha-1$ modulo $r^a$. The required degree-zero elements may be fixed by taking the reductions of the integral trivializations; if necessary refine the evaluation and linear data through $a+b$ to record the quotients by $\alpha-1$ through $a$. Such refinement does not change the previously computed marginal laws. Use the transported choices for the conjugate pullbacks. Amend $f$ by the corresponding cup coboundary corrections. These corrections use only the degree-zero elements and the two cocycles. They do not change its commutator increments on the joint linear and evaluation kernel.

For clarity, a representative of the mixed connecting class has global degree-two term $u\cup x$ up to the common orientation sign, obtained by lifting the cocycle with zero new coordinate. Cupping with $z^c$ gives a global coboundary, with primitive $-u\cup f$ by the cochain rule. Compact trace is the sum of local invariants after subtracting this global primitive from the local trivializations. At the strict place use the zero lift of the now zero local cocycle and its zero null homotopy. At the relaxed place the **test** cocycle and its strict null homotopy are zero. Thus at these two places only the terms from $u\cup f$ remain, with the conjugate character at the second. At old places all terms are fixed in the fiber: the unramified angular character there is determined by the power residues of generators divided by their conjugates, and the cocycles, primitive and strict normalizations have been fixed. At other places the unramified products have zero invariant. This is the relative cup calculation, in particular it does not assume a global bottom lift with vanishing obstruction at the relaxed place.

In the kernel of the division and old radical data choose $h_1,h_2$ with the following evaluations modulo $r^a$. Give $h_1$ unit evaluation only on the chosen projection of $P_0$, and $h_2$ unit evaluation only on the opposite projection of $Q_0$. The other coordinates and those at other study primes vanish. Higher precisions may be used in these prescriptions. This is possible by the simultaneous evaluation assertion, valid also with the refined division data. Their commutator fixes all evaluations, including the refinements, and shifts $f$ by
$$
                 -x(h_1)z^c(h_2)+x(h_2)z^c(h_1)
$$
up to the chosen coefficient unit. This is $r^e$ times a unit when $e<a$. The conjugated commutator has **zero** increment since the projections are exchanged. Thus the two varying local terms cannot cancel this translation. The local invariant of the pairing between the primitive tame direction and the unramified increment has a unit coefficient, by local reciprocity. Varying the first input realizes all increments in $r^e(O/r^a)$. When $e=a$ the assertion is vacuous.

The residue logarithm at the chosen prime uses a fixed primitive root in the finite governing field. Left translation of its Frobenius by the commutator leaves the old markings unchanged and is a bijection of the fiber. Chebotarev weights elements of this finite quotient uniformly; the valuation tests are independent of the choices of prime and orientation. One may count with all the markings and then forget them. When taking a list, inclusion of old radicals over all listed primes preserves surjectivity separately at each prime by the central scalar argument and simultaneously by coprimality, exactly as in the regular denominator law. The construction of increments has independent coordinates for each $r$.

## Combining the distributions

Conditional on the first row, for $j\le e$ the probability that $v_rD'_q\ge j$ is $r^{-j}$. For $e<j\le a$, first require vanishing through $e$ and then use the translations to obtain $r^{-e}r^{e-j}=r^{-j}$. This gives a geometric valuation independent of $w$ through all relevant digits. The regular case also follows with $b=e=0$. The common scalar formula now gives (1), since $w$ has the tail stated there through $a$. Extending either variable beyond the truncation does not change the law.

For each $a\ge1$ the relative probability of $v_r(q-1)=a$ is $r^{-a}$. Sum first over the independent $W,Z$, requiring $a\ge h+t_r+2(W+Z)$. The geometric tail in $a$ contributes $r^{1-h-t_r}/(r-1)$ times $\mathbf E(r^{-2Z})\mathbf E(r^{-2W})$. The first expectation is $(1-r^{-1})/(1-r^{-3})$. The second is $1-(1-r^{-2})\sum_{j\ge1}r^{-2(j-1)}r^{-2j}/\varphi(r^j)$, giving (2). Truncate the depth sums first and bound discarded terms by the cyclotomic congruence densities. This also proves the asserted independence without uniform estimates for increasing supports.
