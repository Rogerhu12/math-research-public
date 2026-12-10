# R57.407. From any algebraic relation with a shift to the original infinite-prime conclusion

Let $Z(j)=R_d(j)^2$ with either of the two actual R392 roots and let $L\ge1$ be fixed. We prove the following alternatives.

* If **any** nonzero polynomial over $\mathbf C$ vanishes on infinitely many pairs $(Z(j),Z(j+L))$ with $j\ge0$, then the usual primary of $E_d$ is finite at **every sufficiently large inert prime**.
* In this case the subsequence $Z(Ln)$ must actually be a rational function of $\alpha^n$, with $\alpha$ algebraic of degree at most two and not a root of unity.

Thus failure of G1 forces every such two-coordinate orbit to meet each fixed algebraic curve only finitely often. This is a statement about the true mixed prime constraints, not the injectivity of one list of samples. We prove a curve-tower lemma as the main step. The following result will also be used to test the multiplicative alternative by the Gaussian spectrum.

## 1. A lemma on rational analytic orbits

Suppose $z(n)\in\mathbf Q$, $n\ge0$, is given by a nonconstant function in $\mathbf Q_2\langle x\rangle$ and $h(z(n))=o(n^2)$ for the absolute logarithmic height. Suppose that $z(n),z(n+1)$ satisfy a polynomial relation for all $n$. Then $z(n)$ is either a rational function of $n$ or a rational function of $\alpha^n$ as above. We allow algebraic coefficients.

For each $l\ge1$ take the Zariski closure of
$(z(n),\ldots,z(n+l-1))$ in $(\mathbf P^1)^l$, and let $C_l$ be its smooth projective model. The closures are geometrically irreducible: over $\overline{\mathbf Q}$ embed the coefficients into $\mathbf C_2$ and use the identity theorem on the disk and the integral domain of analytic functions. The ideals descend to $\mathbf Q$ by linear algebra on rational samples. Each closure is a curve since every coordinate is nonconstant and consecutive ones are algebraically dependent. Each projection dropping the first or last coordinate induces a finite surjective morphism $C_{l+1}\to C_l$; dropping the first also gives the same image since removal of any finite number of indices preserves the closure. Infinitely many distinct rational points lift to the smooth model since there are only finitely many singular points. Thus every genus is at most one by G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. **73** (1983), with correction **75** (1984).


The degrees of the two projections are respectively nonincreasing as $l$ increases: adjoining one new last coordinate over a longer block cannot increase its minimal degree over the shorter suffix, and similarly at the other end. This is a calculation in the function fields of the generic blocks. Choose $l$ beyond stabilization, also beyond any genus change by Riemann–Hurwitz. Put $C=C_l$, $D=C_{l+1}$ with source and target $s,t:D\to C$ (dropping the last and first coordinate respectively), of degrees $a,b$. The $k$-step path curve is the normalization of the full iterated fiber product of these arrows. Indeed the block of length $l+k$ gives a component birationally, since its coordinates are recovered from the overlapping blocks. Its degree over the initial $C$ is $a^k$, the full generic degree of the fiber product. Finite maps of smooth curves are flat and generically separable, so there are no other components. In particular $C_{l+k}$ is this path curve, of terminal degree $b^k$ as well.

There is an infinite set of starting points of $C(\mathbf Q)$ with rational lifts under **every** initial projection. Each fixed value of a nonconstant coordinate occurs only finitely often by the 2-adic identity theorem. After discarding finitely many initial terms, both the length-$l$ and length-$(l+1)$ sample blocks avoid their singularities and the arrows avoid all ramification points of $s,t$. Every finite segment of this tail is then a smooth rational point on the corresponding fiber product (étale base change), hence lifts rationally through normalization. The same assertion at terminal projections need not be assumed.


