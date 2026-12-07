# R1271. The two Gaussian elliptic units and a nonzero fixed boundary

**已证明。** 对 $C_5$ 和 $C_{34}$ 的两原有序单位，完整旧扭点卷积与行列式投影都落在同一条非零的实二次单位直线上。两有向互易边界的中央项相消。原二阶反圆分系数在无穷多个惰素数处非零仍未证。

[原始笔记](../notes/2026-12-07-a-nonzero-ordered-gaussian-elliptic-unit-boundary-on-the-same-tensor.md)。

Let $K=\mathbf Q(i)$, $\lambda=1+i$, $C_n:y^2=x^3-n^2x$, $A=C_5$, $E=C_{34}$ and $F=K(\sqrt{170})$. The real quadratic character $\chi_{170}$ gives $\eta=\chi_{170}\circ N_{K/\mathbf Q}$. The curves are quadratic twists over $K$ and become CM-linearly isomorphic over $F$. The curve $A$ has analytic rank one and $E$ has rank at least two, with rational points $(-2,48),(-16,120)$. Thus the original opposite signed classes and their central second cup can be formed exactly as in the [signed quadratic cup](../notes/2026-12-07-the-two-original-signed-elliptic-units-and-a-fixed-quadratic-bockstein.md). Here we compute a nonzero ordered tame boundary, its equivariance as both arguments move, and the determinant projection of the corresponding fixed self-tensor.

## The supports in the common additive group

Fix the lattice $\mathbf Z[i]$. Write $\psi_j((a))=a\gamma_j(a)$ at primes prime to the conductor; $\psi_j=\psi_1(\chi_j\circ N)$ for squarefree $j=5,34$. On units at $2$, $\gamma_1$ selects the primary generator modulo $\lambda^3$. Its conductor is exactly $\lambda^3$. The odd twist of $5$ leaves this unchanged. At $2$ the quadratic factor for $34$ is $(2/N a)$: it is trivial on $1+4\mathbf Z_2[i]$, and $a=1+\lambda^3$ has norm $5$ and nontrivial factor. The character $\gamma_1$ is trivial on the latter element. The factor at $17$ is unramified at $2$. At each split prime over $5$ or $17$ the corresponding quadratic twist is primitive of conductor exponent one. Thus take $f_A=5\lambda^3$, $f_E=17\lambda^4$ up to units, and a common modulus $f=340$. The character $\eta$ is primitive of this same ideal: it has the two odd split conductors and the $\lambda^4$ character just computed. In particular the two initial dyadic levels differ.

In $\mathcal R=\mathbf Z[i]/340$ put $b_j=340/f_j$, and let $T(u)$ be the point of $\mathbf C/\mathbf Z[i]$ with lattice coordinate $u/340$. Define
$$
 \mu_A=\sum_{u\in(\mathbf Z[i]/f_A)^\times}\gamma_A(u)[b_Au],\qquad \mu_E=\sum_{v\in(\mathbf Z[i]/f_E)^\times}\gamma_E(v)^{-1}[b_Ev].
$$
These are subgroup-supported embeddings of the true primitive rows, including the smaller dyadic row. In particular $b_Au/340=u/f_A$ retains the actual marked point. For the perfect additive trace pairing on $\mathcal R$ take the Fourier transform of $[-1]_*\mu_A*\mu_E$. The first transform is the primitive Gauss transform at modulus $f_A$ and the second at $f_E$. Each vanishes precisely when its frequency fails to be a unit at that modulus. On their simultaneous unit support, multiplying the frequency by an invertible residue multiplies the product by the inverse of the joint finite character, up to conjugating the frequency according to the trace pairing. The joint character $\gamma_A\gamma_E^{-1}$ equals $\eta$, which is real, quadratic, and invariant by conjugation. The same transform law and support hold for the primitive Gauss transform for $\eta$ modulo $340$. All three transforms at frequency one are nonzero. Fourier inversion therefore gives
$$
 [-1]_*\mu_A*\mu_E=c\mu_\eta,\qquad \mu_\eta=\sum_{u\in\mathcal R^\times}\eta(u)[u].\tag{1}
$$
The nonzero constant $c$ is the product of the transforms of $[-1]_*\mu_A,\mu_E$ at frequency one divided by $\widehat\mu_\eta(1)$.

