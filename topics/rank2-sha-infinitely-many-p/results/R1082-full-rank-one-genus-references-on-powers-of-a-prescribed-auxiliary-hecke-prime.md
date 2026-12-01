# A full genus reference on powers of a prescribed auxiliary Hecke prime

**已证明。** 存在正密度的研究素数 \(p\equiv7\bmod8\)、\((p/137)=(-7/p)=1\)，使对每个 \(a\ge1\)，都有正密度辅助素数 \(\ell\equiv-1\bmod p^a\)。对同一 \(\ell\) 和所有充分整除的 \(k\)，原方程 \(\ell^{p^k}=B^2+959sf^2\) 有 \(4\mid B,\ell\nmid B,(sf,959)=1\) 的解，\(s\) 无平方且 \(s\equiv1\bmod8\)，其完整判别式 \(-959s\) 的负属点在希尔伯特类域内不被 \(p\) 整除。辅助 \(\ell\) 在该二次域分裂。原 \(\chi_{137}\) 属的一阶非消仍待证明。

Use the fixed Tunnell form \(g=\sum b(t)q^t\), the depletion \(g^\circ=\sum_{(t,959)=1} b(t)q^t\), and the cusp form \(F=\theta(16z) g^\circ(959z)=\sum A(m)q^m\) from [the full rank-one genus point](R1082-a-nondivisible-full-rank-one-genus-point-on-deep-frobenius-norm-shells.md). Its weight is two. Its nebentypus at every odd \(\ell\nmid 959\) away from the level is \(\delta_\ell=(959/\ell)\). Indeed \(g\) has trivial half-integral nebentypus, square-scaling the unary theta by 16 contributes a trivial quadratic character, and scaling the odd half-integral form by 959 contributes \((959/\cdot)\). The four theta multipliers together give the ordinary weight-two slash. The depletion uses the square of the principal Dirichlet character and preserves the character on units. Fix a common tame level \(L\) with prime factors contained in \(2\cdot7\cdot137\).

## Removing every imprimitive auxiliary norm

Take \(\ell\equiv7\bmod8\), \(\ell\nmid Lp\), and \(\ell\equiv-1\bmod p\). For positive odd \(v\) let \(D_v\) be the complete contribution to \(A(\ell^v)\) from pairs \(4\mid B\), \(\ell\nmid B\), \(t=(\ell^v-B^2)/959>0\) coprime to 959. The coefficient identity has no \(B=0\) term since \(959\nmid\ell^v\). If \(B=\ell^d B'\) then \(2d<v\), and \(t=\ell^{2d}t'\) with \(\ell\nmid B't'\) and \((-t'/\ell)=\delta_\ell\). The half-integral Hecke recurrence has \(a_\ell(E_1)=0\). Thus the successive factors \(b(\ell^{2d}t')/b(t')\), read as coefficient identities even when \(b(t')=0\), are
\[
 K_{2j}=(-\ell)^j,\qquad K_{2j+1}=-\delta_\ell(-\ell)^j .
\]
The condition \(4\mid B\) and the fixed depletion are preserved in both directions. Consequently \(A(\ell^v)=\sum_{2d<v}K_dD_{v-2d}\). On odd power series this convolution multiplies by \((1-\delta_\ell X^2)/(1+\ell X^4)\). Modulo \(p\) the inverse is \(1+\delta_\ell X^2\). With negative subscripts understood to give zero, this proves
\[
 D_v\equiv A(\ell^v)+\delta_\ell A(\ell^{v-2})\pmod p.
\]

Decompose \(F\) in normalized newforms and their degeneracy translates. At positive powers of \(\ell\) only the unshifted terms \(\sum_i c_i f_i\) contribute. All denominators and coefficient fields are fixed independently of \(p\). Exclude the finitely many denominator primes. The determinant of the two-dimensional representation for \(f_i\) at \(\ell\) is \(\ell\delta_\ell\equiv-\delta_\ell\bmod p\). The determinant term in the preceding equation subtracts just the old Euler middle term. For every positive odd \(v\) this gives
\[
 D_v=\sum_i c_i\,\operatorname{tr}\bigl(\bar\rho_{i,p}(\mathrm{Fr}_\ell)^v\bigr)
 \quad\text{in }\overline{\mathbf F}_p .
\]
This identity also applies to scalar and nonsemisimple Frobenius. Fix a Galois coefficient field for all the \(c_i,f_i\) and take \(k\) divisible by its degree. The Frobenius power identity for traces in characteristic \(p\) yields \(D_{p^k}\equiv A(\ell)\pmod p\). It only uses the residual trace in the coefficient field.

## Keeping the prescribed cyclotomic multiplier

