# The marked Weil unit paired with the two original Robert angles at every supersingular depth

Let $p>3$ be a sufficiently large good prime inert in $K=\mathbf Q(i)$, put $L=K_p$, $W=\mathcal O_L$, and let $m=p^a$ with $a\ge1$. At primes also inert in $k=\mathbf Q(\sqrt{-30003})$, R57.63 and the marked second-kind differential construction of R57.70 give the supersingular-point interpretation below. Let $E_0:y^2=x^3-x$. For an original signed quotient $Q:J[m]\twoheadrightarrow E_0[m]$, retain the actual corrected divisor $D$ and the old projectors. Write $P\in\widehat E_0(pW)$ for a local point representing $Q_*\kappa_m(D)$. The usual finite condition supplies a point of $E_0(L)$ modulo $m$, and the reduction group has order $(p+1)^2$ prime to $p$, giving the formal representative. All formulas are independent of its choice modulo $m\widehat E_0(pW)$.

For $d=137,219$ let $E_d:y^2=x^3-d^2x$, take either root $r_d=\sqrt d\in W^\times$, and let $\iota_d:E_0\to E_d$ be $(x,y)\mapsto(dx,dr_d y)$. Both curves have good reduction and $\iota_d$ is an isomorphism over $L$. Its pullback on the specified Néron differentials is $r_d^{-1}$. Transport $P$, the polarized Weil dual and its torsion labels by this same isomorphism. We use $P_d=\iota_d P$, the logarithm $\log_d$ integrating $\omega_d=dx/(2y)$ at the origin, and set $z_d=\log_d(P_d)/p\bmod mW$. This scalar is $r_d^{-1}\log_0(P)/p$. If the original class is specified instead as a class on its native rational twist $E_d$, take its own formal representative directly. For a primitive $t\in E_d[m]$ let $w_t(D)$ be the true Tate–Lichtenbaum Kummer value over $L_a=L(E_d[m])$. Thus the character defined by $w_t(D)$ sends $\gamma$ to $e_m(t,\gamma X-X)$ for $[m]X=P_d$. The Weil pairing has its dual argument first. The local symbol $(w,u)_m$ is $\mathrm{Art}(u)(\sqrt[m]{w})/\sqrt[m]{w}$, with a uniformizer mapping to arithmetic Frobenius.

## The actual norm-coherent units

Let $s,\ell$ be distinct original good inert auxiliary primes with $m\mid(s+1,\ell+1)$, neither dividing the old modulus. Take precisely the normalized positive function $g=g_{d,F}$ on its native curve from R57.12. It satisfies $g(O)=1$ and has the signed full-old divisor indexed by $\epsilon_d(t)=1$. That divisor is defined over $K$. For a Gaussian ideal $(b)$ prime to $F$ the action on old torsion is by $\psi_d((b))=\epsilon_d(b)b$, and $\epsilon_d(\epsilon_d(b)b)=1$ since $\epsilon_d(u)=u^{-1}$ on Gaussian units. This permutes the kernel indexing the divisor. Normalization at $O$ then descends $g$. Inverting the argument interchanges its zeros and poles, whence $g(-Z)=1/g(Z)$.

Write $P_x=\Omega_d x/s$, $Q_y=\Omega_d y/\ell$ for the actual R57.12 grids, with $x,y$ running over the two full unit groups. Choose integer lifts $j_s(x),j_\ell(y)$ of the two projective angles modulo $m$, using a fixed lift for each value separately. Set
$$
 G(Z)=\prod_{x,y}g(Z+P_x+Q_y)^{j_s(x)j_\ell(y)},\qquad
 H=\frac{d\log G}{\omega_d}.
$$
Each reduction of the old polar and zero support is disjoint from every such sum at $p$, by the pairwise prime-to-$p$ torsion orders. At a finite extension that realizes the torsion, an old rational function can have a vertical constant; its normalization and the disjoint identity section make it a unit there. Hence $G$ is a unit germ on the entire formal residue disk. Reflection of both labels fixes their angles, giving $G(-Z)=1/G(Z)$ and, by direct pairwise cancellation, $G(O)=1$. The field of the grids at $p$ is unramified. Its arithmetic residue Frobenius over $L$ acts on each torsion grid by the scalar $-p$, since the $p^2$-Frobenius of $E_d$ equals $[-p]$. Every projective angle kills rational scalars. The whole product is thus defined over $L$, regardless of the local degree needed for the individual grid markings.

The same scalar preserves each of the original signed old supports, as $\psi_d((p))=-p$ and $\epsilon_d(-p)=1$. Therefore $\prod_{V\in E_d[p]}g(Z+V)$ and $g([-p]Z)$ have identical divisors. Their common value at $O$ is $1$, by pairing $V$ with $-V$. Applying this equality in each translated factor and permuting both grids by $-p$ gives an identity of rational functions
$$
       \prod_{V\in E_d[p]}G(Z+V)=G([-p]Z).                           \tag{1}
