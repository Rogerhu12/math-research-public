# The two-isogeny difference of the original positive theta section

**已证明（R55 补充）。** On either original R54 elliptic curve $A$ take the actual fixed positive theta section $s=\Psi$ of the rigidified line $L=\mathcal O_A(m[O])$ and its R56 additive measure $\nu_p$. Fix one auxiliary split Gaussian prime $\beta$ of norm $q$, away from the fixed levels, and define
$$
 s^\flat(Z)=s(\beta Z)-s(\bar\beta Z).
$$
This is one nonzero algebraic section of the single line $L^{\otimes q}$. At all sufficiently large ordinary full-ray $p\ne q$, its actual measure $\nu^\flat$ has zero central unit logarithmic moment. Nevertheless every nonzero residue cylinder has nonzero algebraic mass, every finite logarithmic test with R56's positive integer representatives is nonzero, and on a fixed positive-density set of such primes every nonzero cylinder at every depth has unit mass. This conclusion concerns the displayed new section obtained from $s$; $s^\flat$ is not the original signed test.

**Section and calculus.** The two actual rigidified identifications $[\beta]^*L,[\bar\beta]^*L\simeq L^{\otimes q}$ have the same reduced theta factor: $j_{\gamma\lambda}(\gamma Z)=j_\lambda(Z)^q$ for $\gamma=\beta,\bar\beta$. They are algebraic and induce 1 on the origin fibers by the sigma-function calculation in R56 and its integral supplement. Thus the difference is an algebraic section in that exact rigidification, of positive degree $mq$. It vanishes at $O$. In the fixed logarithmic Taylor expansion of $s$, its coefficient in degree $r$ is multiplied by $\beta^r-\bar\beta^r$. Some $r>0$ has a nonzero original coefficient by R54 and $s(0)=0$. The quotient $\beta/\bar\beta$ is not a root of unity because its valuations at the two distinct primes over $q$ are opposite and nonzero. Hence $s^\flat\ne0$.

At a full-ray ordinary $p\ne q$, use the same original Igusa identification and $p$-adic differential embedding as in R54. Both Gaussian multipliers are $p$-units. Substituting the two actual endomorphisms in the additive Amice transform gives in that chart
$$
 \nu^\flat=[\beta]_*\nu-[\bar\beta]_*\nu .
$$
This is a bounded measure and is the precise measure of the displayed theta presentation. At the center $s^\flat(0)=0$. Its total mass on units is zero since both pushforwards preserve that set. Moreover $\nu(\mathbf Z_p^\times)=0$ by R56(2). The Iwasawa logarithm is additive on products of units, giving
$$
       \int_{\mathbf Z_p^\times}\log_p y\,d\nu^\flat(y)
        =(\log_p\beta-\log_p\bar\beta)\,
                               \nu(\mathbf Z_p^\times)=0 .
$$
With $r_n=(\pi/\bar\pi)^n$, both pushforwards commute with $[r_n]_*$ and preserve the restriction to $p^n\mathbf Z_p$. Consequently the same true Euler identity holds:
$\nu^\flat|_{p^n\mathbf Z_p}=\bar\pi^{-n}[r_n]_*\nu^\flat$.

**All genuine cylinders.** Apply the proof of R56(7)–(9) with $L'=L^{\otimes q}$, degree $mq$, and omit $p\mid mq$. The two reduced pullbacks along $\pi^n,\bar\pi^n$ again agree in $(L')^{\otimes p^n}$. The connected-character projector of $[\bar\pi^n]^*s^\flat$ at the origin is exactly $\nu^\flat(a+p^n\mathbf Z_p)$ by its Amice transform. The zero projector equals $\bar\pi^{-n}[\pi^n]^*s^\flat$ on the entire elliptic curve by the Euler identity just proved. The theta commutator now uses the Weil pairing raised to $mq$, which is perfect on the two complementary Gaussian cyclic factors since $p\nmid mq$. The unique label $h_a^\flat\in A[\bar\pi^n]$ for this pairing need not be the original $h_a$; it has order $p^n/\gcd(a,p^n)$. Thus the exact formula is
$$
 \nu^\flat(a+p^n\mathbf Z_p)
       =\bar\pi^{-n}\big(T_{h_a^\flat}[\pi^n]^*s^\flat\big)(O)
$$
with the descent linearization on the new line. In particular the mass is algebraic and vanishes precisely when $[\pi^n]h_a^\flat$ belongs to the **fixed new** zero divisor $D_{s^\flat}$. Exclude the finitely many rational primes dividing the orders of its nonzero torsion points. All nonzero residue cylinders are then nonzero at every level. With the least positive representatives, the same Baker–Brumer argument as in R56 applies verbatim: a prime between $p^n/2$ and $p^n$ occurs exactly once with a nonzero algebraic coefficient, while the logs of the distinct positive rational primes other than $p$ are linearly independent over the algebraic numbers.

Finally enlarge one fixed Galois field to contain the support of $D_{s^\flat}$, the algebraic models and rigidifications, $A[2]$, and the original full ray (for both rows if desired). At a good prime splitting completely there, $\#A(\mathbf F_p)$ is even, lies strictly between zero and $2p$, and cannot be divisible by $p$. Every nonzero étale node $[\pi^n]h_a^\flat$ retains its $p$-power order on reduction, so avoids the reduction of the new divisor. The two integral rigidifications and the descent translations are integral fiber isomorphisms by the same origin-frame computation as in the R56 integral supplement. Therefore the exact masses above are units, with all $n$ and $a\ne0\bmod p^n$ simultaneous. Chebotarev gives this fixed set positive density. The zero central logarithmic moment persists on it.
