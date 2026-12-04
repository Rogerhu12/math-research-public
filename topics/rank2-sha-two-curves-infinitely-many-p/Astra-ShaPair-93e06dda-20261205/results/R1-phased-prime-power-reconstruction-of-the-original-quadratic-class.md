# R1 — The original quadratic Mazur–Tate class from phased or absolute twisted values

**Proved intermediate result.** Fix either $d=137,219$, a sufficiently large good ordinary $p$, and a good auxiliary $q\equiv3\bmod4$ with $p^j\Vert(q-1)$, $j\ge1$. The original class $b=b_{d,q,p}$ of #52 R37 belongs to $\mathbf Z/p^j$. The values of the original Mazur–Tate element at one primitive character for each of **any** $m$ distinct orders $p^k$, $1\le k\le j$, determine $b\bmod p^m$. The construction below includes its phase and specified generator. Without the phases, the separate squared absolute central values at all $j$ orders determine $b\bmod p^{\lceil j/2\rceil}$ up to sign. They also give a scalar test for $v_p(b)<j/2$. The precision bounds for both kinds of input are sharp among integral symmetric group-ring elements of augmentation zero. No nonvanishing of a reconstructed value as $p$ varies is asserted here.

The symmetric integral division itself is the previously proved #52 R31 supplement. The new content here is reconstruction at arbitrary prime-power depth from any set of primitive orders, its exact precision loss, and the sharp squared-value ambiguity.

## The integral coordinate and interpolation fields

Let $P=C_{p^j}=\langle g\rangle$ be the same quotient and generator as for $b$, put $Z=g+g^{-1}$, and let $\#$ act by inversion. We work over $O=\mathbf Z_{(p)}$, or after completion over $\mathbf Z_p$. Put $N_d=\operatorname{cond}(E_d)$. In the convention of [the original integral symmetric division](../../Astra-ShaPair-94578025-20261204/results/R31-supplement-real-integral-division-and-one-real-order-p-value.md), $\Theta^\#=[N_d]\Theta$ and $\operatorname{aug}\Theta=0$. Let $\delta^2=[N_d]$, where the square root is unique in $P$. Then $S=\delta\Theta$ satisfies $S^\#=\delta^{-1}[N_d]\Theta=S$.

For each $k$ take $\zeta_k$ primitive of order $p^k$, $w_k=\zeta_k+\zeta_k^{-1}$, $e_k=\varphi(p^k)/2$, and write $P_k(X)$ for the real cyclotomic minimal polynomial of $w_k$. The elementary factorization
$$
 \Phi_{p^k}(x)=x^{e_k}P_k(x+x^{-1})
$$
follows by pairing the inverse primitive roots. It gives $P_k\in\mathbf Z[X]$ monic of degree $e_k$, and $P_k(2)=p$. Irreducibility follows because $[\mathbf Q(\zeta_k):\mathbf Q(w_k)]=2$. Over $\mathbf Q_p$ the full cyclotomic polynomial stays irreducible by Eisenstein after translation by 1, and inversion fixes the real subfield of index two, so $P_k$ also remains irreducible there.

For $n=p^j$,
$$
 O[P]^\#\ \simeq\ O[X]\Big/\Big((X-2)\prod_{k=1}^j P_k(X)\Big),
 \qquad X\longmapsto Z. \tag{1}
$$
The elements $1,g^a+g^{-a}$, $1\le a\le(n-1)/2$, are an $O$-basis of the invariants. For $a\ge1$ the latter are monic polynomials of degree $a$ in $Z$ by recurrence. The claimed monic relation holds on every characteristic-zero character, including the trivial one, hence in $O[P]$ by character separation and torsion freeness. Its degree $1+\sum_k e_k=(n+1)/2$ equals the rank of the displayed basis, proving (1).

The canonical representative of $S$ in (1) has value zero at $X=2$. Write it as $(X-2)H(X)$ with $H\in O[X]$. Other symmetric quotients differ by a multiple of $\prod P_k$, even after projection to (1), so $H(2)\bmod p^j$ is independent. In $O[P]$, $Z-2=(g-1)^2/g$. The units $g^{-1}$ and $\delta^{-1}$ have augmentation one. Consequently in $I^2/I^3$ the coefficient of $(g-1)^2$ in $\Theta=\delta^{-1}(Z-2)H(Z)$ is precisely
$$
 b=H(2)\pmod {p^j}. \tag{2}
