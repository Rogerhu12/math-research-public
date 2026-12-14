# R1 — An exact ordinary unit-content window for the original primitive mixed jet lattice

2026-12-14. Complete local linear algebra and differential argument on the actual fixed Robert/Bernoulli family. The original R32 arithmetic input is inherited; for the high types j=3,4 the assertion is conditional on original usual-primary infinitude at the prime concerned. This rules out a proposed *universal* extra ordinary content contribution on a whole growing prime window. It is not a new successful prime or a proof of G1/G2.

## 1. Actual matrix and statement

Use the notation of PrimitiveKernel R1 (7e5a7a2f95d54d03b60e21e96abab326fc940e71), with E_1, native t, X=1/x, invariant differential ω=dz, D=d/dz, original even f=f_137 and the fixed high types (j_a,d_a), a=1,...,k. In particular take the actual four types (3,137),(3,219),(4,137),(4,219). Put

$$B_s(P)=[u^{2s+1}] f(P+U(u)),\quad F_s(X)=Q(X)^m t B_s(P),\quad G_a(X)=Q(X)^m t DV_{j_a,d_a}(P).$$

Here U is the formal point of native parameter u, Q(0)=1 is the fixed pole-clearing polynomial, 0≤s<m, and the V are the fixed series of BernoulliNative R1 (1). The F_s are complete polynomials of degrees ≤C m. Let J_{m,L} be the rectangular coefficient matrix on rows X^1,...,X^L with columns F_s and the actual degree-L truncations of G_a, where L≥C m. Work over the same fixed coefficient field M as PrimitiveKernel, which contains a chosen original geometric pole. This is a coefficient-field extension for the matrix, not a change to the original Selmer problem.

**Theorem.** There are integers H≥1 and a fixed finite set of rational primes S, independent of m,L, such that, at each place above an eligible ordinary p∉S satisfying

$$p>2m-1,\qquad 2L\ge p(H+1),$$

the ideal of all (m+k)-minors of J_{m,L} is the unit ideal, provided the original R32 local order condition holds for the selected types. In particular, the actual high types are permitted under the double usual-primary infinitude assumption. Equivalently the k projected high columns in the precise integral base quotient of PrimitiveKernel are primitive as a family. For any fixed A>2 one can choose L=ceil(Km) with K fixed, K≥C and 2K≥A(H+1), so the conclusion holds simultaneously for all eligible p in (2m,Am] outside S. Under G1 failure the local hypothesis is available at all sufficiently large ordinary study primes, not just a finite preselected table.

This is an equality of determinantal ideals of the same actual rectangular matrix; it does not assert that every particular minor (including the archimedean-small tail minor) is a unit.

## 2. Fixed low jets of the actual Cartier chains

Use CartierBernoulli R1 (3c2bccea5ae5ee9a099b4a509ee12f7e46dc259e), §§2–4. Denote η_a=dV_{j_a,d_a}, and, at an eligible ordinary place, let

$$G_{p,a}=(1-p^{-1}[p]^*)^{j_a}V_{j_a,d_a},\qquad u_a=d\overline{G_{p,a}}.$$

The input proves integrality of η_a and G_{p,a}; over the residue field κ there is a κ-linear normalized Cartier C, with S the coefficient-p-dilation relative to ω, such that CS=1, C kills exact differentials of integral functions, and

$$\bar η_a=\sum_{b\ge0}\binom{b+j_a-1}{j_a-1} S^b u_a,\qquad C u_a=0.$$

Here S(g\bar ω)=g(v(t^p))\bar ω, with v(0)=0 and v'(0) a unit. The coefficient functions of u_a relative to ω are centered. Every b≥1 term therefore has t-order at least p. Applying C to the displayed convergent series gives

$$C\bar η_a=\sum_{b\ge0}\binom{b+j_a}{j_a-1} S^b u_a.$$

Hence for jets through any fixed degree H<p,

$$[C\bar η_a]_{\le H}=j_a[\bar η_a]_{\le H}. \tag{1}$$

These are jets of differentials, i.e. coefficients relative to dt. Both sums use the same genuine original u_a, not a modified local functional.

By BernoulliNative R1 §5 the V for distinct fixed types, together with 1, are characteristic-zero linearly independent. Integrating a constant linear relation among their differentials would give a relation among these series and 1. Thus η_a are independent over M, and there are fixed distinct coefficient rows h_1,...,h_k (relative to dt), all nonnegative and ≤H, for which

$$D_0=\det([t^{h_i}]\,η_a/dt)_{i,a}\ne0.$$

Indeed the finite-jet kernels in M^k form a descending chain, whose intersection is zero. Enlarge S by primes dividing the numerator or denominator of D_0 at any place of M, by primes ≤max(H,j_a)+1, and by the fixed exceptions of the source inputs. All selected high columns are eligible as stated, and by (1) the matrix of the same fixed rows on C\bar η_a has unit determinant

$$\overline{D_0}\prod_a j_a\ne0. \tag{2}$$

This conclusion holds at each of the indicated primes using identical h_i, even though the Cartier operation itself depends on p.

## 3. Cartier kills the whole actual normalized base in the window

The invariant Taylor identity in characteristic zero is

$$B_s=\sum_{h=0}^s a_{s,h}D^{2h+1}f,\qquad
a_{s,h}=[u^{2s+1}]\,\frac{z(u)^{2h+1}}{(2h+1)!}.$$

