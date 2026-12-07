# An entire quadratic CM unit on the projective line for a fixed rank-at-least-two curve

Put $K=\mathbf Q(\delta)$, $\delta=\sqrt{-7}$, and $d=11$. Let
$$
 E:\ y^2=x^3-35d^2x-98d^3
     =X(X^2+aX+b),\qquad X=x-7d,\quad a=21d,\quad b=112d^2 .
$$
Write $\omega=dX/(2y)$. There is a fixed function $\tau=2y/(X^2-b)$ and a fixed polynomial $A\in K[t]$ of degree $300$, with $A(0)=1$, characterized explicitly below. For every sufficiently large inert rational prime $p$, write $L=K(E[p])$, choose a generator $Q$ of $E[p]$ over $k=\mathbf F_{p^2}$, and let $e$ be the idempotent for the Teichmüller lift of the action on $E[p]$, after adjoining the coefficient ring $\mathcal O=W(k)$. Then
$$
 \Phi(Q)=\frac{A(\tau(Q))}{A(-\tau(Q))}\in\mathcal O_L^\times.
$$
If $e\Phi(Q)$ is outside $p^3$ times the completed full $\mathcal O$-unit component, the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ vanishes. Multiplicative groups are written additively after tensoring or projecting. This implication concerns every sufficiently large inert $p$ separately. The polynomial and the curve are fixed independently of $p$.

## The two points and the finite character

The curve is the rational $11$-twist of the maximal-order CM curve $X_0(49)$, with small model $y^2+xy=x^3-x^2-2x-1$ and short model $y^2=x^3-35x-98$. For example their $c_4,c_6$ differ by factors $2^4,2^6$. On the twist two rational points have $(x,y)=(154,1694),(319,5566)$. The standard rational 2-isogeny descent sends a point with $X\ne0$ to $X$ modulo rational squares and the rational 2-point $T_0=(X,y)=(0,0)$ to $b$. This follows also from $\operatorname{div}(X)=2[T_0]-2[O]$ and the tangent/chord law. The three images are $77,2,7$, independent by valuations at $2,7,11$. The complementary quadratic factor of the cubic has discriminant $-7d^2$, so $T_0$ is the only rational point of exact order two. It is not twice a rational point since its descent image is nontrivial. Odd torsion maps to zero. Thus the two displayed points are independent modulo torsion and the rational rank is at least two.

The root number is $+1$. On the untwisted curve the archimedean sign is $-1$, its only bad prime is $7$, with minimal discriminant $-7^3$ and local sign $(-2/7)=-1$ by the potential-good root-number formula for ramification degree four. Twisting by the primitive quadratic character $\chi_{44}$ of $\mathbf Q(\sqrt{11})$, relatively prime to $49$, multiplies the global sign by $\chi_{44}(-49)=1$.

The Hecke character of the untwisted curve on principal ideals has the form $\psi_0((v))=\chi_7(v)v$ after choosing the CM embedding. Its conductor has norm $49/7=7$ by CM induction, so it is $(\delta)$. The finite character takes values in the two units of $\mathcal O_K$, and $\chi_7(-1)=-1$. Consequently it is the quadratic character of $(\mathcal O_K/\delta)^\times=\mathbf F_7^\times$. For the twist the complete finite character and conductor are
$$
 \chi(v)=\chi_7(v)\chi_{44}(N_{K/\mathbf Q}v),\qquad
 \mathfrak f=(44\delta).
$$
Both $2$ and $11$ split in $K$. At the two dyadic primes the quadratic character of modulus four on each component is primitive, as is the quadratic character at each prime over $11$. All these components and the ramified $7$-component are nontrivial. The local conductors have disjoint support. The complex conjugate of a residue has the same $\chi$-value. On rational integers prime to $44\cdot7$, $\chi(n)=(n/7)$.

## The fixed complete divisor

