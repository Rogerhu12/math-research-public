# R2534 — Dyadic ideal classes of a full Heegner witness at every prime splitting a fixed finite extension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-dyadic-ideal-classes-of-a-full-heegner-witness-at-every-prime-splitting-a-fixed-finite-extension.md)。以下保留全部证明正文。

# Dyadic ideal classes of a full Heegner witness at every prime splitting a fixed finite extension

Fix $E:y^2=x^3+225$, $N=24300$, a sufficiently large study prime $p\nmid\#E(\mathbf F_{p^2})$, $m\ge1$, and distinct primes $q,r$ inert in the target CM field and congruent to $-1\bmod p^m$. Use the original $W(\mathbf F_{p^2})/p^m$-valued two-conductor Heegner derivative after the entire Hilbert trace. Its value at a maximal imaginary field $F$, with an allowed choice of old roots, torus generators and study type, is denoted $S_{F,m}$. The old primes $2,3,5$ split and $p,q,r$ are inert in $F$. The [full Brandt criterion](../notes/2026-12-12-every-complete-two-prime-heegner-reading-in-one-supersingular-brandt-operator-after-a-weight-two-sturm-bound.md) allows a nonunit nonzero value.

Suppose $S_{F_0,m}\ne0$ for one such field and choices. Denote its absolute discriminant by $d_0$. Prescribe the splitting behavior of $F_0$ at any finite set $V$ of additional primes unramified in $F_0$. There exist an integer $h>0$, a finite Galois extension $K/\mathbf Q$ unramified at **every divisor of $d_0$**, and a fixed finite set of primes $S'$ disjoint from the divisors of $d_0$, with the following property. For **every** sufficiently large prime $L$ completely split in $K$ there is a maximal field $F$ having a complete nonzero reading at these same $p,m,q,r$. It has the prescribed splitting at $V$, is unramified throughout $S'$, and satisfies
$$
                 |\operatorname{disc}F|\le 4\cdot2^h L,\qquad
                 L\mathcal O_F=\mathfrak l\overline{\mathfrak l},
                 \qquad [\mathfrak l]=[\mathfrak p_2]^{-h}
                        \quad\text{in }\mathrm{Cl}(\mathcal O_F).                 \tag{1}
$$
Here $\mathfrak p_2$ is determined by the contracting direction of the original marked $C_4$, and one of the two primes above $L$ occurs in (1). The entire calculation furnishing (1), with the original orientation and no diamond shift, has value **exactly $2S_{F_0,m}$**. In particular one can choose the witnessing value with $p$-valuation no greater than that of the seed. The integer $h$ and extension are independent of $L$. The ramification set of $K$ is contained in $S'$.

This strengthens the [spherical propagation theorem](../notes/2026-12-12-a-spherical-hecke-functional-for-all-complete-heegner-derivatives-and-propagation-of-one-nonzero-maximal-field-reading.md) by using a fixed dyadic ideal class, giving a class identity and a linear discriminant bound at every prime of a whole prescribed splitting set. The [old directed $2$-operator](../notes/2026-12-12-the-old-forward-two-isogeny-operator-and-the-trace-fifteen-shell-for-every-maximal-heegner-field.md) already isolates the seed by a dyadic closed walk. Its raw isolating level can involve **all** primes dividing the seed discriminant. We remove them below by an exact integral sum over the unwanted conductor strata.

## The unframed ramified conductor sum

Write $A_j=a_{s^j}(E)$ for the usual good coefficients at an odd prime $s$, so $A_0=1$, $A_1=a_s$, and $A_{j+1}=a_sA_j-sA_{j-1}$ for $j\ge1$. Suppose $s\mid d_0$. Such an $s$ is outside $2\cdot3\cdot5pqr$. At the full Hilbert derivative, sum the packets of optimal local conductor $1,s,\ldots,s^e$ with all other local choices kept fixed. The result is
$$
                                  A_e S_{F_0,m}                                      \tag{2}
$$
when the other conductors are one. In general the same factor acts on the remaining complete packets.

Indeed, on the conductor-one orbit the ramified neighbor is the single horizontal ideal translate. Its full Hilbert trace is the same as that of the starting point. The $q,r$ derivatives commute with the translated norm modulo $p^m$, by cyclic invariance after the full trace. All $s$ remaining neighbors form the conductor-$s$ trace. Thus the scalar for that trace is $u_1=a_s-1$, whereas $u_0=1$. At the next step the unique ascending neighbor has multiplicity $s$ after the first full trace, since the first conductor degree at a ramified prime is $s$. At every later step there is again one ascending and $s$ descending neighbors, and each lower vertex has $s$ lifts. It follows that $u_{j+1}=a_su_j-su_{j-1}$ for $j\ge1$. Consequently $u_j=A_j-A_{j-1}$ for $j\ge1$, with $A_{-1}=0$, and summation telescopes to (2). There are no exceptional units since the stipulated splitting at $2,3,5$ excludes the two exceptional imaginary fields. For several $s$ the coprime neighbor operations commute. The unique ramified horizontal ideal may act nontrivially on an individual point, but it permutes the complete orbit also with the other coprime ring conductors present. This proves the product version of (2) integrally.