We have $a=b$. In genus zero use a rational coordinate on $C$ and $D$; writing $P_n$ for the sample point of $C$, heights of rational functions give
$h(P_{n+1})=(b/a)h(P_n)+O(1)$.
The heights tend to infinity by Northcott and finite occurrence of every sample value; they are $o(n^2)$ by the nonconstant first projection to $z(n)$. In genus one choose rational origins and take square roots of canonical heights. Each arrow is an isogeny followed by translation; the same calculation with the triangle inequality gives factor $\sqrt{b/a}$ and bounded error. These square roots are unbounded and $o(n)$, by the height comparison for a nonconstant map to $\mathbf P^1$ (equivalently ample heights on a curve are comparable up to multiplicative and additive constants). A factor less than 1 bounds the heights, while a factor greater than 1 gives eventual exponential growth. Both are impossible.


## 2. Bounded degree of the rational lift tower

We record a simple elliptic-curve observation. Maps from smooth genus-one curves to a fixed elliptic curve over a fixed number field, with rational lifts of two fixed points whose difference is nontorsion, have bounded degree. Choose the first lift as origin and translate its image to zero; we have isogenies. By the finiteness of the number-field isogeny class up to isomorphism (Faltings, loc. cit.), the source ranges over finitely many curves. The second point has positive canonical height bounded below by a fixed constant on these curves, by Northcott; its fixed image height is its height multiplied by the degree. This proves the observation. Applied to the initial projections in genus one, it forces $a=1$, since we can choose two points with nontorsion difference from our infinite set.