The period lattice is $\Omega\mathcal O_K$ with $\Omega$ real. Indeed the class number is one, and conjugation stability makes a generator real or purely imaginary since the only units are $\pm1$. At $(1+i\sqrt7)/2$ the lattice invariant $g_3$ is positive: $E_6=1-504\sum_{n\ge1}\sigma_5(n)q^n$ has $-1/3000<q<0$ and the absolute tail $504\sum_{n\ge2}2n^5|q|^n<1/50$. The real short model here also has positive $g_3=392d^3$. An imaginary scale would reverse this sign. Take $T=\Omega/(44\delta)$ and index its primitive translates by $b'\in(\mathcal O_K/\mathfrak f)^\times$. Define
$$
 D_\chi=\sum_{b'}\chi(b')[b'T],\qquad
 \operatorname{div}(\Phi)=D_\chi,\qquad \Phi(O)=1.
$$
The degree is zero. The group sum in $\operatorname{Pic}^0$ is also zero, by the Chinese remainder decomposition: in each coordinate the sum over another nontrivial character is zero. Hence $\Phi$ exists and is unique. Half of the $4\cdot100\cdot6=2400$ terms are zeros, the other half poles, all simple. The CM action on $E[\mathfrak f]$ is by $\chi(v)v$, on which $\chi$ is trivial. Thus the divisor and normalized function are defined over $K$. Inversion acts by $\Phi\mapsto\Phi^{-1}$, as does conjugation since $\bar T=-T$ and $\chi(\bar b')=\chi(b')$.

For the ramified $7$-part, fix a generator $T_7$ by CRT. The three points $T_7,2T_7,4T_7$ sum to zero, so they lie on a line. They are distinct, and none is the negative of another. The line divided by its reflected line can be scaled to $r_7(O)=1$ and has divisor equal to the three square marks minus the three nonsquare marks. It satisfies $r_7(-P)=1/r_7(P)$. For the other two rational prime components write $B$ for a primitive $44$-mark and $\epsilon(B)$ for its $\chi_{44}\circ N$ sign. Then the complete divisor gives
$$
 \Phi(P)=\prod_B r_7(P-B)^{\epsilon(B)} .
$$
The normalization follows by pairing $B,-B$ since $\epsilon(-B)=\epsilon(B)$. The same pairing gives $\Phi(S)=1$ for each $S\in E[2]$ since $S=-S$. No primitive $44\delta$-mark belongs to $E[2]$.

## Genuine global unit and the usual Selmer test

Let $F=K(\mathfrak f p)$ be the ray field and $p>11$ inert, outside any fixed exceptions below. It equals $K(E[\mathfrak f p])$: CM reciprocity and class number one give the quotient of $(\mathcal O_K/\mathfrak f p)^\times$ by the two scalar units, acting by $(v_{\mathfrak f},v_p)\mapsto\chi(v_{\mathfrak f})(v_{\mathfrak f},v_p)$. Its projection on $E[p]$ has image $k^\times$ and its kernel acts on $T$ by precisely $\ker(\chi)$, without multiplicities. Thus for Kato's integer smoothing $g_5={}_5\theta_E$ with divisor $25[O]-\sum_{S\in E[5]}[S]$ the actual norm is
$$
 U(Q)=N_{F/L}g_5(Q+T)=\prod_{\chi(b')=1} g_5(Q+b'T).
$$
Here $Q+T$ is a primitive $\mathfrak f p$-point; any other primitive generator only changes the projected norm by a Galois unit. The Kato–Robert comparison (Lemma 8.1 in [the integral comparison](https://www.kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B4/pdf/B04_014.pdf)) and the theta distribution make $g_5(Q+T)$ a Robert elliptic unit: its modulus contains distinct prime factors and is prime to $5$. Kato's normalized $g_5$ is even.

Put $V(P)=\prod_{b'}g_5(P+b'T)^{\chi(b')}$. The $25[O]$ part of its divisor gives $-25D_\chi$ since $\chi(-1)=-1$. In the other part, $\chi(-5)=1$, giving $-[5]^*D_\chi$. Pairing opposite marks gives $V(O)=1$. It follows that
$$
 \frac{U(Q)}{U(-Q)}=V(Q)=\Phi(Q)^{-25}\Phi([5]Q)^{-1}.            \tag{1}
$$
The right-hand functions are regular and nonzero at the nonzero $p$-torsion points. Also $\Phi(Q)$ itself is a global unit. For each finite valuation of $L$, apply (1) around the orbit of $Q$ under multiplication by $5$. The left hand quotients are units, and $(-25)^n\ne1$ for every positive orbit length $n$. Thus each finite valuation of $\Phi(Q)$ is zero. In the odd $\omega_p$-component, where $\omega_p$ denotes the Teichmüller lift of the true action on $E[p]$, (1) is the integral identity
$$
 2 e U(Q)=-(25+\omega_p(5))\, e\Phi(Q),\qquad 25+\omega_p(5)\equiv30\bmod p. \tag{2}
$$
Consequently no decay of precision is introduced by the norm or the smoothing here.

For completeness, write $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ and $r=\dim_k\operatorname{Hom}_{\operatorname{Gal}(L/K)}(\operatorname{Cl}(L),E[p])$. The $K$-Selmer space has $k$-dimension $s$: conjugation is semilinear, its invariants descend through the quadratic extension, and $\delta$ exchanges the two eigenspaces. The finite local Kummer space at $p$ has dimension one over $k$. The strict kernel embeds into the displayed unramified homomorphisms. Indeed $[L:K]=p^2-1$ is prime to $p$, the classes restrict to zero at $p$, good places away from $p$ impose precisely the unramified condition, and at the finitely many bad places the finite local point quotients vanish for large $p$ (a finite-index open subgroup is pro-residue-characteristic). Hence $r\ge s-1$. This one-sided inequality suffices. The rational rank, $p$-parity theorem over $\mathbf Q$, and the Cassels–Tate pairing on the finite quotient give even $s\ge2$. An infinite usual $p$-primary group forces $s\ge4$.

By Rubin's finite Gras theorem (Theorem 3.3, also in the introduction of Oukhaba–Viguié), the projected index of the elliptic-unit lattice in the full units of $L$ has the same order as the matching projected class group. Here $p\nmid 2[L:K]$, the Hilbert class field is $K$, and the two conjugate coefficient embeddings of the irreducible $\mathbf Z_p$-character correspond to $\omega_p,\omega_p^p$. The full-unit component is free of rank one over $\mathcal O$ by Dirichlet's unit representation for an imaginary quadratic base; the cyclotomic action on possible $p$-power roots of unity differs from $\omega_p$. The class group length is at least $r$. Therefore every projected elliptic unit, including $e U(Q)$, belongs to $p^r$ times the full unit line. If $e\Phi(Q)$ fails $p^3$ divisibility, (2) now gives $r\le2$, whence $s\le3$. Evenness gives $s=2$, proving rank two and $\Sha(E/\mathbf Q)[p^\infty]=0$. No saturation of a cyclic subgroup by the particular unit is needed for this implication.

## The rational parameter, all poles and the correction from the invariant differential

Let $T_+,T_-$ be the nonrational 2-points, defined over $K$. At the two split factors of $4$, adding $T_+$ or $T_-$ translates one odd residue by $2\bmod4$, changing its sign. The remaining tame factors stay fixed. Their sum is $T_0$. The divisor changes sign under either of the first two translations and is fixed by the last. As $\Phi$ takes value $1$ at all the 2-points, these translations send $\Phi$ to $\Phi^{-1},\Phi^{-1},\Phi$, respectively. Put
$$
 Z=\frac{\Phi-1}{\delta(\Phi+1)},\qquad s_0=\frac{X^2-b}{2y},\qquad \tau=\frac1{s_0}.
$$
Then $Z$ is rational over $\mathbf Q$ and odd, and $s_0^2=X(2P)$ by duplication. The character of the translations by $E[2]$ on $s_0$ is the same as on $Z$. Indeed $T_0$ sends $(X,y)$ to $(b/X,-by/X^2)$ and fixes $s_0$. If every translation fixed $s_0$, then $s_0$ would be a pullback by $[2]$ and $X$ would be a square in the elliptic function field. This would give a function of divisor $[T_0]-[O]$, impossible for distinct points. Hence $Z/s_0$ descends by $[2]$ and is even there. It equals some $H(X(2P))$ with $H\in\mathbf Q(X)$. In particular $\Phi$ belongs to $K(\tau)$.

The map $\tau$ has degree four because $\tau^{-2}=X\circ[2]$. Its generic fibers are the orbits under $1$, translation by $T_0$, and inversion followed by translation by $T_+$ or $T_-$. This group preserves $\Phi$. The degree-$1200$ simple zero divisor has no ramification for this map (a group-invariant rational function would have a multiple zero there). Its images give exactly $300$ distinct finite nonzero inverse coordinates
$$
 \alpha=1/\tau(b'T),\qquad \chi(b')=1,
$$
one per orbit of four marks. The values $0,\infty$ cannot be a zero or pole of the rational function of $\tau$, since inversion on the curve sends $\tau$ to $-\tau$ and $\Phi$ to its reciprocal. Consequently
$$
 A(t)=\prod_{\alpha}(1-\alpha t),\qquad
 \Phi(P)=\frac{A(\tau(P))}{A(-\tau(P))},
 \qquad [t^n]\log\frac{A(t)}{A(-t)}
 =\begin{cases}-2\sum_\alpha\alpha^n/n & n\text{ odd},\\0 & n\text{ even}.\end{cases} \tag{3}
$$
Every mark in this power sum belongs to the complete native source.

Choose the sign of the formal uniformizer $z$ so that
$$
 z=I(\tau),\qquad I(t)=\int_0^t\frac{du}{\sqrt{1+au^2+bu^4}} .
$$
The differential equals $\pm2\omega$, with unit constant at $p>2$: on $[2]P$ one has $X=t^{-2}$ and $y=\pm t^{-3}\sqrt{1+at^2+bt^4}$. Lagrange inversion for the full formal series gives, for every $n\ge1$,
$$
 [z^n]\log\Phi(P(z))
 =\frac1n [t^{n-1}]\!
 \left(\frac{A'(t)}{A(t)}+\frac{A'(-t)}{A(-t)}\right)
 \left(\frac{t}{I(t)}\right)^{n}.                                \tag{4}
$$
The elliptic correction $(t/I)^n$ and the evaluation at the genuine CM $p$-division points persist. Formula (3) shows that repeated integrals of this source against $dt/t$ are finite sums of the classical polylogarithms at $\pm\alpha t$. This does not replace (4) by its rational-parameter coefficient in the Selmer test, or identify the complete projected unit with the logarithm of a fixed number. Infinitely many primes satisfying the test are not proved here.


## The two local characters at their first usable precisions

Here the completion of $L$ at $p$ is $L_p=K_p(\pi)$, with $\pi^{q-1}=p$, $q=p^2$. In fact $[-p]$ reduces to the $q$-power Frobenius on $E$ (supersingular trace zero over $\mathbf F_p$). In the rational parameter $\tau$ this gives $[-p](t)\equiv t^q\bmod p$ and its linear term is $-pt$. The Lubin–Tate intertwiner $\tau(P(Y))$ with derivative $1$ and
$$
 I(\tau(P(Y)))=\ell(Y),\qquad \ell(Y^q-pY)=-p\ell(Y),\quad\ell'(0)=1
$$
is integral. This is the strict isomorphism of the two Lubin–Tate groups for $-p$ over $W(k)$; uniqueness and rational input give coefficients in $\mathbf Z_p$. Take $Q=P(\pi)$. After excluding the fixed primes of bad reduction for the rational functions, the complete logarithmic derivative
$$
 Y\,\frac{d}{dY}\log\Phi(P(Y))=\sum_{n\ge1} C_nY^n
$$
has integral coefficients. They are anti-invariant under the unramified conjugation $\phi$ of $K_p$. Let $P_i$ denote projection on tame weight $i$ of the local field for $\pi\mapsto[a]\pi$. The coordinates of the global $\mathcal O$-component are
$$
 x=\frac{p}{\pi}P_1\log\Phi(Q),\qquad
 y=\phi\left(\frac p{\pi^p}P_p\log\Phi(Q)\right),\qquad
 \beta=\frac{x-(1+p)y}{p^2}.
$$
The displayed conjugation acts on the local field *before* external coefficient scalars. In particular on the raw coefficients of this specific function it is a minus sign.

The local unit lattice has $\mathcal O$-coordinates $(y,\beta)$, and its finite residual Kummer line is $\ker(y\bmod p)$. These numerical assertions are the local-field calculations in [R1252, §§1–2](../results/R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md): the field here is the same tame extension of the unramified quadratic field, the Teichmüller scalar on $E[p]$ is the same, and the Lubin–Tate parameter and $[-p]$-polynomial have just been identified. In particular the finite local classes come from division of formal points of parameter valuation one, giving a totally ramified extension with unique break one. The complementary Artin–Hasse basis element of level one has break $p(p+1)-1$.

We explain the global part for this curve. Put $\psi=\omega_p\bmod p$. The $\psi^p$-component of the scalar virtual units in $L^\times/L^{\times p}$ (all valuations divisible by $p$) has $k$-dimension $1+r$, by the class and unit exact sequence and external coefficient conjugation. Its kernel at $p$ has dimension $r$: it is the everywhere unramified character space reflected by the Weil twist $\chi_{\rm cyc}(\psi^p)^{-1}=\psi$. Away from $p$, units give unramified Kummer extensions; the unique prime over $p$ splits in every unramified elementary $p$-extension since its ideal class is killed by $q-1$ (its $(q-1)$-st power is $(p)$). These observations prove that the entire virtual-unit local image is a single line. The original Selmer classes belong to this virtual space by the Weil twist and the local conditions checked above. If $r=s-1$, the strict-kernel bound makes their local image nonzero, so the virtual line is the finite Kummer line. The same conclusions hold on the coefficient-conjugate component. From (2) and finite Gras, the global unit under study is $p^r$ times a full global unit. If $r\ge s$ this already gives $v_p(y),v_p(\beta)\ge s$. If $r=s-1$, the reduction of the full global unit is a virtual unit in the finite line, so it contributes another $p$ to $y$. Therefore in all cases
$$
 s\le\min\{v_p(y),\,1+v_p(\beta)\}.                              \tag{5}
$$
This argument needs the elliptic-unit inclusion proved above; equality of the particular unit's index with the characteristic ideal is not required. In particular an infinite usual primary group forces $y,x\in p^4\mathcal O$ and $x-(1+p)y\in p^5\mathcal O$.

Put $J(t)=A'(t)/A(t)+A'(-t)/A(-t)$, $B(t)=I(t)/t$, and $f_j=[t^j]J(t)B(t)^{-j-1}$. Thus $f_j$ is a coefficient of the actual invariant-logarithm derivative by (4). Defining $F_r=f_{r-1}/r$, all corrections, including the Lubin–Tate ones, are given by
$$
 C_n=n\sum_{r=1}^n F_r[Y^n]\ell(Y)^r.                            \tag{6}
$$
Only $r\equiv n\bmod(q-1)$ contribute. Indeed $\ell([a]Y)=[a]\ell(Y)$ for each Teichmüller unit. All coefficients can be computed from the two fixed rational functions and $\ell(Y^q-pY)=-p\ell(Y)$.

In fact $J(0)=-2\sum_\alpha\alpha=0$ in characteristic zero. To verify it arithmetically, (5) gives $y\in p\mathcal O$ for all sufficiently large inert primes. For any integral unit series $u(Y)=1+\cdots$, its logarithmic derivative coefficients obey $C_p\equiv C_1^p\bmod p$, by factoring $u=\prod_{k\ge1}(1-a_kY^k)$ and retaining divisors of $p$. The weight-$p$ projection is $y\equiv\phi(C_p)\bmod p$, so $C_1=J(0)$ vanishes modulo infinitely many primes. The number is fixed, hence zero.

For the full congruences only seven nonzero-index terms are needed. Put $M=q-1$. Expanding the logarithm at $\pi$ gives the exact two sums $x=\sum_{j\ge0}p^{1+j}C_{1+jM}/(1+jM)$ and $y=\phi(\sum_{j\ge0}p^{1+j}C_{p+jM}/(p+jM))$. Thus
$$
\begin{aligned}
 x&=C_q+
     \frac{p^3 C_{2q-1}}{2q-1}+
     \frac{p^4 C_{3q-2}}{3q-2}\pmod{p^5},\\
 y&=\phi\left(C_p+\frac{p^2 C_{q+p-1}}{q+p-1}
           +\frac{p^3 C_{2q+p-2}}{2q+p-2}
           +\frac{p^4 C_{3q+p-3}}{3q+p-3}\right)\pmod{p^5}.      \tag{7}
\end{aligned}
$$
For $j=4$ the denominators are units. For $5\le j<p-1$ their valuations are at most one (indeed they are units except possibly $j\equiv1\bmod p$ in the first sum). For $j\ge p-1$ use $p+jM<p^{j-3}$ for sufficiently large $p$. This justifies the truncation independently of the size of $s$.

The first nonlinear term of $\ell$ is $cY^q$, with $c=-1/[p(1-p^{q-1})]$. Consequently
$$
 x\equiv f_{q-1},\qquad
 y\equiv\phi\left((1+p^2c)f_{p-1}
              +\frac{p^2 f_{q+p-2}}{q+p-1}\right)\pmod {p^3}.     \tag{8}
$$
Here $f_{p-1}=C_p$ is integral and is zero modulo $p$: $C_1=0$ and the congruence just proved applies. Hence $f_{q+p-2}=C_{q+p-1}-(q+p-1)c f_{p-1}$ is integral. Reducing (8) modulo $p^2$ and using (5) with $s\ge2$ gives the universal lower congruence $f_{p-1}\equiv0\bmod p^2$. With $M_i=\sum_\alpha\alpha^i$, the low part in (8) has the finite expression
$$
 f_{p-1}\equiv -2 M_p
       -p[t^{p-1}]J(t)\log B(t)
       +\frac{p^2}{2}[t^{p-1}]J(t)(\log B(t))^2
             \pmod{p^3}.                                        \tag{9}
$$
All coefficients required from $\log B$ are integral: $J(0)=0$ and parity allow truncation at degree $p-3$; the denominators of the integral defining $I(t)$ in that range and of the formal logarithm are $p$-units. Thus the known lower congruence gives a genuine identity for the complete first correction,
$$
 [t^{p-1}]J(t)\log B(t)\equiv-2M_p/p\pmod p .
$$
On a fixed Frobenius class of the splitting field of $A$, excluding its finite bad primes, the right side can itself be read by algebraic logarithms. If $\sigma$ is arithmetic Frobenius at the chosen place, $\sum_\alpha\sigma\alpha=0$. As all roots are local units, expanding $\alpha^p/\sigma\alpha\in1+p\mathcal O$ gives
$$
 \frac{M_p}{p}\equiv-\sum_\alpha\sigma(\alpha)\,
                    \frac{\log_p\sigma(\alpha)}p\pmod p .
$$
Formula (9) still requires its complete next corrections and the separate $f_{q+p-2}$ in (8), or all the terms in (7) for the stronger fourth and fifth digits. Finite depth of the fixed scalar in the last display alone does not prove the required whole-primary conclusion.

[Gross curves and the $X_0(49)$ model](https://arxiv.org/abs/1711.07554) · [Kato, §1.3 and §15.5](https://www.numdam.org/item/AST_2004__295__117_0/) · [Rubin, Theorem 3.3](https://doi.org/10.1007/BF01239508) · [Oukhaba–Viguié, §1 and §4](https://doi.org/10.4153/CMB-2011-173-1) · [Original model and integral invariants](https://www.lmfdb.org/EllipticCurve/Q/49/a/4)