For p>2m−1 every a_{s,h} is integral at p: the invariant differential has integral native expansion on the good model, so its formal integral z(u) has integral coefficients through degree 2s+1<p, and the factorial here is a unit. This uses exactly the native Taylor coefficients rather than a possibly nonintegral unnormalized column basis. The functions D^{2h} f are integral formal series at O outside a fixed set, because f is regular there with integral native coefficients and D is the integral invariant vector field. Therefore

$$B_s\,ω=d\left(\sum_{h=0}^s a_{s,h} D^{2h}f\right)$$

has an integral primitive. Its reduction is killed by C, for every s<m at once. No assertion about p≤2m−1 is made.

## 4. These Cartier tests factor through the same finite polynomial jet lattice

Let W_L be the free module of polynomials in X with degrees 1,...,L, and work over the indicated local valuation ring. For H_0∈W_L define the formal differential test

$$\alpha(H_0)=\frac{H_0(X(t))}{t Q(X(t))^m}\,ω.$$

The coefficient series is integral, since X(t)=t²+O(t^6) is integral and Q has unit constant term. By construction α(F_s)=B_s ω. For the degree-L truncation G_a^{[L]} of G_a, the difference α(G_a^{[L]})−η_a has coefficient order at least 2L+1, because the omitted X terms start at L+1 and the division by t lowers the native order by exactly one.

For clarity the normalized Cartier of CartierBernoulli R1 is the κ-linear map

$$C(\gamma)=\left(\frac{C_0(\gamma)}{C_0(\bar ω)}\right)(v^{-1}(t))\bar ω,\qquad C_0(\sum_n c_n t^n dt)=\sum_{n\ge1}c_{pn-1}t^{n-1}dt.$$

The ratio is defined using the coefficient functions relative to the same dt. Its degree-H jet depends only on input coefficients through degree p(H+1)−1. Indeed C_0 selects exactly the coefficients of these indices, the denominator has invertible constant coefficient, and v^{-1} is an order-one formal series. Thus the hypothesis 2L≥p(H+1) is more than sufficient for applying the same C tests to G_a^{[L]} rather than the full formal series. Define κ-linear functionals on W_L⊗κ by

$$\psi_i(H_0)=[t^{h_i}]\,C(\overline{\alpha(H_0)})/dt.$$

They kill every \bar F_s by §3 and give the actual matrix (2) on the \bar G_a^{[L]} by the truncation estimate. There is no evaluation of a divergent series at a nonzero point.

Use the m integral Laurent functionals ℓ_i of PrimitiveKernel R1 §§2–4 at the fixed original simple pole A. Their determinant on the base equals c^m, a unit outside the fixed exceptions. The combined residue-field test matrix now has shape

$$\begin{pmatrix}\overline{\ell F}&\overline{\ell G}\\0&(\psi_i(\bar G_a))\end{pmatrix}$$

and determinant \bar c^m \overline{D_0}\prod_a j_a, nonzero by (2). This is a composition of the reduction of the actual coefficient matrix with a κ-linear row matrix. By the rank inequality (or Cauchy–Binet) the original coefficient matrix has full column rank modulo the maximal ideal. Hence its maximal-minor ideal is the unit ideal. PrimitiveKernel's exact split quotient equality proves the projected-content assertion. If desired all ψ_i can be lifted as local integral row vectors; no common global lift is claimed or needed to establish the local ideal equality.

All constants in the tests other than m and p are fixed by the original pole and the original high types. Choosing L=ceil(Km) as in §1 proves the simultaneous growing-window assertion.

## 5. Consequence for the current product-formula strategy

On the indicated linear jet windows, no extra ordinary divisibility at the growing primes 2m<p≤Am can be forced for *every* actual full normalized maximal minor merely by the original order-four hypothesis. In fact the true quotient minors generate the unit ideal there. This complements the primitive-base theorem: the genuine high columns themselves have full quotient rank at these primes, as certified by their own actual Cartier chains.

The test rows used to prove this local ideal statement depend on p, and the proof does not bound the valuation of a particular fixed tail minor. It does not supply a common archimedean-small minor attaining all these local minima, nor rule out further arithmetic divisibility on a selected minor or at p≤2m−1. Consequently it is not an upper bound on the total numerator of the old fixed square determinant. It closes a specific proposed universal-content mechanism and indicates that a positive-budget proof must exploit finer selected-minor arithmetic, another prime range, or genuinely different arithmetic input. No successful research prime follows from this argument.

G1 remains the existence of infinitely many distinct p with original usual-primary finiteness for at least one of the two curves. G2 remains the same fixed curve's almost-everywhere zero p-torsion and finiteness of the finite exceptional primary parts. Neither proved.

Sources: PrimitiveKernel R1 (7e5a7a2f95d54d03b60e21e96abab326fc940e71), §§1–4; PoleClearedTail R1 (ea792cc5734464ec4785dece3134c1ac187a995b), §§1–2; CartierBernoulli R1 (3c2bccea5ae5ee9a099b4a509ee12f7e46dc259e), §§2–4; BernoulliNative R1 §5; 93e06dda R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f), integral ideal and full original formal germ section. The proofs of the low-jet Cartier comparison, exactness of the whole base in the window, factorization through finite jets and local rank assertion are supplied above. The upstream arithmetic comparison is inherited, not independently reproved.