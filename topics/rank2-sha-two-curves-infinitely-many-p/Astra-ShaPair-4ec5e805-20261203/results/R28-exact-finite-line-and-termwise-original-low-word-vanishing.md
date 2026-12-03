# R28: The exact finite line and termwise low-word vanishing for each original source

**Proved intermediate result.** 2026-12-03. This identifies the integral local finite line and shows that infinite usual primary groups force the individual low operator words in R26 to vanish. It does not prove a nonzero word for infinitely many primes.

## 1. The finite line, including the integral factor

Use [R27](R27-two-exact-augmentation-coordinates-for-the-original-local-module.md), commit e470e6d4d4af0977547d06b62b505d585bb50704, and its original residual module $M=Se_1\oplus Se_2$, $S=k[[C,Z]]$, $\mathfrak m=(C,Z)$, $k=\mathbf F_q$, $q=p^2$. The basis vectors are the projected true norm-fixed Coleman lifts of $1-w$ and $1-w^m$, where
$$m=(p+1)q-1,\qquad f_0(e_1)=-1,\quad f_0(e_2)=0.$$

The published local comparison used here is Burungale–Kobayashi–Ota, *p-adic L-functions and rational points on CM elliptic curves at inert primes*, J. Inst. Math. Jussieu 23 (2024), (2.3)–(2.10) and Lemma 2.2(2), [published text](https://doi.org/10.1017/S147474802300021X). At augmentation it identifies the actual lattice with $H^1(\Phi,T^{-1}(1))$ and its finite sublattice with $\ker\delta_0^{\rm ac}$. The diagrams (2.6),(2.8) have arrows $\pi^{-n-1}\delta_n$ and $\pi^{-n-1}\delta_n^{\rm ac}$, where $\pi=-p$. We do not assert that the dual exponential itself has unit normalization.

The Coates–Wiles map evaluates the intrinsic logarithmic derivative $R'/(\lambda'R)$ at the chosen division point. See also McConnell, *On the Iwasawa theory of CM elliptic curves at supersingular primes*, Compositio Math. 101 (1996), §4.1, pp. 13–14, [published scan](https://www.numdam.org/article/CM_1996__101_1_1_0.pdf). Here $\lambda$ is the original strict formal logarithm. The following computation gives its kernel integrally in our coordinates.

For a raw Coleman function $R$ and an external coefficient $a$, projection to $e_\omega$ before evaluation at the first nonzero $\pi$-division point gives
$$
 \delta_0(e_\omega(R\otimes a))
  =\frac aN\sum_{\delta\in\Delta}f_R([\delta]P_1).
$$
The derivative multiplier $\delta$ cancels the idempotent weight $\delta^{-1}$. The tame trace to $\Phi$ multiplies this invariant sum by $N$. Differentiating the literal norm identity $\operatorname{Norm}_{[\pi]}R=R$ with the invariant derivative gives
$$
 \sum_{P\in E[p]}f_R(P)=\pi f_R(O).
$$
Consequently the raw trace, with the preceding normalized projection and trace, is
$$
 \delta_0^{\rm ac}(e_\omega(R\otimes a))
   =a(\pi-1)f_R(O)=-(p+1)a f_R(O).                       \tag{1}
$$
Changing between normalized restriction and raw corestriction can introduce only the displayed tame degree $N$, also a unit. Thus the finite lattice is exactly the kernel of the integral row $f_0$. R27 exhibits a unit value of that row. The kernel is saturated, and its reduction is precisely $\ker(\rho_0)$; no reduction of a row with an unaccounted factor $p$ is used. The conjugate coefficient branch has the same assertion after coefficient conjugation.

For $d=137,219$ put
$$s_d=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty].$$
The original global cofactor comparison of [#16 R20](../../Astra-2Sha-a091f83b-20261203/results/R20-joint-local-tate-pairing-of-the-two-original-robert-units.md), blob 59022e75d5c90c9481d751d55b4a608df524f8af, gives order at least $s_d-1$, and every homogeneous local coefficient of that degree lies in the usual Kummer line. Its integral assertion follows by the torsion-free truncated group ring and the saturated finite lattice. Therefore in the above actual residual basis the original source is
$$
 X_d=P_de_1+Q_de_2,\qquad
 P_d\in\mathfrak m^{s_d},\quad Q_d\in\mathfrak m^{s_d-1}.  \tag{2}
$$
One may choose any integral lifts of the two basis vectors; only their proven augmentation values and the integral finite kernel enter this argument.

## 2. The exact principal action on the original Taylor windows

For the raw logarithmic derivative define
$$
 \mathsf A_{s,i}=f_{p-1+(sp+i)N},\qquad
 \mathsf B_{l,j}=f_{(lp+j)N}.                             \tag{3}
$$
In the actual R21 windows all indices are below
$(7p+8)N+p<q^2$ for $p\ge11$. The low digits satisfy $0\le i<p$, $1\le j<p$. The raw $\mathsf B$ rows are already on the $\omega$ embedding; $\mathsf A^p$, with Frobenius taken before extending the external scalar, are its other actual $k$-linear rows. This conjugation swaps $c,c^p$ in the calculations below and preserves degree and zero statements.

For $\gamma=1+p\alpha$, set $c=-\bar\alpha$. R27 gives $h=[\gamma](w)=\overline F(w,cw^q+O(w^{q^2}))$ and $h'=1$. R21's exact first carry gives, with $x=w^N$,
$$
 \frac{h(w)}w=1+xL(x^p),\qquad
 L(y)=c+\log(1+c^py),                                   \tag{4}
$$
to all the required degrees. The logarithm is truncated below degree $p$; its denominators are units. Indeed each carry term
$((-1)^{r-1}w^{p-r}(cw^q)^r/r)^p/w$
equals $(-1)^{r-1}c^{pr}x^{1+pr}/r$.

An initial monomial $w^n$ in $f$ contributes with multiplier
$[x^b](1+xL(x^p))^n$. Write $n=n_0+pn_1$ modulo $q$. Since the required $x$-degree is below $q$ and $L(x^p)^p\equiv c^p$ to that precision, this becomes
$$ (1+xL(x^p))^{n_0}(1+c^px^p)^{n_1}.                   \tag{5}$$
For an initial $\mathsf A_{s',i'}$, its digits are $n_0=p-1-i'$, $n_1=-s'$ modulo $p$. If $i'>i$, the required lowest digit is $p+i-i'>p-1-i'$, so the coefficient vanishes by Lucas. Otherwise use
$\binom{p-1-i'}{i-i'}=(-1)^{i-i'}\binom i{i'}$ in (5). This proves
$$
\begin{split}
 \mathsf A_{s,i}(\gamma R)
  =\sum_{\substack{s'\le s\\i'\le i}}
  (-1)^{i-i'}\binom i{i'}\mathsf A_{s',i'}(R)
  [y^{s-s'}]L(y)^{i-i'}(1+c^py)^{-s'}.                  \tag{6}
\end{split}
$$
For $\mathsf B_{l',j'}$ with $j'>0$ the digits are $p-j'$ and $-l'-1$. The cases $j'>j$ vanish in the same way. The case $j'=0$ has lowest digit zero and cannot contribute to the positive digit $j$. Hence
$$
\begin{split}
 \mathsf B_{l,j}(\gamma R)
  =\sum_{\substack{l'\le l\\1\le j'\le j}}
  (-1)^{j-j'}\binom{j-1}{j'-1}\mathsf B_{l',j'}(R)
  [y^{l-l'}]L(y)^{j-j'}(1+c^py)^{-l'-1}.                \tag{7}
\end{split}
$$
All ranges here come from the actual strict formal action. In particular $s=0$ or $l=0$ gives ordinary Appell translation by $-c$. The boundary identities are
$$
 \mathsf A_{0,0}=f_0^p,\quad \mathsf B_{0,1}=f_0,\quad
 \mathsf A_{s,0}=(\mathsf B_{0,s})^p\quad(s\ge1),         \tag{8}
$$
by the logarithmic Cartier identity.

## 3. Degree on each of the two actual basis orbits

Treat $c,c^p$ as two linear coordinates over $\mathbf F_p$. Every coefficient
$[y^b]L(y)^r(1+c^py)^t$ has total degree at most $b+r$ in these coordinates.

Thus (7) has degree at most $l+j-1$ for every input. In (6), when $s>0$, every initial pair other than $(0,0)$ has degree at most $s+i-1$. For the pair $(0,0)$, the factor $(1+c^py)^{-s'}$ is one. To obtain a positive $y$-degree one must choose a nonconstant logarithm term from at least one $L$ factor, losing one factor $c$; the same bound follows. If $i=0$, that exceptional term is zero. When $s=0$ the bound is $i$.

There is an additional improvement on $e_2$. Write $g_n=f_{n-1}$. For $1-w^m$ one has $g_n=-m$ when $m\mid n$ and zero otherwise. Here $m\equiv p\pmod N$ and $p^{-1}\equiv p\pmod N$. A $\mathsf B$ seed has $n\equiv1\pmod N$, so if $m\mid n$ its multiplier is at least $p$. But $pm>q^2$, beyond the window. Every $\mathsf B$ seed is therefore zero on $e_2$. For an $\mathsf A$ seed $n\equiv p\pmod N$, the multiplier must be one modulo $N$; in the window it can only be one. The sole nonzero seed is $\mathsf A_{1,1}(e_2)$.

Projection to $e_\omega$ preserves precisely these rows as explained after (3). Equations (6)–(7) now give
$$
\begin{array}{c|c|c}
 &e_1\text{ orbit}&e_2\text{ orbit}\\\hline
\mathsf B_{l,j}&\deg\le l+j-1&0\\
\mathsf A_{s,i},\ s>0&\deg\le s+i-1&
  \deg\le s+i-2\text{ if }s,i\ge1,\text{ otherwise }0\\
\mathsf A_{0,i}&\deg\le i&0 .
\end{array}                                                       \tag{9}
$$

The map $\gamma\mapsto c$ on $\Gamma/\Gamma^p$ is additive. Applying a product of $k$ principal augmentation operators to an orbit row is consequently a $k$-fold finite difference in these two linear coordinates. It kills every polynomial of degree less than $k$. The rows are continuous and depend only on a finite quotient, so the conclusion extends to all elements of $\mathfrak m^kS$. Combining (2) and (9) proves, for each original source,
$$
\begin{split}
 \mathsf B_{l,j}(d)&=0 &&\text{if }l+j-1<s_d,\\
 \mathsf A_{s,i}(d)&=0 &&\text{if }s>0,\ s+i\le s_d,\\
 \mathsf A_{0,i}(d)&=0 &&\text{if }i<s_d .
\end{split}                                                       \tag{10}
$$
These assertions concern the stated bounded windows, not all Taylor coefficients.

## 4. Triangular transfer to R26's original operator words

Write $A_{rh}^{\rm word},B_{tg}^{\rm word},A_r^-$ for exactly the quantities in [R26](R26-closed-operator-formula-for-all-original-normal-coefficients.md). The two column expansions there give the following triangular comparisons, before their outer Frobenius.

In the $\mathsf B_{l,j}$ column, $t\le l$, $g\le j-1$. Its diagonal $(t,g)=(l,j-1)$ has factor
$$e_l e_{j-1}e_{p-l-1}a^{1-j}\ne0.$$
All three Artin–Hasse indices are below $p$, so they are reciprocal factorials. Every other pair has smaller total degree. Induction using (10) gives
$$B_{tg}^{\rm word}(d)=0\quad(t+g<s_d).                  \tag{11}$$
R26 (1) also gives $A_r^-$ as a nonzero scalar times $\phi(B_{0,r}^{\rm word})$.

For $s=0$ the $\mathsf A$ expansion is
$$
 \mathsf A_{0,i}^{\phi^{-1}}
 =\sum_{h=0}^i e_h e_{(i-h)p}
   a^{-h-1}\frac{i!}{(h+1)!}A_{0h}^{\rm word}.
$$
Its diagonal coefficient is a unit. For $s>0$ take $i=h+1\ge1$. Internal terms have $r\le s$, $h'\le i-1$, with diagonal $(r,h')=(s,i-1)$ of coefficient
$$e_s e_{i-1}e_{p-s}a^{-i}\ne0.$$
All other internal terms have smaller total degree. The boundary terms have $r\le s-1$ and vanish by (11) and the preceding transfer. The case $i=0$ consists only of the already controlled boundary and requires no division by a zero diagonal. Therefore
$$
 A_{rh}^{\rm word}(d)=B_{rh}^{\rm word}(d)=0\quad(r+h<s_d),
 \qquad A_r^{-,(d)}=0\quad(r<s_d),                       \tag{12}
$$
whenever these words occur in the low windows. To use (12) below only degrees through three are needed; every factorial is a unit at $p\ge11$.

## 5. Termwise consequence and its exact remaining gap

If both original usual primary groups are infinite, the already registered rank and parity comparison gives $s_a,s_b\ge4$. In an internal product of R26 (3), nonvanishing would require $r+h\ge4$ and $t+g\ge4$. Since $h+g=v$ this implies $r+t+v\ge8$, contradicting $r+t\le u+1$ and $u+v\le6$. In a boundary product of R26 (4), it would require $r\ge4$ and $t+v+1\ge4$, so $r+t+v\ge7$, contradicting $r+t\le u$ and $u+v\le6$.

Thus every individual product in every original $(u,v)$ block vanishes, in both source orders. This is stronger than deriving the six zero values only after the final $\sigma$ combination or after cancellation between blocks. A nonzero one-source word of degree at most three would already exclude infinite usual primary group for that same curve.

Unconditionally $s_d\ge2$. Formula (10) in particular gives
$$
 f_{d,q+p-2}=f_{d,2q-2}=f_{d,(p+1)q-2}=0
 \quad(d=137,219)
$$
at all sufficiently large inert primes. This strengthens R27's three-term relation without asserting any new nonvanishing.

The remaining arithmetic task is to prove that an actual degree-two or degree-three word, or another sufficient original reader, is nonzero for at least one fixed curve at infinitely many primes. The two artificial coordinate units prove local freeness only; their nonzero entries cannot be substituted for those of the original global sources.