Choose the prime $\mathfrak p_2$ of the seed specifying its old $C_4$. Choose $H>0$ with $\mathfrak p_2^H=(\alpha)$, so $\operatorname{Nm}\alpha=2^H$. The ideal powers show that $\alpha/\bar\alpha$ is not a root of unity. Put $c_t=[\mathcal O_{F_0}:\mathbf Z[\alpha^t]]$, and choose the sign of its coefficient separately when writing $2\alpha^t-\operatorname{Tr}(\alpha^t)$ as a multiple of a chosen $\sqrt{-d_0}$. For every $s\mid d_0$ one has the exact formula
$$
                            v_s(c_t)=v_s(c_1)+v_s(t).                              \tag{3}
$$
In the ramified quadratic completion, normalized by $v(s)=2$, $\alpha$ and $\bar\alpha$ are units and $\rho=\alpha/\bar\alpha$ satisfies $v(\rho-1)\ge1$. For $s\ge7$ the binomial expansion gives $v(\rho^t-1)=v(\rho-1)+2v_s(t)$: a unit exponent preserves the valuation, and at exponent $s$ the linear term has strictly smaller valuation than every later term. Subtracting $v(\sqrt{-d_0})=1$ from the valuations of $\alpha^t-\bar\alpha^t$ and $\alpha-\bar\alpha$ proves (3).

The recurrence on $(A_j,A_{j-1})$ is invertible over $\mathbf Z/p^m$, since $s\ne p$. Its sequence starting at $(1,0)$ is purely periodic. Choose $e_s\ge v_s(c_1)$ a multiple of its period. Taking
$$
                              t=\prod_{s\mid d_0}s^{\,e_s-v_s(c_1)}
$$
gives $A_{v_s(c_t)}\equiv1\bmod p^m$ simultaneously for every ramified $s$. Put $h=Ht$, $\alpha_0=\alpha^t$, $c=c_t$, and $T=\operatorname{Tr}(\alpha_0)$. This trace is odd because the two dyadic eigenvalues have valuations $h,0$. In particular it is nonzero. We will sum all the local strata at divisors of $d_0$, even when $s\mid c$, without adding a single level prime there.

## One integral endpoint functional

Use the native directed $2$-segment of the old level, with $U_2$ the forward operator. Add actual odd linear frames at $3,5,p,q,r$, at the extra primes of $V$ and at every odd prime dividing $c$ **outside $d_0$**. At $p$ use the quaternion unit frame. Denote the resulting prime support, including two, by $S'$. It is disjoint from $d_0$. At the additional unramified places require the same split or inert type as the seed. We now describe a single fixed weight $\Lambda$ on paths returning to the original old vertex. As in spherical propagation keep just one initial raw frame per old state and read the local matrices of the closing endomorphism $\pi$ from its terminal frame. They have at most one simultaneous sign ambiguity. The old source has automorphism group $\{\pm1\}$.

