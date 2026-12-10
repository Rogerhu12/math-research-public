# At most two invariants per marked ideal and the one-bad-prime test

**Proved.** Let $T$ be a cubic field of negative discriminant, unramified at three. Fix any nonzero fractional ideal $I$ of $T$. Among non-CM rational elliptic curves with irreducible two-division cubic field $T$ and $v_3(J)>0$, where $J=j(E)$, there are at most **two** distinct $J$ with the primitive ideal defined below equal to the primitive normalization of $I$. No integrality, bound on the pole depths, or restriction on the rational cube class of $J$ is needed. There is a test using just the unit group of $T$ which lowers two to one. We give consequences both for the earlier isolated-prime cubic class and for an arbitrary single bad prime.

## 1. The mark and its primitive ideal

Choose the isomorphism from the field of one nonzero two-torsion point to $T$. This choice is unique once that field is fixed, since a complex cubic field has trivial automorphism group. Choosing another of the three conjugate fields and transporting back has the same effect. With $r_i$ the three abscissas set

$$
 w=-\frac{(r_2-r_3)^2}{(r_1-r_2)(r_1-r_3)},\qquad u=w-1.
$$

By the [marked pole identities](R2119-the-marked-pole-ideal-in-the-cubic-two-division-field-and-a-quadratic-discriminant-bound.md),

$$
 \operatorname{Tr}(u)=0,\qquad
 u^3=(J/256)(u+1),\qquad Nu=J/256 .
$$

In particular $u$ is nonrational, since a rational trace-zero element is zero. Multiply $u$ by the unique rational scalar making $\alpha$ integral, primitive (not in $l\mathcal O_T$ for any rational prime $l$), and of positive norm. Indeed the coordinates in any integral basis may be cleared and divided by their gcd, with the sign selected last. Define $I_E=(\alpha)$. A fractional ideal is normalized likewise by rational scaling to an integral ideal not contained in any $l\mathcal O_T$; equivalently clear denominators and divide out the common integral content of a lattice basis.

Write $m=N\alpha$, $b=\operatorname{Tr}(\alpha^2)/2$. Comparing the characteristic polynomial $X^3-bX-m$ with that of $u$ gives

$$
                   u=(b/m)\alpha,\qquad J=256 b^3/m^2.             \tag{1}
$$

For $v_3(J)>0$ every local conjugate of $u$ at three has valuation $v_3(J)/3$ by the one-segment Newton polygon. As three is unramified, this is integral, and primitivity forces all conjugates of $\alpha$ to be units at three. Thus $3\nmid m$ and $3\mid b$. The algebra $\mathcal O_T/3$ is a product of finite fields. Hence $\alpha^3=m$ there implies $\alpha=m\bmod 3\mathcal O_T$. In particular all actual positive-norm generators for the same primitive ideal have **the same nonzero scalar residue**.

## 2. Two zeros in the one-variable unit group

Suppose one such generator $\alpha_0$ exists. The ratios to it belong to the norm-one units congruent to one modulo three. This group is infinite cyclic by the unit theorem: the field has one real place and one complex pair, and $-1$ has norm $-1$. Write $\epsilon$ for a generator, $A=\mathcal O_T\otimes\mathbf Z_3$ and $L=\log\epsilon\in3A$. Write

$$
                  L=c+3^k h,\quad c\in3\mathbf Z_3,\quad
                  k\ge1,\qquad \bar h\notin\mathbf F_3\cdot 1.
$$

Here $k$ is the largest possible depth modulo scalars. It is finite: $\operatorname{Tr}(L)=0$ by the norm, a scalar of trace zero in characteristic zero must vanish, and the exponential is inverse to the logarithm on $3A$. Thus $k$ and $\operatorname{Tr}(h)\bmod3$ can be read to finite precision, and the latter's vanishing is unchanged by replacing the generator by its inverse or the scalar lift by another one.

For any integer $n$ the zero of $\operatorname{Tr}(\alpha_0\epsilon^n)$ is equivalent to a zero at $z=n$ of

$$
 F(z)=\operatorname{Tr}(\alpha_0\exp(3^k hz))
     =\sum_{j\ge1} \frac{3^{kj}}{j!}\operatorname{Tr}(\alpha_0 h^j)z^j.
$$

The scalar factor $\exp(cz)$ is a unit. If $\operatorname{Tr}(h)\ne0\bmod3$, the first coefficient has valuation $k$ and all later coefficients have strictly higher valuation by $v_3(j!)\le(j-1)/2$. This gives **at most one** zero in $\mathbf Z_3$.