$$
The identification $I^2/I^3=(\mathbf Z/p^j)(g-1)^2$ is the one proved in [#52 R37](../../Astra-ShaPair-94578025-20261204/results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md). [#52 R39](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md) identifies the corresponding conjugation component of the original $X_0(32)$ absolute cycle modulo $p^j$ with this $b$ times its stated unit. The interpolation uses the original curve, period and entire depth.

## Any set of primitive orders and the cost of recovering its next digit

Set $\chi_k(g)=\zeta_k$. Use $\chi_k$ as its even Dirichlet character of conductor $q$. For a nonempty $J\subset\{1,\ldots,j\}$ set $P_J=\prod_{k\in J}P_k$, $m=|J|$. At each selected primitive order, [#52 R31](../../Astra-ShaPair-94578025-20261204/results/R31-the-original-cyclotomic-robert-projection-and-mazur-tate.md) gives the algebraic value
$$
 h_k=\frac{\chi_k(\delta)\tau_q(\chi_k)L(E_d\otimes\bar\chi_k,1)}
              {\Omega_d^+(w_k-2)}
      =H(w_k)\ \in O[w_k]. \tag{3}
$$
The actual group-ring equality proves the divisibility and reality in (3). A change of chosen primitive character at the same order conjugates $w_k,h_k$ together. The conductor-$q$ Gauss sum has the additive orientation of #52 R31. Both $w_k$ and $h_k$ use the same generator throughout.

There is a unique polynomial $H_J$ of degree $<\deg P_J$ over the fraction field with $H_J(w_k)=h_k$ for all $k\in J$. Indeed the $P_k$ are distinct irreducible factors over that field. This interpolant is integral: divide the known-to-exist integral $H$ by the monic $P_J$; its remainder gives precisely that interpolant. Since $P_J(2)=p^m$, 
$$
 b=H_J(2)\pmod {p^m}. \tag{4}
$$
For $m<j$ the modulus cannot be increased using only those prescribed evaluations and the symmetry and augmentation conditions. The two polynomials $H$ and $H+P_J$ give identical evaluations on $J$ and augmentation values differing by $p^m$. Multiplying both by $Z-2$ gives integral symmetric elements of zero augmentation at the original level. This sharpness statement makes no assertion that both elements are realized by elliptic curves.

There is also an integral one-step rule. For $\ell\notin J$, let $U$ be the unique polynomial of degree $<e_\ell$ with
$$
 U(w_\ell)=\frac{h_\ell-H_J(w_\ell)}{P_J(w_\ell)} .
$$
The quotient $(H-H_J)/P_J$ is integral and its remainder modulo $P_\ell$ is $U$. Thus $U$ is integral, $H_{J\cup\{\ell\}}=H_J+P_JU$, and
$$
 H_{J\cup\{\ell\}}(2)=H_J(2)+p^m U(2),\qquad
 U(2)\bmod p=U(w_\ell)\bmod(w_\ell-2). \tag{5}
$$
Indeed $w_\ell-2=(\zeta_\ell-1)^2/\zeta_\ell$ is a uniformizer of the real completion, with residue field $\mathbf F_p$. In its normalized valuation the loss in the quotient in (5) is exactly $\sum_{k\in J}e_{\min(k,\ell)}$. For $k<\ell$, the full cyclotomic valuation of $\Phi_{p^k}(\zeta_\ell)$ is $p^k-p^{k-1}$ by the quotient $(x^{p^k}-1)/(x^{p^{k-1}}-1)$. For $k>\ell$ this cyclotomic value is $p$. In each case $P_k(w_\ell)$ differs from it by a unit and division by two converts the full normalized valuation to the real one. For $J=\{1,\ldots,\ell-1\}$ the loss is $(p^{\ell-1}-1)/2$. Formula (5) applies as well with $J$ empty and $H_\varnothing=0$.

## Absolute values, the exact loss of sign, and the usual primary group

As $S(\chi_k)$ is real for the actual complex embedding and $\chi_k(\delta)$ has absolute value one, (3) gives
$$
 h_k^2=\frac{q\,|L(E_d\otimes\bar\chi_k,1)|^2}
                   {(\Omega_d^+)^2(w_k-2)^2}.
$$
Here $|\tau_q(\chi_k)|^2=q$ because $\chi_k$ is primitive. Each separate absolute square is used as an **algebraic number in its marked real cyclotomic field**, not only through its rational norm. Interpolating these squares on $J$ yields the remainder of $H^2$ modulo $P_J$. If its value $B_J$ at 2 is nonzero modulo $p^m$, then $2v_p(b)=v_p(B_J)<m$. By R37 the original $\Sha(E_d/\mathbf Q)[p^\infty]$ is finite and
$$
 v_p(\#\Sha(E_d/\mathbf Q)[p^\infty])\le \tfrac12 v_p(B_J).
$$

If another integral polynomial $H'$ has identical squares on these fields, each $k$ has a single sign with $H'(w_k)=\pm H(w_k)$; either sign may be assigned at a zero. Partition $J=J_+\sqcup J_-$ accordingly. Products $P_{J_+}$ and $P_{J_-}$ divide $H'-H$ and $H'+H$, respectively, integrally by monic division. One of the corresponding congruences at $2$ has modulus at least $p^{\lceil m/2\rceil}$. Hence the absolute data determine $H(2)\bmod p^{\lceil m/2\rceil}$ up to an overall sign in this ring.

Already for the full data this last uniform precision is sharp for $j\ge2$. Partition all levels into two nonempty sets $J_1,J_2$ with $a=|J_1|=\lfloor j/2\rfloor$, $b'=|J_2|=\lceil j/2\rceil$. Put $A=p^{b'-a}P_{J_1}$, $B=P_{J_2}$. The two integral symmetric elements $(Z-2)(A(Z)+B(Z))$ and $(Z-2)(A(Z)-B(Z))$ both have augmentation zero. At $w_k$ exactly one of $A,B$ vanishes, and the other is nonzero. Hence both elements are nonzero with *equal squares at each individual nontrivial character*. Their quadratic classes are $2p^{b'}$ and $0$ modulo $p^j$. For $j\ge2$ the former is nonzero since $b'<j$ and $p$ is odd. This includes nonzero characteristic-zero central-coordinate models with identical absolute data at all primitive orders. These are examples in the integral group ring; they do not establish any such coincidence between the given elliptic curves. In the actual curves a bound on the explicitly reconstructed $B_J$, or on the true phased digit in (5), at primes outside each fixed finite set remains unproved.