## The full ordered value

Use Kato's function $\theta_r$ of divisor $r^2[O]-\sum_{s\in C_1[r]}[s]$ and its exact norm equality for isogenies of degree prime to $r$; see [Kato, Proposition 1.3](https://www.numdam.org/article/AST_2004__295__117_0.pdf). Define
$$
 U_j(Z)=\prod_x\theta_{r_j}(Z+T(x))^{\mu_j(x)},\qquad r_A=7,\quad r_E=11.
$$
Coefficient products mean bilinearity on integral coefficient coordinates followed by scalar extension. The divisors are disjoint: every point in the first has nonzero $5$-part and zero $17$-part, also after $7$-translation, and in the second the reverse holds, also after $11$-translation. Thus $U_E(\operatorname{div}U_A)$ is defined; by Weil reciprocity it equals $U_A(\operatorname{div}U_E)$.

Evaluation at the $-T$ part of the first divisor gives $\theta_{11}(Y-T)$. For the other part, the product over $s\in C_1[7]$ of $\theta_{11}(Y-T+s)$ is exactly $\theta_{11}(7(Y-T))$. Thus in multiplicative notation for the tensor of the unit group, (1) gives
$$
 U_E(\operatorname{div} U_A)=\left(\prod_{u\in\mathcal R^\times}\theta_{11}(T(u))^{\eta(u)}\right)^{(49-1)c}.\tag{2}
$$
Here $\eta(7)=\chi_{170}(49)=1$. Both parts of the divisor and every one of the $49$ translates are included.

The inner product is a ray-class unit in the $\eta$-component: $\theta_{11}$ is $\mu_4$-invariant by isomorphism functoriality and CM reciprocity acts by the ray classes. At any finite place every primitive old mark retains a nonzero component of order prime to both the residue characteristic and $11$, so its reduction avoids the horizontal divisor. A constant vertical contribution cancels since $\sum\eta=0$; at $2$ pass to a finite extension giving good reduction. Since $340$ is real, the curve and smoothing are defined over $\mathbf Q$, and $\eta(\bar u)=\eta(u)$, the inner product is fixed by complex conjugation. It belongs to the unit group of $\mathbf Q(\sqrt{170})$ up to torsion.

For a direct non-torsion proof normalize area to one. At $\ell\in\mathbf Z[i]\setminus\{0\}$ the Fourier coefficient of $\log|\theta_r|$ is
$$
 -\frac{r^2(1-\boldsymbol1_{r\mid\ell})}{2\pi N\ell},
$$
by the divisor and $\Delta\log|z|=2\pi\delta_0$. Let $\tau$ be the Gauss sum at frequency one for $\exp(2\pi i\operatorname{Re}(\bar\ell u)/340)$. At $\ell$ this sum is $\tau\eta(\ell)$ extended by zero at nonunits. Hence the logarithm of the inner product in (2) is
$$
 -\frac{4(r^2-1)}{2\pi}\tau L_K(\eta,1),\qquad r=11.\tag{3}
$$
There are four generators per ideal, and the $r$-divisible frequencies contribute $\eta(r)/r^2=1/r^2$. To justify convergence insert $\exp(-tN\ell)$. The smoothed function converges at the regular marks. The theta series of the nontrivial primitive $\eta$ decays exponentially at zero after Poisson summation, yielding its $L$-value by Mellin integration. Both factors of $L_K(\eta,1)=L(\chi_{170},1)L(\chi_{-170},1)$ are nonzero. Thus (2) is a nonzero algebraic multiple, in the tensor of the unit group, of $\varepsilon=13+\sqrt{170}$ of norm $-1$.

For independent coprime Gaussian lifts $\alpha,\beta$ prime to $7,11$ with both $1\bmod340$, one has
$$
 ([\beta]^*U_E)(\operatorname{div}[\alpha]^*U_A)=U_E(\operatorname{div}U_A).\tag{4}
$$
The map $[\beta]$ permutes the $\alpha$-kernel. Taking the full fibre product uses the $[\alpha]$-norm of each $\theta_{11}$ and the unchanged finite marks; the translates of order seven are permuted by $\beta$. Arbitrary two unit residues modulo $p^m$ have such lifts by CRT, choosing the second additionally prime to the first. Therefore the bare boundary is constant across the two moving residues. Averaging this constant alone cannot implement the two nontrivial moving idempotents of the signed cup.