Otherwise $\operatorname{Tr}(h^2)\ne0\bmod3$. Indeed after splitting the étale algebra, if the three coordinates sum to zero and their squares sum to zero, the first two elementary symmetric functions vanish. Their cubic has a single geometric root in characteristic three, so all coordinates are equal, contrary to the choice of $h$. It follows that the quadratic coefficient has valuation exactly $2k$. Every coefficient with $j\ge4$ has valuation strictly larger than $2k$ by the same factorial estimate. At $j=3$, where the estimate alone might tie, we have
$\operatorname{Tr}(\alpha_0h^3)\equiv m\operatorname{Tr}(h)^3=0\bmod3$,
which gives the strict inequality also in this case. Strassmann's theorem gives at most two zeros. For clarity, the bound used here follows by dividing a convergent restricted power series by $z-a$ at a zero $a\in\mathbf Z_3$: if the coefficients are $f_i$, the quotient coefficients are $\sum_{i>j}f_i a^{i-1-j}$. The last index of maximal absolute value drops by one. Iteration proves the bound.

Different integer exponents give distinct elements, so (1) proves the assertion. Enumeration for a supplied ideal is effective: use a basis $v,z$ of its primitive normalization intersected with the trace-zero plane and solve $N(Xv+Yz)=m$, with $m$ the positive ideal norm. The binary cubic has no rational projective zero, hence is irreducible. This is the usual effective Thue problem as in [the previous per-field theorem, §3](R2119-at-most-three-integral-invariants-below-1728-per-original-cubic-two-division-field.md). The proof counts only solutions with the stated local conditions.

For example in the [previous per-field theorem](R2119-at-most-three-integral-invariants-below-1728-per-original-cubic-two-division-field.md) the actual element $4(w-1)/n$ has ideal $\mathfrak l^2\mathfrak P^j$ with two and $p$ totally ramified and $j=1$ or $2$. It is already primitive. Thus on the part with three unramified in $T$ and $3\mid J$ its bound of three drops to two per field, or to one under the first-coefficient test. Neither $p$ nor an orientation choice is needed as extra input: both prime ideals and the coefficient prime are determined there as in that theorem, and $j$ is prescribed by $p\bmod 9$.

## 3. Only one possible bad prime

Let $q\ge5$ be prime and let $E/\mathbf Q$ be non-CM, good away from $q$. Suppose there is a nonsurjective prime $p>37$. By [the one-varying-additive-prime theorem, assertion 3 and proof](R2119-a-cubic-invariant-and-curves-with-one-varying-additive-prime.md) we have $q\equiv7\bmod12$, $K_p=\mathbf Q(\sqrt{-q})$, defect four at $q$, and

$$
 J=t^3,\qquad t=12+\sigma\,3x^2,\quad 0\ne x\in 3\mathbf Z,\quad
 \sigma\in\{1,-1\},\qquad [t^2+12t+144]=[3q]
$$

in rational square classes. In particular $[J-1728]=[\sigma q]$ and $3\mid J$. There is no rational two-isogeny by [Lemos as used in R1271, §1](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md). Thus the splitting field $L=\mathbf Q(E[2])$ has group $S_3$, quadratic subfield $F=\mathbf Q(\sqrt{\sigma q})$ and a cubic subfield $T$ as above (now possibly totally real). The sign identity follows also from $J-1728=c_6^2/\Delta$. At every odd prime other than $q$, including three, $L$ is unramified by good reduction; inertia at $q$ is a transposition because it is cyclic of order dividing four and has nontrivial sign.

In $T$ use the particular positive-norm generator

$$
               a=16u/t,\qquad a^3-ta-16=0,\qquad Na=16.           \tag{2}
$$

Good reduction at two gives $v_2(t)=0$ or $v_2(t)\ge4$ as in the cited theorem. If $x$ is odd, $t$ is odd and $t^2+12t+144\equiv5\bmod8$, so $q\equiv7\bmod8$. If $4\mid x$, then $v_2(t)=2$, impossible. For $x=2z$ with $z$ odd the plus sign yields $v_2(t)=3$, impossible; the minus sign yields $v_2(t)\ge5$. Now $(t^2+12t+144)/16\equiv1\bmod8$, giving $q\equiv3\bmod8$. This proves the following exhaustive alternatives.

### $q\equiv19\bmod24$

Only $\sigma=-1$ occurs. The polynomial of $a/2$ is $X^3-(t/4)X-2$, Eisenstein at two. Thus $2\mathcal O_T=\mathfrak l^3$ and

$$
                     I_E=(a/2)=\mathfrak l .
$$