Choose $M$ with $p^M>2\sqrt{2^h}+|T|$ and $p^M>2|T|$. Select the sign by $\operatorname{trd}\pi\equiv T\bmod p^M$ and reject the endpoint if neither sign passes. Call its signed trace $T'$. Write $c_*$ for the signed index with $2\alpha_0-T=c_*\sqrt{-d_0}$ in the seed orientation. At every odd framed place test the local trace-zero matrix
$$
                             b=(2\pi-T')/c_* .                                     \tag{4}
$$
Use enough precision to test its integrality and its residue after this division, including the full Hodge precision at $p$. Equivalently, requiring integrality first means that the integral order contains the local half-generator obtained by removing the indicated scalar depth. Require $b^2$ to be a unit, with the admissible old and auxiliary residue masks as for the seed, also imposing its selected square class at the extra places. Read the old roots, tangent type, cyclic torus generators and actual local two-prime Witt value from these matrices as in the full Brandt criterion. One can fix the residues of the abstract generator and transport the matching orientation along each orbit; at $q,r$ realize the same generator choices as in the seed. These tests use one finite depth, since $c_*$ is fixed. At the unframed dyadic place the forward operator itself imposes the contracting direction on $C_4$. At a framed place outside the original problem, (4) and its unit discriminant force the optimal local intersection to be the maximal quadratic order. There is no test at the divisors of $d_0$.

At norm $2^h$ the trace bound and the congruence give the exact trace $T$. Thus the closing elements are precisely the seed's algebraic integer $\alpha_0$ in the various oriented embeddings. The optimal order between $\mathbf Z[\alpha_0]$ and $\mathcal O_{F_0}$ has conductor dividing $c$. At a framed odd divisor of $c$, integrality of (4) recovers the maximal local order, and the directed $2$-segment is already maximal split. At $s\mid d_0$ every conductor from exponent zero through $v_s(c)$ is allowed. For each resulting global optimal order, the oriented Deuring lifting correspondence counts its complete ring class packet once: the contracting choice, old roots and $p$-type are fixed, the sign is unique, and each closing kernel determines its path. Its weights are exactly the two-conductor derivative on that orbit, as the order is maximal at the original marked odd primes. Applying (2) therefore gives
$$
            \Lambda(U_2^h)
               = \left(\prod_{s\mid d_0}a_{s^{v_s(c)}}(E)\right)S_{F_0,m}
               = S_{F_0,m}\qquad\text{in }W(\mathbf F_{p^2})/p^m.                  \tag{5}
$$
This is the reason for changing the exponent of the fixed dyadic generator.

## Good primes acting as two on the framed lattice

There is a finite Galois extension $K/\mathbf Q$ unramified outside $S'$ for which
$$
                         T_L\equiv2\,\mathrm{Id}\pmod {p^m}
                   \quad\text{on the actual integral frame-state lattice}          \tag{6}
$$
whenever $L$ completely splits in $K$, $L\notin S'$. In fact the simultaneous characteristic-zero good Hecke eigenvalues on the definite quaternion set are Frobenius traces of Deligne's two-dimensional representations, and on norm-character constituents one uses $\psi\oplus\psi\chi_{\rm cyc}$. All are unramified outside $S'$. The simultaneous trace operators are continuous in a fixed diagonalizing basis and have value $2\,\mathrm{Id}$ at the identity. Conjugation back to the integral state basis is a fixed matrix operation, so on a sufficiently small open normal subgroup they agree with $2\,\mathrm{Id}$ modulo $p^m$ in that basis. This allows for any denominators of eigenprojectors. The common finite quotient may be taken unramified outside $S'$. See the Galois-trace proof in the spherical propagation theorem, [Nekovář on the definite Hecke sets](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf) and [Deligne on the attached representations](https://www.numdam.org/item/SB_1968-1969__11__139_0/).

Combine (5) and (6) to get
$$
                         \Lambda(U_2^h T_L)=2S_{F_0,m}.                             \tag{7}
$$
The directed $2$-steps and the good prime step commute. A closing endomorphism of this product has norm $2^h L$, its dyadic ideal is precisely the $h$th power of the contracting prime, and $|T'|\le2\sqrt{2^h L}$. The fixed congruence excludes $T'=0$. For $L>4\cdot2^h$ we have $0<|T'|<L$. In particular $L$ is unramified split in its generated quadratic field, since $T'^2-4\cdot2^h L$ is a nonzero square modulo $L$. The endomorphism generates an imaginary quadratic field because its $2$-valuations differ and the definite algebra has no real quadratic subfield. Its maximal discriminant divides the absolute value of this polynomial discriminant. Its principal ideal has exactly the factorization $\mathfrak p_2^h\mathfrak l$. This proves the assertions (1) for every accepted packet, including those having nonmaximal optimal order away from $S'$.

For precision, group the returns by signed polynomial, optimal order and choices at the marked places. In each such group the local tests and Hodge lift transport around the full ideal orbit. If several labeled embeddings occur they can be separated into their complete oriented packets. Each weight sum equals the full order-conductor derivative, and its conductor is prime to the original $Npqr$. Its norm to the maximal-field derivative is an integral sum of translates by the good Euler relations. After the complete trace and the two cyclic derivatives these are integral multiples of the admissible maximal-field readings, exactly as in the imprimitive descent of the full Brandt criterion. With every maximal-field reading divisible by $p^{v+1}$, their entire sum would be divisible by $p^{v+1}$. Apply this with $v=v_p(S_{F_0,m})<m$ to (7) to find the required maximal field. All framed local orders are unramified and have the designated type by (4); the dyadic place is split. Thus all its ramified primes lie outside $S'$.

## Excluding fields and choosing opposite splitting behavior

Let $\mathscr F$ be any finite collection of imaginary quadratic fields unramified everywhere on $S'$. The compositum of their Hilbert class fields is unramified at every finite prime of $S'$, while $K$ is unramified away from $S'$. Their intersection is unramified everywhere finite over $\mathbf Q$, hence trivial. Chebotarev permits $L$ to split completely in $K$ and to act by complex conjugation on that entire compositum (up to conjugacy). This has positive density and makes $L$ inert in every member of $\mathscr F$. The field in (1) must then be new. In particular, for a positive density of $L$ the seed itself is inert whereas an actual complete witness has $L$ split with the displayed ideal-class relation. Any finite collection of prior outputs may instead be excluded using the very same $h,K$. Requiring additional unramified splitting types at a finite set can be done at the beginning using $V$.

All primes being propagated in (6) are isogeny degrees. The study prime is fixed, and the existence of the first complete seed for infinitely many different study primes remains unresolved.