$$
The connected formal group at $p$ is the absolute Lubin–Tate group over $W$ for the parameter $\varpi=-p$. Indeed $[-p]$ is $p^2$-Frobenius in the special fiber and has tangent $-p$. Fix a primitive sequence $\eta_n\in E_d[p^n]$ with $[\varpi]\eta_{n+1}=\eta_n$. With $L_n=L(E_d[p^n])$, (1) gives actual norm-compatible units $u_n=G(\eta_n)\in\mathcal O_{L_n}^\times$. For $n\ge1$ the next-layer conjugates are all lifts of $\eta_n$. At the bottom $\operatorname{N}_{L_1/L}u_1=G(O)/G(O)=1$. The formal germ of $G$ itself is their Coleman series. Changing a lift of an angle changes $G$ by an $m$-th power, and changes $H(O)$ by a multiple of $mW$.

## Exact finite-depth symbols

With the conventions above, for every such pair and all $a\ge1$ one has
$$
 \boxed{\quad
     (w_t(D),G(\eta_a))_m
         =e_m\left(t,\left[(-1)^a(p+1)z_d H(O)\right]\eta_a\right).
       \quad}                                                       \tag{2}
$$
In particular this uses the original mixed coefficient, including its nontrivial old factors. In the R57.12 normalization, with $e_d=\prod_{\mathfrak l\mid F/f_d}(1-\psi_d(\mathfrak l)/\mathrm N\mathfrak l)$, one has
$$
                H(O)=2Fs\ell\,e_d\,\epsilon_m\mathscr H_d
                           \pmod {mW}.                               \tag{3}
$$
Here $\epsilon_m\mathscr H_d$ is the ground mixed coefficient for the native curve. Formula (3) follows by taking the coefficient of the product of the two augmentation variables in R57.12 (5). The terms from differentiating the extra Euler factors vanish because the two original faces are identically zero. The fixed Gaussian generator $F$ and both physical angle orientations are retained.

To prove (2), use the reciprocity theorem of Wiles for an absolute Lubin–Tate group. Applied to an actual norm-compatible unit with Coleman series $G$, the displacement of a $[\varpi^a]$-division point of $P_d$ under $\mathrm{Art}_{L_a}(G(\eta_a))$ is
$$
  \left[\varpi^{-a}\operatorname{Tr}_{L_a/L}
      \left(\log_d(P_d)\,H(\eta_a)\right)\right]\eta_a.
$$
For example, de Shalit, *Iwasawa Theory of Elliptic Curves with Complex Multiplication*, I.4.1 (2)–(3) and I.4.2 (4)–(5), pp. 28–30, gives the Artin displacement with this trace and invariant differential. Using $\omega_d$ in both the logarithm and the derivation makes their normalization reciprocal. The hypothesis that the unit lies in the norm-compatible system follows from (1); $P_d\in\widehat E_d(pW)$ is in the requisite formal domain.

Differentiating (1) by the invariant derivation gives $\sum_{V\in E_d[p]}H(Z+V)=\varpi H([\varpi]Z)$. Iterating at $O$ gives $\sum_{V\in E_d[p^n]}H(V)=\varpi^nH(O)$. The local Galois orbit of $\eta_a$ is the full primitive shell, so subtraction of the preceding shell yields
$$
  \varpi^{-a}\operatorname{Tr}_{L_a/L} H(\eta_a)
        =(1-\varpi^{-1})H(O).
$$
The coefficient is integral after multiplication by $\log_d(P_d)\in pW$, giving exactly $(p+1)z_dH(O)$ modulo $m$. Multiplication of the $[\varpi^a]$-division point by $(-1)^a$ converts it into an $[m]$-division point. Evaluation by $e_m(t,\cdot)$ now proves (2). The argument uses the complete unit at the finite level; it does not divide the local Hilbert value by a ramification index.

Changing the whole primitive sequence to $[\beta]\eta_n$, for $\beta\in W^\times$, applies (2) with that sequence. The largest order attained by these actual symbols is
$$
 p^{\,a-\min\{a,v_p(z_d)+v_p(H(O))\}}.                               \tag{4}
$$
Indeed $E_d[m]$ is a free line over $W/m$. The $W^\times$-orbit of $\eta_a$ is the complete set of primitive vectors, and $e_m(t,\cdot)$ is a primitive $\mathbf Z/m$ functional on its underlying rank-two module. It takes a value of maximal order on the corresponding principal submodule. If either scalar is zero modulo $m$, set the minimum in (4) to $a$.

The same calculation applies on the native fixed donor model of R57.9–10 and R57.24 when its mixed angular coefficient is a unit on the chosen packet. Its local identification with $E_0$ over $L$ includes the same square-root differential factor. In that case (4) is precisely the order of the original local marked class $Q_*\kappa_m(D)$, at every depth on an actual donor packet. Taking the original $g_{d,F}$ without new angular factors instead gives $H(O)=0$ as an algebraic number, by R57.12 (4) and $L(E_d,1)=0$. Its complete norm-coherent sequence pairs trivially with every $P_d\in\widehat E_d(pW)$ at all depths. The shifted dyadic Pell values are covered by the first-digit calculation below; no Coleman norm relation for an individually shifted mark is needed.