In particular the unique prime of norm two must itself be principal, with a trace-zero generator of norm two. The discriminant of $T$ is $-4q$: the inertia degrees in the permutation representation give tame discriminant exponents two at two and one at $q$. In particular the ordinary ideal test and the two-value bound apply without choosing any local marking.

More explicitly put $C=\operatorname{Pic}(\mathbf Z+2\mathcal O_F)$, $B=\ker(C\to\operatorname{Cl}(F))$. The cyclic extension $L/F$ is unramified away from two and has tame inertia of order three there. It therefore comes from a quotient $C\to\mathbf F_3$ nonzero on $B$, by the ray class calculation in [R1271, §2](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md). Only that class-field calculation is needed, not its earlier hypothesis on the residue class of $p$. Two is inert in $F$ and the only global units are $\pm1$, so $B$ has order three. If $B\subset3C$ the branch is empty. Otherwise with $r=\dim_{\mathbf F_3} C/3C$ there are $3^{r-1}$ possible kernels: count the linear forms nonzero on the given line and divide by two. Each supplies at most one isomorphism class of cubic field, since all cubic subfields of an $S_3$ closure are conjugate. Consequently at most $2\cdot 3^{r-1}$ distinct invariants can remain for the given $q$, and at most two if $3\nmid h(F)$. Every kernel failing the ordinary principality test in its cubic field is deleted, and the unit test of §2 applies separately to each surviving field.

### $q\equiv7\bmod24$

Here $t$ is odd. Modulo two (2) has a simple root zero, lifting to a degree-one component with $v_2(a)=4$ since $a^2-t$ is a unit there. The other two roots are units. Thus for an unramified degree-one prime $\mathfrak l$ at two,

$$
                      I_E=(a)=\mathfrak l^4 .                       \tag{3}
$$

In particular $[\mathfrak l]$ has order dividing four in the ordinary ideal class group. The decomposition group at two fixes this root, so has order at most two. Thus $L/F$ is everywhere unramified, including at infinity since it has odd degree. It corresponds to an ordinary class quotient of order three.

* For $\sigma=-1$, two splits in $F$, so the decomposition group at two must in fact be trivial. The quotient factors through
$$
       C_-=\operatorname{Cl}(\mathbf Q(\sqrt{-q}))/
                     \langle [\mathfrak p]:\mathfrak p\mid2\rangle.
$$
Here $\operatorname{disc}(T)=-q$. For each possible kernel, retain only the primes of $T$ above two whose classes have order dividing four; there are at most two invariants per retained prime by §§1–2, since (3) is primitive. With $r_-=\dim_{\mathbf F_3} C_-/3C_-$ this gives at most $3(3^{r_-}-1)$ invariants before any deletions: three prime choices per kernel and $(3^{r_-}-1)/2$ kernels.

* For $\sigma=+1$, two ramifies in $F$ and $T$ is totally real, with local algebra $\mathbf Q_2\times F_2$ at two (the decomposition group is generated by a transposition). Thus $\mathfrak l$ in (3) is unique, and if $(2)=\mathfrak l\mathfrak b^2$ then $[\mathfrak b]^8=1$. No rank-one unit count is used here. The class quotient must factor through
$$
 C_+(Y)=\operatorname{Cl}(\mathbf Q(\sqrt q))/
   \langle[\mathfrak p]:\ \mathfrak p\mid l,\ l\text{ prime split in }\mathbf Q(\sqrt q),
                 \ l\equiv3\bmod4,\ l\le Y\rangle
$$
for $Y=420$, and indeed for any $Y<p^2/4$. To see this, such an $l$ is inert in $K_p$ and is good. For $l\ne p$ the nonsplit-normalizer trace and Hasse's bound force $a_l=0$. If $l=p$, good reduction is supersingular by [R15](R15-ramification-splitting-and-cube-numerator.md) and again $a_p=0$. Frobenius on $E[2]$ is even by splitting in $F$, but has trace zero modulo two; each element of order three has trace one. Thus it is the identity. This kills both primes in the actual cubic quotient. The universal cutoff uses $p\ge41$.

In particular if $C_-/3C_-$ and $C_+(420)/3C_+(420)$ are both zero then **every** non-CM curve good away from this $q$ is surjective at every $p>37$. More generally one may discard every candidate field failing (3); for the positive sign the same trace-zero norm equation with $m=16$ remains effective even though the unit rank is two. If only the positive sign survives and the indicated split primes up through $Y$ generate the real class group modulo three, then $p\le2\sqrt Y$.

The ideal tests and the counts are necessary conditions. They neither assert existence of an exceptional curve for a retained invariant nor bound the varying prime $q$.
