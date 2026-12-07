# The three monomial sources of the original degree-17 tangent

Date: 2026-12-07 (Asia/Taipei). An exact decomposition of the original zero-mass section produces a combination of three connection slopes that is nonzero for every good ordinary study prime. The same coefficients applied to the actual theta slopes involve a further mixed integral. Their two independent differences at the existing study prime 13873 distinguish the two calculations even after allowing a common rescaling.

## 1. Fixed source and fixed weights

Use \(E:y^2=x^3+B,\ B=17,\ X=x^3,\ D=d/dz,\ dz=dx/(2y)\), and the [actual connection and its measures](2026-12-07-degree-seventeen-raising-and-five-torsion-measures.md). The following are a basis of the original type-zero section space:
\[
 F_j=\sigma^{17}x^{7-3j}y^{1+2j}\quad(0\le j\le2).
\]
Each has central value \(-1\). Indeed \(F_j/F_0=(1+B/X)^j\), giving the original two factors with their complete normalizations:
\[
 B U=17F_1-9F_0-8F_2,\qquad 7 V=27F_0-36F_1+16F_2,\qquad UV=S.
\]
Write \(K=6B/(xy)\), \(\Lambda=D\log F_0\). For \(D_a(z)=a\zeta(az)-\zeta(z)\), the [elliptic-unit identity](2026-12-07-an-elliptic-unit-multiplier-between-reciprocal-degree-seventeen-lines.md) gives
\[
 \Lambda_j=D\log F_j=(7-3j)D_\delta+(1+2j)D_2=\Lambda-jK.
\]
Thus \(D F_j=F_j\Lambda_j\) individually. In the original scalar normalization on the core ray, the three unit masses are the same \(m=-(1-1/\bar\pi)\). Define
\[
 \alpha_j=\mathcal M'_{F_j}(0)/m,\qquad L_j=N'_{\Lambda_j}(0)/N_{\Lambda_j}(0).
\]
Here \(\mathcal M\) is the true unit Mellin transform and \(N\) uses the unit test \(x^{-1}(1+Z)^{\ell(x)}\). The three actual normalized derivatives are mixed integrals:
\[
 m\alpha_j=\Omega\iint_{u+v\in\mathbf Z_p^\times}
 \frac{\ell(u+v)}{u+v}\,d\nu_{F_j}(u)d\nu_{\Lambda_j}(v),\qquad
 B J_U/m=17\alpha_1-9\alpha_0-8\alpha_2 .
\]
This follows from \(\Omega\nu_{DF_j}=x\nu_{F_j}\). In particular there is no extra algebraic raising term in these three formulas.

## 2. An all-primes evaluation for the three connections

Let \(d=\ell(\delta),\ e=\ell(2),\ t_j=(7-3j)d+(1+2j)e\). For both \(a=\delta,2\), the quotient \(N_a(Z)/((1+Z)^{\ell(a)}-1)\) is the same meromorphic germ, and \(\Omega N_{\Lambda_j}(0)=(1-p^{-1})\log_p(1+p)t_j\). Comparing logarithmic derivatives makes the part common to the three \(L_j\)'s disappear. The result in the coefficients of the original section is
\[
 \boxed{\quad 17L_1-9L_0-8L_2
 =\frac{17de(d-e)(47d-37e)}{2t_0t_1t_2}.\quad}
\]
For example, the difference equals \(\frac12d(d-e)(68/t_1-63/t_0-8/t_2)\), which gives the displayed numerator. Every listed factor is nonzero for every split good \(p>3\). Indeed a vanishing factor would give a nontrivial rational multiplicative relation up to a root of unity between 2 and 3 after squaring the corresponding monomial in \(2,\delta\). This is full \(p\)-adic nonvanishing of the three-connection expression.

## 3. Calibration on the existing prime \(13873\)

Choose \(\pi=1+68\delta,\ b=\bar\pi\), at the place where \(\pi\) reduces to zero. Then \(b=2\bmod p,\ m=-1/2\bmod p\). For a type-zero original section \(W\) with \(W(O)=0\), let \(h=(D^{p-1}W)(O)\). Its unit mass is zero by the degree-17 core relation. On units \(\ell(x)\equiv(x^{p-1}-1)/(p(p-1))\bmod p\). The \(x^{p-1}\)-moment outside the units is zero modulo \(p^2\); \(\Omega^{p-1}=1/2\bmod p\). Therefore \(h\) is divisible by \(p\) and \(J_W\equiv-h/(2p)\bmod p\). For \(W=F_j-F_k\), this also gives \(\alpha_j-\alpha_k\equiv h/p\bmod p\).

| \(W\) | \(h\bmod p^2\) | \(h/p\bmod p\) |
|---|---:|---:|
| \(U\) | 175285355 | 12635 |
| \(F_1-F_0=B\sigma^{17}x^4y\) | 111150476 | 8012 |
| \(F_2-F_1=B\sigma^{17}xy^3\) | 113425648 | 8176 |

These yield \(J_U=619\bmod p\) and \(BJ_U/m=6700\bmod p\). On the connection side \(d=5219,\ e=10285,\ (t_0,t_1,t_2)=(5199,10112,1152)\bmod p\). The formula of §2 gives 6951. The two differences \((L_1-L_0,L_2-L_1)\) are \((6824,5074)\bmod p\). Their determinant with \((8012,8176)\) is \(9180\bmod p\), nonzero. In particular even an arbitrary common rescaling and translation of the three connection slopes cannot recover the three actual slopes at this prime. Both connection differences are units, so a rescaling satisfying either equation would be integral.

Here are recurrences reproducing the table in \(\mathbf Z/p^2\). Put \(w=z^6,\ n=(p-7)/6,\ x=z^{-2}C(w),\ y=z^{-3}Y(w),\ s=\sigma/z\), and truncate at \(w^{n+1}\). From \(D^2x=6x^2,\ D^2\log\sigma=-x\),
\[
 c_0=1,\quad c_1=-B/7,\quad
 c_k=\frac{6\sum_{i=1}^{k-1}c_ic_{k-i}}{(6k+1)(6k-6)}
 \ (2\le k\le n),\qquad Y_k=(3k-1)c_k,\qquad
 [w^k]\log s=-\frac{c_k}{(6k-1)6k}\ (k\ge1).
\]
All these denominators are units in the stated range. For \(A(w)=\exp H(w),\ H(0)=0\), use \(A_0=1,\ A_k=k^{-1}\sum_{i=1}^k iH_i A_{k-i}\). Multiply \((p-1)![w^n]\) by extracting the coefficient of the following three series, respectively:
\[
 s^{17}CY(C^3-8Bw),\qquad B s^{17}C^4Y,\qquad B s^{17}C Y^3 .
\]
Equivalently the first entry is \(-(p-1)![w^n]\exp\{\sum_{k\ge1}(5+(-1728)^k)([w^k]\log s)w^k\}\), by the separate division identity \(U=-\sigma(z)^5\sigma(2\delta z)/(2\delta)\). The two expressions for the first entry agree in modular integer arithmetic. The calibration establishes the stated mixed correction at one prime. The nonzero connection value in §2 does not decide \(J_U\) or \(J_S\) at infinitely many primes.