Suppose now the genus is zero and $a=b>1$. For **each** $k$ the map $A_k:C_{l+k}\to C_l$ taking the first block has Galois closure of genus at most one over $\mathbf C$. Indeed take the fiber product with the last-block map from $C_{l+j}$ to the same $C_l$, as $j\to\infty$. It is irreducible with normalization $C_{l+k+j}$ by the same degree calculation, hence has genus zero. Apply F. Pakovich, [*On algebraic curves $A(x)-B(y)=0$ of genus zero*](https://arxiv.org/pdf/1505.01007), Theorem 1.2: for fixed $A_k$ otherwise the genus grows without bound with $\deg B=b^j$.

For each point $y$ of $C_l$ let $n_k(y)$ be the lcm of the ramification indices above it. These are the inertia orders in the Galois closure, by the cycle decomposition of local monodromy. By Riemann–Hurwitz
$$
                    \sum_y(1-1/n_k(y))\le2 .
$$
They increase by divisibility since $A_{k+1}$ factors through $A_k$. Thus the union of branch sets has at most four points, and the sets stabilize. The Galois degrees are unbounded, so the sum tends to 2 (the genus is zero or one). After ignoring finitely many levels, either the indices are constant of type
$$
           (2,2,2,2),\quad (2,3,6),\quad (2,4,4),\quad (3,3,3)
$$
or they have type $(n_k,n'_k)$ or $(2,2,n_k)$ with the variable indices tending to infinity. This follows by ordering the limiting indices and solving the reciprocal sum with $1/\infty=0$.


In each constant case choose a fixed Galois cover $E\to C$ from a genus-one curve with exactly those indices at the indicated points. For four indices 2 take the double cover. For three send the points to $0,1,\infty$ and use $y^n=x^u(x-1)^v$ with $(n,u,v)=(6,3,2),(4,2,1),(3,1,1)$, respectively. In the variable case with three points take just the double cover branched at the two fixed points of order 2; with two points use the identity. Call the covering curve $B$, and in the latter two cases put a coordinate on $B\simeq\mathbf P^1$ in which the two remaining possible branch points upstairs are 0 and infinity. All auxiliary maps, coordinates and deck transformations are defined over a fixed number field.

Normalize the pullback of $A_k$ over $B$. Each component maps to $B$ with degree at least $a^k/\deg(B/C)$, since each dominates the original source. In the genus-one case it is étale, in genus zero it is unramified outside $0,\infty$: locally pulling $z^e$ back by $z^r$ kills the ramification when $e\mid r$. In genus zero each component is therefore genus zero with a unique point over each of $0,\infty$, totally ramified there by Riemann–Hurwitz.

Choose two distinct points from the infinite set of rational lifts on $C$, away from the branch set. They can be chosen so that **every** pair of their lifts to $B$ has nontorsion difference in the elliptic case or ratio not a root of unity in the multiplicative case. Indeed the lifts have uniformly bounded field degree, and for a fixed first lift only finitely many second lifts are excluded by Northcott (canonical height zero for torsion or height zero for roots of unity). Now fix a number field containing all these lifts and the previous data, including an elliptic origin when needed.


At each level pair a rational lift of each point to the source of $A_k$ with one of its lifts to $B$. The two resulting points can be taken on the same geometric component: the deck group of $B/C$ is transitive on the choices above a fixed lifted point and every component dominates the source. They are smooth points on the pullback, so their component descends to the fixed field (it is the unique component through the first point). In the elliptic case the observation at the start of §2 bounds its degree, since our pair has only finitely many possible images. In the other case the two unique points over $0,\infty$ are rational over that field. In a coordinate taking them to $0,\infty$ the map has form $c z^D$, so the ratio of the two images is a $D$-th power in the fixed field. Its height is bounded, and a non-root of unity in the fixed field has height bounded below by a positive constant. Thus $D$ is bounded as well. Both conclusions contradict the degree lower bound.

It follows that both arrows are isomorphisms. The tail is the orbit of a rational automorphism of $C$. A genus-one automorphism has a positive power which is a translation; it must be nontorsion since the orbit is infinite, contradicting $o(n^2)$ by the canonical height of multiples. In genus zero the automorphism is Möbius over $\mathbf Q$, and after conjugation over at most a quadratic extension it is either $z\mapsto z+1$ or $z\mapsto\alpha z$, with $\alpha$ of infinite order. Projecting to the first sample gives the asserted description on a tail, which is all we need. For precision on any omitted indices in the lemma, take an even further progression tending to such an index 2-adically on which the exponential converges to its expected value when $\alpha$ is a 2-adic unit. If $\alpha$ is not a unit, every 2-adic limit along the tail would give a single constant or a pole, impossible. A rational function has the same continuity on $\mathbf P^1$, so no omitted value can be a pole and the description extends.


## 3. Application to the original groups

An infinite subset of pairs satisfying a complex polynomial relation satisfies a rational one: take a nonzero vector in the rational kernel of the same matrix of finitely many monomials. By R392 the resulting 2-adic analytic expression in $j$ vanishes identically. Apply the lemma with $z(n)=Z(Ln)$; the height is $O_L(n\log(2n))$ by R391, and the dyadic function is nonconstant with exact double zero at the origin by R392. A rational function of $n$ would have height $O(\log(2n))$, contrary to R395 (4) on this subsequence. Indeed in the last paragraph of R395 replace its $t$ by $4Lt$; the prime product only increases and the logarithmic bounds have the same orders of magnitude. Squaring the root doubles its height. This leaves $z(n)=R(\alpha^n)$.

At the chosen 2-adic place $\alpha$ is a unit as above. Take $n=M2^k$ with $M$ fixed so $\alpha^M$ lies in the exponential neighborhood of 1. Then $v_2(\alpha^n-1)=k+O(1)$ since it has infinite order. By R392, $v_2 Z(Ln)=2k+O(1)$, so the rational function $R$ has **exact order two at 1**. Fix now any sufficiently large inert $p$, and a place above it. We can discard a fixed finite set so $\alpha$ is a unit. Choose $M_p$ divisible by $h_p=(p+1)/4$ and large enough in divisibility that $\alpha^{M_p}$ lies in the exponential neighborhood. For $n=M_p p^t$ one has
$$
  2t+O_p(1)=v_p R(\alpha^n)=v_p Z(Ln)
           \ \ge\ 2m_{d,p}(1+t)
$$
by R398 (1). Let $t$ tend to infinity. This forces $m_{d,p}=1$, exactly finiteness of the usual primary. The deduction is conditional on the algebraic relation; the curve-tower lemma does not produce one.