## A Beilinson–Flach class for the actual self-tensor

Choose a quartic Dirichlet character $\nu$ with $\nu^2=\chi_{170}$, using a character modulo $16$ with $5\mapsto i$ and quartic roots of the Legendre characters at $5,17$. For $f=f_A\otimes\nu$ the tensor $f\otimes f$ has the Galois representation of $f_A\otimes f_E$, and the nebentype is $\chi_{170}$. The symmetric square is the induction of $\psi_1^2\eta$ plus $\chi_{\rm cyc}\chi_{-170}$. The induced constituent is ramified at both primes over $5,17$. At $2$, the finite part of $\psi_1^2$ takes $-1$ on $i$ whereas the norm pullback takes $1$ on $i$. The Dirichlet constituent is ramified at all three bad primes. For $f$ itself the two local characters at each split prime are ramified of order four, and at $2$ the finite action on $i$ is nontrivial. Thus $a_\ell(f)=0$ at $2,5,17$, and the primitive and imprimitive symmetric-square Euler factors there are all one. The extra product over $\ell\mid N,\ell\nmid N_{\chi_{170}}$ in [Arlandini–Loeffler, Theorem 9.1.1](https://arxiv.org/pdf/2103.16380) is empty. The imprimitive value $L^{\rm imp}(\operatorname{Sym}^2 f,1)$ is nonzero: the functional equation sends the induced Hecke value to $s=2$, on the nonvanishing line $\operatorname{Re}(s)=1$ in unitary normalization, and the other factor is $L(\chi_{-170},0)\ne0$.

Apply that theorem at the auxiliary prime $41$, split in $K$ with $\chi_{170}(41)=(6/41)=-1$. Take its ordinary stabilization. Its roots are distinct; their product divided by $41$ is $-1$, and the square of either root divided by $41$ cannot be $1$ since the split Gaussian Frobenius has non-real square. The other two factors of $E(f,f,1)$ are nonzero by complex absolute values. The theorem with $k=j=0$ thus identifies the determinant-projected motivic Beilinson–Flach class $b_{f,0}$ with a nonzero multiple over the coefficient field of the $\chi_{170}$ circular unit, hence of $\varepsilon$. This equality of fixed motivic units has every étale realization. At the actual inert $p$, $\beta_p=-\alpha_p$; the last two factors of $E(f,f,1)$ give $(1-\chi_{170}(p))(1+\chi_{170}(p))=0$. The unregularized diagonal Rankin value at that prime vanishes.

Thus (2) and $b_{f,0}$ identify the same nonzero fixed quadratic unit line for the two original tame rows and the exact tensor. Its cyclotomic Bockstein is nonzero for $(170/p)=1$ and its anticyclotomic Bockstein is nonzero for $(170/p)=-1$. The equality or nonzero comparison of the full native second coefficient with either Bockstein, including the independently moving $p$-angles omitted by (4), remains unproved.

## The moving boundary and the central Weil commutator

Put $H(W)=\prod_{u\in\mathcal R^\times}\theta_{11}(W+T(u))^{\eta(u)}$. For independent lifts as in (4), take the divisor of $Z\mapsto U_A([\alpha]Z+P)$ and evaluate $Z\mapsto U_E([\beta]Z+Q)$ on it. The complete result is
$$
 \left(H(W)^{49}/H([7]W)\right)^c,\qquad W=[\alpha]Q-[\beta]P.\tag{5}
$$
Indeed on a fibre $[\alpha]Z=-T-P+s$, multiplication by $\beta$ permutes the $\alpha$-kernel. Its norm sends the second theta factor to $\theta_{11}(-[\beta]T+[\beta]s+[\alpha]Y+W)$. The congruences fix $T,Y$ and the smoothing sum permutes all $[\beta]s$ with $s\in C_1[7]$. Equation (1) and the exact $7$-norm prove (5). It recovers (4) only at $W=0$.

For disjoint divisors of functions $F,G$ on a proper smooth curve define the oriented sum $B_{F,G}(h)=\sum_x\operatorname{ord}_x(F)\operatorname{Cor}\{h(x),G(x)\}$, assuming disjoint supports also for $h$ (or choosing an admissible translate). The reciprocity law on $\{h,F,G\}$ is
$$
 \sum_x\operatorname{ord}_x(h)\operatorname{Cor}\{F(x),G(x)\}= B_{F,G}(h)-B_{G,F}(h).
$$
Choose the two ratios of translated Miller functions defining a Weil commutator, so $h_1/h_2=e_N(P',Q')$ with the chosen Weil orientation. Then the change in the first oriented sum is exactly $\{e_N(P',Q'),G(\operatorname{div}F)\}$. The change on the other side is $\{e_N(P',Q'),F(\operatorname{div}G)\}$, the very same class by Weil reciprocity. The fixed unit from (2) thus occurs on each side in the central term but cancels in their difference, including after extension of the coefficient ring. A horizontal comparison must keep the moving argument in (5) or another term of the actual transgression.

## Arithmetic of the two fixed curves

Take $C_d:y^2=x^3-d^2x$. At $d=5$ the discriminant of the displayed minimal model is $2^6 5^6$. At $2$ translate $x$ by $1$, giving $a_2=3$, $a_4=-22$, $a_6=-24$ and $b_8=-772$ with $v_2(b_8)=2$. Tate's algorithm gives type III and Ogg's formula gives $f_2=5$. At $5$ the cubic in the $I_0^*$ step is $T^3-T$, separable, hence $f_5=2$. Thus $N=800$. The rational point $(25/4,75/8)$ is nontorsion by Nagell–Lutz. At $2,5$ the local factors are one. The CM Hecke coefficients $a_n$ vanish for $5\mid n$, and also for $n\not\equiv1\bmod4$: any inert prime occurs to even exponent in a contributing norm. The Euler bounds give $|a_n|\le d(n)\sqrt n\le2n$.

Write $c=2\pi/\sqrt{800}\in(1/5,1/4)$ and $S=\sum a_n e^{-cn}/n$. The elementary exponential bounds $e^{0.8}>2$, $e^{1.8}>6$ follow by their first three and seven Taylor terms, respectively. The $n=5$ term is zero, so
$$
 S>\tfrac34-\frac{2e^{-9c}}{1-e^{-4c}}>\tfrac1{12}.
$$
For positive sign the weight-two Mellin functional equation gives $L(C_5,1)=2S>0$, contradicting the rank-zero theorem and the displayed nontorsion point. Thus the sign is negative and $L'(C_5,1)=2\sum (a_n/n)E_1(cn)$, with $E_1(v)=\int_v^\infty e^{-x}\,dx/x$. Integrating $1-x$ on $(c,1)$ gives $2E_1(c)>2(\log4-3/4)>7/6$; the last inequality follows from $\log2>2/3$ by the positive atanh series. The rest has absolute value less than $4e^{-9c}/(9c(1-e^{-4c}))<20/27$. Hence $L'(C_5,1)>23/54$ and the analytic rank is one.

For $C_{34}$, write the three entries of the full rational $2$-descent map in the order $(x,x-34,x+34)$ in $\mathbf Q^\times/\mathbf Q^{\times2}$, using the usual limiting values at the two-torsion. The entries for $P=(-2,48)$, $Q=(-16,120)$, $T_0=(0,0)$ and $T_{34}=(34,0)$ are respectively
$$
 (-2,-1,2),\quad(-1,-2,2),\quad(-1,-34,34),\quad(34,2,17).
$$
In any relation modulo squares, the $17$-valuations of the first two coordinates remove $T_{34}$ and $T_0$ in that order, then the $2$-valuations of the first two remove $P$ and $Q$. The first two points therefore provide rank at least two.

## Sources

Kazuya Kato, *p-adic Hodge theory and values of zeta functions of modular forms* (2004), Proposition 1.3, supplies the norm-normalized theta function. Alessandro Arlandini and David Loeffler, *On the factorisation of the $p$-adic Rankin-Selberg $L$-function in the supersingular case* (2021, revised 2026), Theorem 9.1.1, supplies the determinant projection. The arithmetic appendix uses the weight-two Mellin functional equation and the Gross–Zagier–Kolyvagin rank-zero theorem.
