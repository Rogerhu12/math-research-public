# Sparse perturbation obstruction to marginal modular-symbol moments (2026-12-13)

G1/G2 open. This is an information-content audit of the proposed moment route, not a theorem about nonvanishing of the actual symbols.

Use [94578025 R39 (3)-(4)](../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md), [93e06dda R5 §6](../Astra-ShaPair-93e06dda-20261205/results/R5-all-odd-study-primes-and-optimal-original-classes.md). For good inert q, n=(q-1)/2 is odd, G=<g> cyclic of order n, H=H_1(X_0(32),Z), c complex conjugation. Let A_0=137*219, eta_+=chi_137, eta_-=chi_{-219}, m_a={infty,a/(A_0q)}. The actual grouped rows are
$$F_i=\sum_{k\in Z/n}g^k \sum_{\operatorname{ind}_q(a)=k}\eta_i(a)m_a,\qquad i=+,-.$$
Each inner sum is absolute (boundary cancels on the old CRT fiber) and has the indicated c-eigenvalue. Their binomial quadratic moments sum to C_q mod n.

New literature: Svenja zur Verth, [Modular symbols in arithmetic progressions and the squarefree case, arXiv:2612.15022v1](https://arxiv.org/html/2612.15022v1), 9 Dec 2026, Thms 1.2, 1.3, 7.2 and Remark 1.4. The hypotheses include squarefree level and real modular symbols, unlike level 32 and both signs here. Prime denominator restriction is not proved; the remark explicitly notes the parity barrier. Even a suitable extension of its marginal moment estimates combined with all fixed successful-prime data would not on its own determine the original varying residue. Here is the exact obstruction.

## Lemma: bounded integral perturbations with arbitrary outside-S quadratic coefficient

Fix any finite set S of odd primes. Write n=md, with m the full S-primary part and gcd(m,d)=1. Given z mod d, choose integers a,b with a-b=1 and a+b congruent to m^{-2}z mod d, possible since d is odd. Put
$$D_z=g^{ma}+g^{-ma}-g^{mb}-g^{-mb}.$$
For d=1 take zero.

1. D_z belongs to I^2 in Z[G], since g^h+g^{-h}-2=g^{-h}(g^h-1)^2. Its augmentation is zero.
2. Its projection to Z[C_m] is identically zero; hence all character evaluations of orders dividing m are unchanged on adding D_z, even at full S-depths.
3. Its quadratic coefficient is m^2(a^2-b^2) in I^2/I^3=Z/n, by Laurent expansion at g=1+T. In Z[T]/((1+T)^n-1,T^3) the relations nT+binom(n,2)T^2 and nT^2 give exactly nT=nT^2=0, since n is odd. Thus the coefficient is 0 modulo m, z modulo d.
4. The coefficient l^1 norm and support size are both <=4, independently of n, S, depth and target. All complex character values have absolute value <=4.
5. D_z is inversion invariant. To respect a translated plus-inversion equation F(g^{-1})=g^h F(g), replace D_z by g^t D_z with 2t=-h mod n; its quadratic coefficient and zero projection are unchanged. No arbitrary minus-inversion equation is asserted.

Choose primitive integral generators v_i of the two H-eigenlines. They generate H mod n since the c-projectors are integral after inverting 2. Multiplying the perturbations by v_i gives independent arbitrary changes of C_q outside S, while every full S-part row projection is preserved. In particular both outside-S residues can be set to zero at every q by perturbations with uniformly bounded support.

## Lift to the precise relative-path array

For each nonzero coefficient e_k of the color i perturbation choose a unit a modulo A_0 q of index k with a fixed old CRT coordinate b_0. Change m_a by e_k eta_i(a)v_i, and m_{-a} by its c-conjugate. Both changes have zero boundary; a and -a are distinct since q is odd. The opposite parities of eta_+,eta_- show that the i-row changes by 2e_k v_i and the other row by zero. Taking z to be half the desired residue shift modulo d absorbs the 2. Doing this independently for the two colors changes at most sixteen array entries, each by bounded integral homology classes. The old CRT character weights, boundary and conjugation rules are untouched. Within each chosen old-coordinate row the sum of changes is zero. Every original S-primary projection is untouched at every depth. The optional plus-reflection condition can be preserved by translating each perturbation as in point 5.

## Quantitative invisibility to marginal moments

Every fixed integral coordinate of the genuine relative symbols m_a is O(log(A_0 q)): the Euclidean continued fraction gives O(log(A_0 q)) adjacent convergent edges, and each is an SL_2(Z)-translate of a basic edge. The finite index of Gamma_0(32) bounds all their relative homology coordinates by a constant.

A fixed monomial of total degree r>=1 in these coordinates, summed over a, changes by O_r((1+log q)^{r-1}), by expanding the difference on the bounded affected support. This holds for arbitrary restrictions on the entry set and arbitrary weights of modulus <=1. It also holds for correlations along a fixed number of bijections of the entry set (only a bounded multiple of sixteen tuple positions changes). The normalized row moment changes by O_r(q^{-1}(1+log q)^{r-1}). Summing over q<=X in any progression costs at most O_r(X(1+log X)^{r-1}). Hence a marginal-moment error O(X^{2-delta} log^r X) for 0<delta<1 cannot see these alterations, even at every fixed degree. Complex character additive estimates with O(1) precision are likewise insufficient to distinguish the alternatives. The proof applies to estimates of this precision, not to arbitrarily precise labeled identities.

Thus formal path arrays can have the same fixed-S full-depth data and the same marginal moment asymptotics while every outside-S quadratic class is zero or is arbitrarily prescribed. **These altered arrays are not asserted to satisfy the Manin or Hecke identities, nor to come from modular forms.** They are not counterexamples to a conjecture about the original curves. The useful boundary of the argument is that a route based on the new marginal moment paper must exploit genuine labeled modular-symbol constraints that forbid such sparse perturbations, rather than merely remove the squarefree-level hypothesis or improve the archimedean fourth moment. The actual log-square nonvanishing still needs proof. No new successful study prime. Next investigate exact Manin and Hecke identities across prime/composite conductors for an arithmetic constraint coupling distinct study primes; no such constraint is proved here.
