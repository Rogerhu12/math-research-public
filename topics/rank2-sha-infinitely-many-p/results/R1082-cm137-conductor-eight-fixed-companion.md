# R1082：原E137的完整导子八轨道与两个固定非零属分量

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本篇给出固定E274/K−7的真非扭Heegner点，以及到原E137的完整导子八变换。全部四父点、两非零属分量与整p塔均保留；非零槽和原trivial槽的Hecke系统不同，不能靠任意重标或形式旋转把前者充作后者。

Write $E_d:y^2=x^3-d^2x$, $K=\mathbb Q(\sqrt{-7})$, $N=32\cdot137^2$ and $N'=64\cdot137^2$. Let $f_d$ be the normalized weight-two newform. The fixed curves here are $E_{137}$ and its quadratic twist $E_{274}$. Their levels follow by twisting $E_1$ of level $32$ and $E_2$ of level $64$ by the primitive quadratic character of conductor $137$: these twists are unramified at two and have conductor exponent two at the previously good prime $137$. Normalize the modular parametrizations $\phi_d$ at the cusp $\infty$ to have value $O$. Write $\phi_d^*\omega_d=c_d f_d(q)\,dq/q$ for the nonzero rational constants with the chosen invariant differentials. All identities involving these constants as point coefficients can be cleared by a fixed integer.

## An explicit nonzero point of the companion

Tunnell's weight-$3/2$ formula for the central value of $E_{274}$ uses the coefficient $b(137)$ of $g\theta_4$. If $C$ counts $137=y^2+4x^2+32z^2$ and $D$ counts $137=y^2+4x^2+8z^2$ with all signs, then $b(137)=C-D/2$. Indeed the formula for $g$ in Theorem 1 selects the unique sign of the odd coordinate congruent to one modulo four and weights the third coordinate by $(-1)^z$. The possible $137-8z^2$ for $|z|=0,1,2,3,4$ are $137,129,105,65,9$. The corresponding counts of $y^2+4x^2$ are $4,0,0,8,2$: the nonzero representations up to coordinate signs have $(|y|,|2x|)=(11,4),(1,8),(7,4),(3,0)$ at respectively $137,65,65,9$. The factor $3$ to odd exponent excludes $129,105$. Hence $C=8$, $D=24$ and $b(137)=-4$. Tunnell's central value formula gives $L(E_{274},1)\ne0$. J. B. Tunnell, *A classical Diophantine problem and modular forms of weight $3/2$*, Invent. Math. 72 (1983), Theorems 1 and 3, and §2. https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf

The negative-$7$ twist $E_{1918}$ has $1918=2\cdot7\cdot137\equiv14\bmod16$. In this congruence class Elkies' point on the twist of $E_2$ is a classical Heegner point for discriminant $-959$; $2$ splits there. Its nontorsion was certified in Elkies' computation: the exhaustive list of exceptional $8k+6$ indices begins $1254,2774,3502$, omitting $1918$. His paper distinguishes the original CM point in all cases outside the exception list by enough accuracy to separate it from all rational torsion points. Thus the Gross–Zagier formula on this actual Heegner point gives $L'(E_{1918},1)\ne0$ (the fixed other factor is $L(E_2,1)$). See N. Elkies, *Curves $Dy^2=x^3-x$ of odd analytic rank*, §§1–2, and the author's complete accompanying $8k+6$ list. https://arxiv.org/pdf/math/0208056 and https://people.math.harvard.edu/~elkies/cong_r3_6a.html