Apply the uniform homothety theorem to the fixed Jacobian \(J_1(L)\) over \(\mathbf Q(\zeta_{8L})\). There is a fixed positive integer \(c\) for which its \(p\)-adic image over that field contains all scalars in \((\mathbf Z_p^\times)^c\). The weight-two representations above occur in this Jacobian. [Galateau–Martínez, *Homothéties explicites des représentations \(\ell\)-adiques*, Theorem 1.5 (Serre), p. 568](https://www.numdam.org/item/10.5802/jtnb.1257.pdf)

Select a single prime \(q_0\nmid 2cL\) with \(q_0\equiv1103\bmod 8L\) and \(A(q_0)\ne0\). To do so use a fixed auxiliary Tate prime \(r>2\) avoiding the coefficient denominators, the level and 1103. Chebotarev with the mod-\(r\) representations and the fixed ray gives infinitely many \(q_0\) with the same traces modulo \(r\) as 1103. The original single-shell calculation \(A(1103)=2\) gives the assertion.

Take \(E=\mathbf Q(\zeta_m)\), with \(m=\operatorname{lcm}(8,7,137,2c)\). The polynomial \(X^{2c}+q_0\) is Eisenstein at every prime above \(q_0\) in \(E\). Any automorphism of \(E\) therefore lifts to \(E((-q_0)^{1/(2c)})\) fixing the displayed root. This is a Galois extension of \(\mathbf Q\). Use a lift whose action on the cyclotomic base gives \(p\equiv7\bmod8,\ p\equiv1\bmod7,\ p\equiv1\bmod137\). The CRT gives such an automorphism, including when some of these primes divide \(c\). Chebotarev gives a positive-density set of \(p\), excluding finitely many ramified primes and the divisors of \(A(q_0)\). The root fixed by a representative of its Frobenius class gives a \(2c\)-th root \(b\) of \(-q_0\) in \(\mathbf Z_p^\times\), after Hensel lifting. Thus \(u=b^{-c}\in(\mathbf Z_p^\times)^c\) satisfies \(u^2=-1/q_0\).

Let \(g\) be an element of the Galois group over \(\mathbf Q(\zeta_{8L})\) acting by \(u\) on the Tate module of the fixed Jacobian. The Weil pairing gives cyclotomic multiplier \(u^2\). The product \(g\,\mathrm{Fr}_{q_0}\) acts on \(p\)-power roots of unity by \(-1\), and on \(\zeta_{8L}\) as \(\mathrm{Fr}_{q_0}\). For any preset \(a\) impose this conjugacy class in a finite quotient recording the mod-\(p\) traces of the finitely many \(f_i\), the \(8L\)-ray, and \(\mu_{p^a}\). Chebotarev gives a positive-density family of \(\ell\) with
\[
 \ell\equiv7\bmod8,\qquad \ell\equiv-1\bmod p^a,\qquad
 A(\ell)\equiv u A(q_0)\ne0\bmod p .
\]
The density here is for each fixed \(p,a\), with no uniform quantitative assertion as \(a\) grows.

## The actual Hilbert class field

For every such \(\ell\) and \(k\), the complete sum \(D_{p^k}\) has a summand nonzero modulo \(p\). Write its positive \(t\) as \(sf^2\), \(s\) squarefree. The local Hecke recurrences at each prime of \(f\), including the possible study prime, give \(b(sf^2)\in b(s)\mathbf Z\); the fixed depletion excludes 7 and 137 from \(f\), while \(t\equiv1\bmod8\) forces \(f\) to be odd. Hence \(p\nmid b(s)\), \(s\equiv1\bmod8\), and \(D=-959s\) is fundamental with 2 split. The point and height identification in the preceding paper gives \((1-c_{\rm conj})Y_s=\pm b(s)(1-c_{\rm conj})Y_1\) modulo torsion on the fixed negative line of \(E_{959}\). It gives nondivisibility there for all sufficiently large study primes. This persists over \(H_K\) for \(K=\mathbf Q(\sqrt D)\): the ramification index over \(\mathbf Q_p\) is at most two since \(H_K/K\) is unramified, whereas the good supersingular \(E_1[p]\) has niveau-two tame inertia characters of order \(p^2-1\). Thus it has no nonzero \(H_K\)-rational \(p\)-torsion, and a division point would descend uniquely to \(\mathbf Q(\sqrt{-959})\).

The auxiliary \(\ell\) itself splits in \(K\): \(B\) is a unit at \(\ell\), so the two factors \(B\pm\sqrt{B^2-\ell^{p^k}}\) have disjoint support above \(\ell\). Each generates the \(p^k\)-th power of the appropriate prime. The order of that prime in the class group divides \(p^k\). Its exact order remains undetermined. It does not control the splitting of the study prime in \(K\), its logarithmic phase, or the \(\chi_{137}\) genus derivative. The inert regular conductor used in a separate first-derivative argument would be an additional prime.