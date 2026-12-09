# R1 — Eightfold CM trace and full-precision transfer of the original Newton rows

2026-12-10. Exact intermediate lemma, not either Sha endpoint. Complete priority review remains incomplete; the Kronecker distribution identity itself is classical.

## 1. Exact trace with the original weights

For either original curve E_d:y²=x³−d²x, d=137,219, use its period lattice Λ=Ω_d Z[i] and original f=8d, Q_c=Ω_d c/f, a_c=conj(ψ_d^circ(c))/(4f), for units c mod f, as in 8c71a2e4/R1 and d3a94f21/R1. Put α=2+2i, f'=f/α=2d(1−i), Nα=8.

The finite character factors through f': the classical CM primary-generator character for y²=x³−x has conductor (2+2i); twisting by the odd squarefree d multiplies it by the quadratic character of Q(√d) composed with ideal norm, by the Tate-module twist identity. The norm of any odd Gaussian integer is 1 modulo 4, so quadratic reciprocity gives (d/Nc)=(Nc/d), which depends only on c mod d. Thus the finite part factors through (2+2i)d=(f'). Both moduli have identical prime support, and reduction of residue unit groups is surjective with fibers of size 8. On torsion, these fibers are exactly translates by E_d[α]. Define R_c'=Ω_d c'/f' and a'_c'=8a_c for any lift c. This retains the exact original normalization, not a fresh conductor-normalized weight.

Put A=area(C/Λ)/π, k(z,Y)=σ(z+Y)/(σ(z)σ(Y)), H_Q(X,Y)=Y exp(−Y conj(z_Q)/A) k(X+z_Q,Y). The square-lattice quasi-period is η(λ)=conj(λ)/A (from CM symmetry and Legendre). For any lifts z_R of the points in E_d[α],

$$\sum_{R\in E_d[\alpha]}e^{-\overline{z_R}Y/A}k(z+z_R,Y)=\alpha k(\alpha z,Y/\bar\alpha). \tag{1}$$

Proof: the summands are independent of the lifts, and both sides have the multipliers exp(conj(λ)Y/A) under z→z+λ. Their residues at z=−z_R both equal exp(−conj(z_R)Y/A), using the quasi-period for −αz_R and the derivative of αz on the right. Thus their difference is entire with the indicated multipliers. If nonzero, it has no zeros by the argument principle on a fundamental parallelogram; its logarithmic derivative is then entire doubly periodic, hence constant. The difference would be Ce^(az). Comparing multipliers at Ω_d and iΩ_d gives aΩ_d−πY/Ω_d=2πim and aiΩ_d+iπY/Ω_d=2πin, forcing Y=Ω_d(n−im)∈Λ. Therefore the difference vanishes for Y outside Λ, and (1) follows meromorphically.

Multiply (1) by Y exp(−Y conj(z_Q)/A) with z=X+z_Q. Since conj(αz_Q)/barα=conj(z_Q), this gives

$$\sum_{R\in E_d[\alpha]}H_{Q+R}(X,Y)=8H_{[\alpha]Q}(\alpha X,Y/\bar\alpha).$$

Summing with the unchanged fiber weights gives the exact identity

$$H_d(X,Y)=H'_d(\alpha X,Y/\bar\alpha),\qquad H_d=\sum_c a_c H_{Q_c},\quad H'_d=\sum_{c'}a'_{c'}H_{R_{c'}}. \tag{2}$$

The compressed row lies on the same curve; its weights are 8 times the original weight of one lift, not an arbitrary changed character. For d=137 the old/new counts are 32·136² and 4·136²; for d=219 they are 32·8·72² and 4·8·72².

## 2. Exact integral Newton transfer at every depth

Fix a good inert p=4k+3≥7 outside the finite bad set for the torsion data. Let u=u_d be exactly the prior rational lift

$$u=-\frac{(-1)^{k+1}\binom{2k+2}{k+1}(d^2)^{k+1}}{2(p+1)}.$$

It is a p-unit. Use the original characteristic-zero samples and Newton coefficients

$$R_j=j!(p/u)^j[X^{pj}Y^{j+1}]H_d,\quad b_l=\Delta^l R_0/l!,\quad C_l=u^l b_l/p^l.$$

Primes on these symbols denote the same operations on H'_d, with the same u. Put

$$t=\alpha^p/\bar\alpha,\qquad\beta=u(t-1)/p.$$