## Bottom digit by a direct norm-residue calculation

For $a=1$, take the tangent-one Lubin–Tate coordinate for which $[-p](X)=-pX+X^{p^2}$, write $\pi=\eta_1$ in that coordinate, put $\delta=\zeta_p-1$ and $\kappa=W/pW$. Then $\pi^{p^2-1}=p$ and $v_{L_1}(\delta)=p+1$ with $v_{L_1}(\pi)=1$. Write $\lambda_t\in\kappa^\times$ for the original Weil character in this parameter, so that $e_p(t,[\beta]\eta_1)=\zeta_p^{\operatorname{Tr}_{\kappa/\mathbf F_p}(\lambda_t\beta)}$. R57.70 gives $w_t(D)=[1+A\delta^p/\pi]$ with $A\bmod\pi=-\lambda_t\bar z_d$. For every $B\in\mathcal O_{L_1}$ one has
$$
 \left(1+A\delta^p/\pi,1+B\pi\right)_p
       =\zeta_p^{\operatorname{Tr}_{\kappa/\mathbf F_p}(\bar A\bar B)}. \tag{5}
$$
For a proof take $x=A\delta^p/\pi,\ y=B\pi$ and $c=xy/((1+x)(1+y))$. The Steinberg relation for $-x/(1+y)$ and $1+x/(1+y)=(1+x)(1-c)$ gives $\{1+x,1+y\}=\{1-c,-x/(1+y)\}$. The norm-residue symbol respects bilinearity, alternation and the Steinberg relation. Write $1-c=1+\delta^p r$, with $\bar r=-\bar A\bar B$. The monic polynomial $((1+\delta Y)^p-1)/\delta^p-r$ reduces to $Y^p-Y-\bar r$. Its derivative at every residue root is a unit. Consequently the $p$-th root of $1-c$ is unramified, and arithmetic Frobenius multiplies it by $\zeta_p^{\operatorname{Tr}(\bar r)}$. For $A$ a unit the valuation of $-x/(1+y)$ equals $p(p+1)-1\equiv-1\bmod p$. This proves (5); for nonunit nonzero $A$ the unramified character is trivial, and $A=0$ is immediate. Evaluation at $G([\beta]\eta_1)$ has $\bar B=\beta H(O)$, agreeing with the sign and both normalizations in (2).

For a single fixed good old mark $B_0$ disjoint from the support, the same first-digit calculation pairs $w_t(D)$ with $g(B_0+[\beta]\eta_1)/g(B_0)$ using $\beta (D_d\log g)(B_0)$ in place of $\bar B$ when the mark and function are defined over $L$. If a finite unramified extension is used, its residue trace must be kept. At the two native dyadic marks of R57.38 the derivative is exactly zero: $g_d(Z)^2=c F_d(Z+P_2)^{-\chi_d(2)}$, while $F_d$ is invariant under Gaussian units. Both $O$ and $2P_2=C_0$ are fixed by $i$, forcing $d\log F_d$ to vanish there. The corresponding quotients belong to the second principal-unit group, which (5) annihilates. Although their unshifted native cross-ratio is a known nontrivial Pell unit, it supplies no bottom contribution to this marked Hilbert pairing.

The same Pell-mark exclusion holds at every depth. Put $G_\pm(Z)=g(Z\pm P_2)$, without dividing by $g(\pm P_2)$. These are unit germs over $L$. Since $p\equiv3\pmod4$, multiplication by $-p$ fixes the order-four mark $P_2$. The true norm identity for $g$ therefore gives
$
 \prod_{V\in E_d[p]}G_\pm(Z+V)=G_\pm([-p]Z).
$
Consequently $G_\pm(\eta_n)$ is a genuine norm-compatible unit sequence; its norm from the bottom division field is $G_\pm(O)/G_\pm(O)=1$. The derivative at $O$ is $(D_d\log g)(\pm P_2)=0$ by the preceding calculation. The primitive-shell trace in the proof of (2), applied to these two Coleman series, is identically zero. Thus their Hilbert symbols with every $w_t(D)$ are $1$ for every $a$, not only at the bottom digit. No normalization by a potentially non-norm-compatible constant is made.

Equations (2)–(4) give a local product of two arithmetic inputs. A donor with unit mixed moment detects a given nonzero local marked class without any loss of order. It does not give a nonzero value of that class. Neither the local Artin calculation nor the nontriviality of a full Coleman series away from the origin proves $z_d\ne0$ or the original mixed moment nonzero for infinitely many study primes.

Sources: Andrew Wiles, *Higher explicit reciprocity laws*, Ann. of Math. **107** (1978), 235–254, https://doi.org/10.2307/1971143; Ehud de Shalit, *Iwasawa Theory of Elliptic Curves with Complex Multiplication*, I.4.1–4.3, https://ru.djvu.online/file/gQB4wIcHwcVza . The geometric divisor and the finite quotient are those of R57.33, .59 and .63, the rational source and both angles are from R57.12, and the two fixed Pell marks are from R57.38.