Choose the complete maximal-order Heegner orientation at level $N'$ in $K$. Both $2$ and $137$ split there, since $-7\equiv1\bmod8$ and $(137/7)=(4/7)=1$. Write $x_0'$ for the chosen point. The factorization of $L(E_{274}/K,s)$ and the two nonvanishings give a nonzero derivative at $1$. By the classical Gross–Zagier formula for $E_{274}$ and $K$, the actual point $P=\phi_{274}(x_0')$ is nontorsion; here $h_K=1$, so this is already the complete trace. All choices of fixed isogenous parametrization give the same nontorsion conclusion.

## Complete level maps and their target identities

For odd $k$ modulo $8$ let $\tau_k$ be $z\mapsto z+k/8$ from $X_0(N')$ to $X_0(N)$. For $M=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in\Gamma_0(N')$, conjugation by $\left(\begin{smallmatrix}1&k/8\\0&1\end{smallmatrix}\right)$ has lower-left entry $c$ and upper-right entry $b+k(d-a)/8-k^2c/64$. These are integral with the required level since $64\mid c$ and $ad\equiv1\bmod8$ implies $d\equiv a\bmod8$. The other two entries are integral as well. The maps take $\infty$ to $\infty$ and are defined over $\mathbb Q(\zeta_8)$ with $\sigma(\tau_k)=\tau_{ak}$ if $\sigma\zeta_8=\zeta_8^a$: this follows on the rational generators $j(z),j(Nz)$ of the function field by their Fourier expansions at $\infty$ and the $q$-expansion principle.

All Fourier coefficients of $f_{137}$ are supported on integers $n\equiv1\bmod4$. At $2$ the new Euler factor is $1$; at a $3\bmod4$ prime, CM by $\mathbb Q(i)$ forces every odd local exponent coefficient to vanish, and the other primes preserve $1\bmod4$. On this support $\zeta_8^{kn}=\zeta_8^k\chi_8(n)$ for odd $k$. The quadratic Dirichlet twist $f_{137}\otimes\chi_8=f_{274}$ has the same missing factor at $2$. Thus these are full Fourier identities at every good and bad prime:
$$
 f_{137}(z+k/8)=\zeta_8^k f_{274}(z),
 \qquad f_{137}(z+1/4)=i f_{137}(z).
 \tag{1}
$$
Put $\psi(x,y)=(x/2,y/(2\sqrt2)):E_{274}\to E_{137}$, so $\psi^*\omega_{137}=\sqrt2\omega_{274}$. Specify $[i]$ on $E_{137}$ to have differential $i$. The derivative of $[1+i]\psi$ is $(1+i)\sqrt2=2\zeta_8$. Pullback of the differentials in (1) and equality at $\infty$ now give on the entire marked domain
$$
  2c_{274}\,\phi_{137}\circ\tau_k
       =c_{137}\,[i^{(k-1)/2}]\,[1+i]\psi\circ\phi_{274}.
 \tag{2}
$$
The right side is an actual fixed isogeny times the normalization constants. Formula (2) holds for general points, not just for their values at a single CM embedding. In particular its specializations at $x_0'$ are four distinct nontorsion points.

To identify the CM source exactly, write $z_0=(-b+\sqrt{-7})/(2N')$, $b$ odd, $N'z_0^2+bz_0+c=0$. A primitive form at $z_0+k/8$ has coefficients
$$
 8N',\quad 8b-2N'k,\quad 8c-bk+N'k^2/8.
$$
Its constant coefficient is odd, its discriminant is $-7\cdot64$, and no odd prime can divide all three coefficients because the discriminant has no odd square factor. The first coefficient is divisible by $N$. For a primitive quadratic lattice of form $[A,B,C]$, multiplication by a generator with multiplier $Az$ preserves the cyclic subgroup generated by $1/N$ if $N\mid A$; hence the full ring of endomorphisms of this marked pair is precisely the order of conductor eight. Ring-class reciprocity puts the four points in $H_8/K$, of degree $8(1-1/2)=4$, since $2$ splits and $K$ has only the units $\{\pm1\}$. By the Galois rule above and the distinct images in (2), these four points comprise one entire orbit and $H_8=K(\zeta_8)$. This checks the parent class, level at two and absence of any missing conjugate.

Let the group of the four parents be $(\mathbb Z/8)^\times$ by the action on $\zeta_8$. In the rational Mordell–Weil group the four points are proportional to
$$
  \psi P+[i]\psi P,\quad -\psi P+[i]\psi P,\quad
  -\psi P-[i]\psi P,\quad \psi P-[i]\psi P
 \qquad(k=1,3,5,7).
$$
The two nonzero projections are exactly $\chi_8$, giving $\psi P$, and $\chi_{-8}$, giving $[i]\psi P$, with the same nonzero common scalar. The trivial and $\chi_{-4}$ projections vanish. At every good odd study place, the local elliptic logarithm (taken after multiplication into the formal group when needed) is nonzero on either projected point: its kernel on points over a finite local field is torsion. At split study primes, (2) also transports the complete $p$-ring-class variations with all the same transported tame subgroups. Locally at $p$ the lattices generated by $1,z_0$ and by $1,z_0+k/8$ agree since $8$ is a unit; the displayed analytic isogeny from the former elliptic lattice to the latter by multiplication by $8$ has identical scalar on the two split Tate axes. Thus it adds no $k$-dependent Serre–Tate exponent. The prime-to-$p$ Galois parent action can be taken supported at $2$, with the $p$ component equal to one for all four parents. This retains both entire nonzero genus components and gives no linear term in the trivial component from artificial relative rotations.

Finally $a_5(E_1)=-2$ (also the second coefficient displayed by Tunnell), $(137/5)=-1$ and $\chi_8(5)=-1$. Hence
$$
 a_5(E_{137})=2,\qquad a_5(E_{274})=-2 .
$$
The difference is a unit for every odd study prime; for the prime-to-study-prime Hecke comparison below also exclude p=5. The two generalized eigenspaces therefore remain disjoint over the integral local ring even in a finite-order nilpotent logarithmic deformation: powers of $T_5-2$ and $T_5+2$ generate comaximal ideals. Thus a correspondence required to commute with $T_5$ cannot identify these two actual source components. The two nonzero fixed logarithms and the original trivial-component Selmer condition are separate conclusions.

## 根核原始非零证据

Tunnell 原文 Theorem 1 的第二个表达式
\(g=\sum_{m,n}(-1)^nq^{(4m+1)^2+8n^2}\)
与 \(\theta_4\) 相乘，恰给 \(b(137)=C-D/2=-4\)。
其 Theorem 3 明确给
\[
L(E_{274},1)=b(137)^2\beta/(2\sqrt{274})\ne0.
\]
这里只使用无条件的中心值公式。

Elkies 对 \(1918\equiv14\bmod16\) 使用真正 Heegner 构造；其完整例外表在 \(1254\) 与 \(2774\) 之间无 \(1918\)。所用证据是原 Heegner 点非扭，结合 Gross–Zagier 得到 \(L'(E_{1918},1)\ne0\)；不把仅仅存在某个无关有理非扭点当成导数非零。

这两个已固定的复非零事实随后只用于固定曲线 \(E_{274}/K\) 的实际点与同源变换。本文没有由有限计算外推无穷多个研究素数的Sha结论。