Since p is inert, α^p≡barα mod p, so t and barα are units and β is integral. In fact α²=8i, barα=−iα imply t=(−1)^(k+1)2^(3(p−1)/2)∈Z and t²=8^(p−1). As t≡1 mod p, t+1 is a unit. Factoring (2^(p−1))³−1 gives v_p(t−1)=v_p(2^(p−1)−1) for p≥7, and (t−1)/p≡(3/2)(2^(p−1)−1)/p mod p. No Fermat-quotient nonzero assumption is made.

By (2),

$$R_j=\bar\alpha^{-1}t^jR'_j. \tag{3}$$

With S the shift on sequences, (tS−1)^l=(t(S−1)+(t−1))^l. Expand, evaluate at j=0 and multiply by u^l/(p^l l!) to obtain the exact characteristic-zero identity

$$\boxed{C_l=\bar\alpha^{-1}\sum_{m=0}^l t^m\frac{\beta^{l-m}}{(l-m)!}C'_m.} \tag{4}$$

For 0≤L≤p−2 this lower triangular matrix is integral with unit diagonal t^l/barα, so its inverse is integral. Hence at any h≥0, C_0,…,C_L∈p^h O iff C'_0,…,C'_L∈p^h O in the actual local valuation ring O. In particular the compressed coefficients inherit the earlier original integral window, without any loss of p-adic precision. The original central vanishing C_0=0 gives C'_0=0 by (4).

For an explicit check on the corrected Kronecker convention, write V=αX,W=Y/barα. Relative to H'^c=H' exp(−(u/p)(V^pW+VW^p)), the original H^c becomes H'^c times exp((β/t)V^pW+γ'VW^p), with γ'=(u/p)(1−barα^p/α) integral. The W^p term is invisible in degree l+1<p; extraction gives (4) with no omitted carry.

## 3. Exact common-scale determinant

Put λ_d=√d, u_d=λ_d^(p+1)u_1, as in d3a94f21/R1. Define A_{d,l}=λ_d^(−((p+1)l+1)) C_{d,l}, and similarly A'_{d,l}. This is unit scaling only. Substituting in (4) replaces β_d by the same β_1=u_1(t−1)/p for both rows. Since their zeroth columns vanish,

$$\boxed{\det\begin{pmatrix}A_{137,1}&A_{137,2}\\A_{219,1}&A_{219,2}\end{pmatrix}=
\bar\alpha^{-2}t^3\det\begin{pmatrix}A'_{137,1}&A'_{137,2}\\A'_{219,1}&A'_{219,2}\end{pmatrix}.} \tag{5}$$

Indeed first column scales by t/barα and second by t²/barα with the same multiple of the compressed first column added. This is an exact valuation identity at all depths, not just mod p. It concerns the indicated Newton determinant; its identification with a differently normalized raw CLS determinant is not asserted. Equation (3) gives separate exact column scaling of the raw R_j samples.

## 4. Scope and verification

The eightfold reduction and integral triangular transfer do not imply a single selected low coefficient is nonzero across infinitely many primes. They reduce redundancy, not the remaining arithmetic nonvanishing. The actual row and original Kummer conditions are unchanged. No success prime or either Sha endpoint is claimed.

Proof uses standard classical CM primary-generator formula for conductor-32 curve, quadratic twisting and reciprocity, and the explicitly proved sigma trace. Sigma conventions: Bannai–Kobayashi, Algebraic theta functions and p-adic interpolation of Eisenstein–Kronecker numbers, Duke Math. J. 153 (2010). Sources read: 8c71a2e4/R1 (3cfda4933d65e295b813d7dd9d624b9d8fe39f8d), d3a94f21/R1 (4fe6241a95b3b838e306c605ef398771ecbb903d), b73a4e19/R1 (f4a596014c227d468eb06858ccb8ebfe675a7d20), and 93e06dda HANDOFF. Earlier original integrality and central vanishing are used only as indicated, not to prove (4).

Supplementary local check: 7 numerical sigma-trace tests at 70 decimal digits and 298 exact rational finite-difference identities across p=7,11,19,23,31,43,47,59,67 passed; these are not Sha tests and are not necessary for the proof. The local extended proof and script are preserved. Literature: Jaswal, Dec 9 2026, https://manvirjaswal.github.io/papers/congruent-rank-two/ and https://hexagonmath.org/2612.00903v1 , fixed-p theorem and finite range only; unverified global arguments not used. Chang–Xiao arXiv:2611.38422 finite range on a different curve. No new Lean input. Both native partial clones failed DNS; API rule reads do not count as pull. Primary rate limit occurred and later an API read recovered. Complete issue/comment/source/priority audit and prescribed subagents unavailable or incomplete.