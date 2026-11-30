# R1082：固定Pell背景中两属twist的正根数选择

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**固定背景与根数计算已证明；主目标未完成。** c先固定再令研究p变化；原类群、FL与完整ray头证明保持。本条只消除c=11背景强制的两个中央零，尚未给新中央值或其p赋值。

Let $E=389a1$, $K=\mathbf Q(\sqrt{-43})$. In this note the prime denoted $c$ is fixed once, independently of the research prime $p$ and of the later split auxiliary prime $q$. This construction explains a difference between two backgrounds with identical active Galois coefficients. It concerns root numbers, with no inference of nonvanishing from their sign.

## The original choice $c=11$

Consider the exact Frobenius-three progression $p\equiv3\bmod389$, $p\equiv3\bmod16$, with the other original Frobenius and ordinarity restrictions. Write $11(473p+1)/4=d s^2$. At $389$ the nonzero residue $d s^2$ is $11\cdot355=3905\equiv15\bmod389$. Quadratic reciprocity gives $(3/389)=-1$ and $(5/389)=1$, hence $(d/389)=-1$. Since $(p/389)=-1$ and $(-1/389)=1$, one has $\chi_{-pd}(389)=+1$. Also $\chi_K(389)=(389/43)=(2/43)=-1$. Thus the other discriminant $43pd=(-43)(-pd)$ has $\chi_{43pd}(389)=-1$.

The normalized root number of $E$ is $+1$. For a quadratic fundamental discriminant $D$ coprime to its conductor $389$ the ordinary newform quadratic-twist functional equation multiplies the root number by $\chi_D(-389)$: equivalently the normalized Gauss-square factor is $\chi_D(-1)$ and the conductor contribution is $\chi_D(389)$. The two discriminants $D_-=-pd$ and $D_+=43pd$ have respective signs negative and positive, and are prime to $389$. In this first background both associated twists of $E$ consequently have root number $-1$. In particular neither central complex value can be used as a nonzero input on that progression. This does not affect the statements about the two original moving theta heads.

## A different fixed $c$ with both root numbers $+1$

Choose any prime $c$ satisfying
$$
 c\equiv11\pmod {16\cdot43},\qquad
 c\equiv(1-129)^{-1}\pmod {389}.
$$
The two unit residue conditions are compatible, so Dirichlet's theorem supplies such primes; exclude $389$. Set $m=43c$, let $p$ be as above sufficiently large relative to this chosen $c$, and define
$$
 n=(mp+1)/4,\qquad cn=d s^2,\qquad d\ {\rm squarefree}.
$$
Then $c\mid d$ because $c\nmid n$. We have $n\equiv3\bmod4$, $d\equiv1\bmod4$, and $(d s,43p)=1$. Since $(c/43)=(11/43)=1$, $c$ splits in $K$. Moreover $(d/43)=(c/43)$, since $4n\equiv1\bmod43$. The local tame-character gluing on $-1$ in the mixed conductor proof is therefore still valid. The real discriminant $D_+=43pd$ has the indicated actual unit
$$
 2mp+1+4s\sqrt{43pd},
$$
whose norm is one because $(2mp+1)^2-1=4mp(mp+1)=16s^2(43pd)$. Its increment at the place above $p$ has exact uniformizer valuation one. Both $D_\pm$ are fundamental, with absolute values bounded by a constant depending only on $c$ times $p^2$.

For every $\ell\mid d$ one has $p\nmid\ell(\ell^2-1)$ for all sufficiently large $p$: this is immediate for the fixed $c$, and for $\ell\mid mp+1$, writing $\ell=ap\pm1$ would imply $\ell\mid a\mp m$, with bounded $a$. The only identity with a growing prime would mean $\ell=mp+1$, an even composite. The class-number argument for $m=473$ now works verbatim at this fixed $m$. More explicitly the exceptional discriminants for the $L(1,\chi)$ estimate still number $O_c(X^{1/4})$, the real class number is $O_c(p\log\log X/\log p)$, the imaginary class number is $O_c(p\log\log X/s)$, and $2^{\omega(d)}$ still divides the latter. The small-complement sieve applies to the two distinct residues $0,-m^{-1}$ away from the fixed primes dividing $2m$, giving $X(\log X)^{-7/4+o(1)}$. Standard Selberg weights are $D^{o(1)}$ for the chosen level parameter; this suffices for the cited remainder bound. Thus both class numbers are prime to $p$ at relative density one on the original compatible Frobenius class. The two primitive residual parents remain absolutely irreducible upon restriction to the Taylor–Wiles quadratic field, since $c\mid d$, independently of $43p$. All three adjoint quadratic summands, the local Fontaine–Laffaille comparison and the true two-ray transfer therefore use the same formulas, now at these new fields and this new physically specified conductor. The crossover quadratic character is the new $\chi_d$ everywhere, including in the original split-$q$ correction.

At $p\equiv3\bmod389$ one has $4cn\equiv c(129c+1)\equiv c^2\bmod389$. Hence $(d/389)=1$ and $389\nmid d$. Now $\chi_{D_-}(389)=-1$, $\chi_{D_+}(389)=+1$, so both twists of $E$ have root number $+1$ by the same coprime-level functional equation. This result removes the forced central zeros of the $11$ background on this Frobenius class. It gives neither central value nor its $p$-valuation. The previous proof of the actual first-derivative criterion also requires its same original local, norm and finite-plane hypotheses.


## Dependencies at the changed fixed constant

The counting and integral-head arguments used here are those of [the moving split-Pell theorem](R1082-moving-split-pell-minimal-theta-head.md) and [its full tame inert-conductor extension](R1082-moving-tame-inert-full-ray-maps.md). All constants in those estimates may depend on the one chosen prime \(c\). Once \(c\) is chosen it is held fixed for the whole infinite sequence of research primes.

The original \(c=11\) fields and the new \(c\) fields are separate backgrounds. At the new background every occurrence of \(\chi_d\), its two quadratic adjoint fields and the original split-\(q\) correction must use the new squarefree \(d\); no prior genus \(L\)-value or rank-one point is transported by this root-number calculation alone.
