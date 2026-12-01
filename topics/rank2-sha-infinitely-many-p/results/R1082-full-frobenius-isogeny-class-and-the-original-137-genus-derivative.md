# The 137 Weil-pairing sign and all odd endomorphism orders of a Frobenius isogeny class

**已证明。** 在固定曲线 \(X=X_0(32)\) 上，以下有限域公式保留两个原有向 \(32\) 标记、全部类群父点以及所有出现的奇导子。原 \(\chi_{137}\) 属权可从每条输入曲线的 \(137\) 分点和 Frobenius 直接读出。对每个未分歧的一阶类群特征，全和是原极大整环导数的一个显式整数倍。非零的全和因而足以推出原 \(E_{137}\) 的通常 \(\Sha[p^\infty]=0\)。该条件尚未在无穷多个素数上验证。

## The finite-field points and their two flags

Let \(p>137\) be a sufficiently large prime satisfying \(p\equiv7\bmod8\) and \((p/137)=1\), and let \(n\) be an odd power of \(p\) (in particular \(n=p\) is allowed). Put \(q=p^n\). Fix a nonzero trace \(t=2B\) with \(4\mid B,\ p\nmid B,\ B^2<q\), and \(v_{137}(B^2-q)=1\). Such traces exist for large \(p\): choose a square root of \(q\) modulo 137, prescribe one of its lifts modulo \(137^2\) excluding the unique lift of the root, and use the interval \(0<B<\sqrt q\). Write
\[
  B^2-q=D F^2,\qquad D=\operatorname{disc}(K),\quad
  K=\mathbf Q(\sqrt{B^2-q}),\qquad \pi=B+\sqrt{B^2-q}.
\]
Here \(D\) and \(F>0\) are odd, \(D\equiv1\bmod8\), \(137\Vert D\), and \(2p137\) is prime to \(F\). These statements follow from \(B^2-q\equiv1\bmod8\) and the two valuation assumptions. The conductor of \(\mathbf Z[\pi]\) in \(\mathcal O_K\) is \(2F\). Its suborder inclusion into \(\mathbf Z[(\pi-1)/2]\) has index 2; the latter order has discriminant \(B^2-q\).

Take **all** \(\mathbf F_q\)-isomorphism classes of elliptic curves \(A\) with trace \(t\) and \(A[2]\subset A(\mathbf F_q)\). In the endomorphism algebra use the identification sending \(\pi\) to the \(q\)-power Frobenius. The full 2-torsion condition is equivalent to \((\pi-1)/2\in\operatorname{End}(A)\), since an endomorphism killing the full kernel of \([2]\) factors through \([2]\). Consequently these curves are exactly the ideal-class torsors of the orders \(\mathcal O_f=\mathbf Z+f\mathcal O_K,\ f\mid F\), with one curve per proper ideal class in each torsor. Indeed the ordinary classification identifies these curves with fractional \(\mathbf Z[\pi,q/\pi]\)-lattices in \(K\) up to \(K^\times\); a lattice with multiplier order \(\mathcal O_f\) is an invertible proper ideal of that quadratic order. The \(p\)-adic splitting condition of the ordinary classification holds because \(p\nmid t\) and \(p\) splits in \(K\). The full endomorphism ring is defined over \(\mathbf F_q\). The two special automorphism fields are excluded by ramification at 137, and the units in every order are \(\{\pm1\}\). Thus the formula below is a sum over isomorphism classes; a stack convention would give the same factor \(1/2\) on every summand. See Deligne, §§3–4 and Theorem 7. [Deligne, original paper](https://publications.ias.edu/sites/default/files/Number6.pdf)

The two roots of the polynomial of \((\pi-1)/2\) differ by a unit at 2, because its discriminant is \(D F^2\equiv1\bmod8\). Its two idempotents act on \(A[32]\), giving the two cyclic lines \(L_+(A),L_-(A)\) of order 32. Fix the same ordering of the two embeddings at 2 on the entire isogeny class. These are the genuine \(\mathfrak l^5,\bar{\mathfrak l}^5\) flags, with \(\mathfrak l\mid2\), and both are defined over \(\mathbf F_q\). Write \(x^\pm(A)\in X(W(\overline{\mathbf F}_p))\) for the marked points on the functorial canonical lift. Thus the ordinary input curve is lifted before its point on \(X\) is evaluated. Under ideal coordinates for the order-\(f\) torsor, complex conjugation sends \(x^+_{f,a}\) to \(x^-_{f,a^{-1}}\). The origins are the actual lattices \(\mathcal O_f\) for all \(f\). Unique ascending maps at the primes of \(f\) carry \((A,L_\pm)\) to the associated maximal-order point \(A^\uparrow\), compatibly with the map \(\operatorname{Pic}(\mathcal O_f)\to G=\operatorname{Pic}(\mathcal O_K)\). In lattices this ascent is extension to \(\mathcal O_K\); it commutes at distinct primes and has degree \(f\).

## A sign defined on the actual 137-torsion

Choose \(\zeta\in\mu_{137}(\overline{\mathbf F}_p)\) primitive and write \(N=\pi-[B]\) on \(A[137]\). Then \(N^2=0\) on this group, and \(N\ne0\): otherwise \(\pi-[B]\) factors through \([137]\), whereas its degree \(q-B^2\) has valuation exactly one. For \(u\notin\ker N\) set
\[
 s(A)=\left(\frac{\log_\zeta e_{137}(u,Nu)}{137}\right).
\]
The argument of the quadratic symbol is nonzero. Every other such vector has the form \(a u+bNu\), \(a\ne0\), and changes the argument by \(a^2\). Changing \(\zeta\) multiplies all signs by one common sign. Since \((p/137)=1\), the same sign is obtained after arithmetic \(p\)-Frobenius, even when \(\zeta\notin\mathbf F_q\).

Under any \(\mathbf F_q\)-isogeny of degree \(r\) prime to 137, the Weil pairing on the images of \(u,Nu\) is the \(r\)-th power of the original pairing. Hence the sign is multiplied by \(\chi_{137}(r)\). On the maximal-order packet, with base \(A_0\) corresponding to \(\mathcal O_K\), it is precisely \(s(A_0)\gamma(a)\), where \(\gamma=\chi_{137}|_{G_K}\) is the unramified genus character; each class has an ideal representative prime to \(2p137F\). On the order-\(f\) packet it is
\[
          s(A)=s(A_0)\,\chi_{137}(f)\,\gamma(a^\uparrow).
\]
The factor \(\chi_{137}(f)\) is forced by the degree-\(f\) actual ascent. It must be kept if the signs in the sum are taken directly from the Weil pairing.

## The local value without an exceptional open set

Point \(X\) at the cusp \(\infty\). It is an elliptic curve isogenous over \(\mathbf Q\) to \(y^2=x^3-x\), hence supersingular for these \(p\). Put \(W=W(\overline{\mathbf F}_p)\) and fix a primitive invariant differential of \(X/W\). For a point \(P\in X(W)\), its reduction has prime-to-\(p\) order; its unique prime-to-\(p\) torsion lift \(P_{\rm tor}\) is supplied by finite étaleness. Define
\[
 \mathcal L(P)=p^{-1}\log_X(P-P_{\rm tor})\pmod p
                       \ \in\overline{\mathbf F}_p.
\]
This homomorphism has kernel \(pX(W)\): the torsion part is \(p\)-divisible and the formal logarithm gives an isomorphism on \(pW\) since \(p>2\). It is defined on every input above. Let \(U(A)=\mathcal L(x^+(A)-x^-(A))\). The global derivative with the convention \(2b(1-c)\) of the original Hilbert-class construction has at this place value \(2b\) times the signed first moment below. Indeed conjugation sends the origin with one flag to the origin with the opposite flag, and the complementary weighted norm commutes with \(c\). Applying the cyclic derivative *after* that norm and \(1-c\) weights both flagged torsors by the same additive class coordinate. The fixed twist is split at \(p\) because \((p/137)=1\); the fixed isogeny has degree prime to \(p\) after the stated exclusions.

For \(d\in\operatorname{Hom}(G,\mathbf F_p)\) use the function \(\eta(A)=d(a^\uparrow)\) with the single maximal origin above. One may use any other common origin, with the corresponding constant shift and overall genus sign. No separate origin on each Frobenius orbit is used. Define
\[
 U_1(d)=\sum_{a\in G}\gamma(a)d(a)U(A_a),\qquad
 \mathcal S_t(d)=\sum_{\substack{[A]/\mathbf F_q,\ {\rm tr}=t\\A[2]\ {\rm rational}}}
                      s(A)\eta(A)U(A).
\]
The zeroth genus sum is zero: by Gross–Zagier the full signed genus point is torsion since \(L(E_{137},s)\) has order at least two at the center. Torsion has zero image here (there is no unramified local \(p\)-torsion). This proves the asserted common-origin invariance of the first moment up to the harmless overall genus sign. The relative constant between the displayed two sums stays fixed by the common choice.

## Exact passage through every odd conductor

For each prime \(\ell\mid F\) put \(\epsilon_\ell=(D/\ell)\) and \(B_\ell=\sum_{\mathrm N\lambda=\ell}\gamma([\lambda])\), the sum over prime ideals of norm \(\ell\). Let \(a_\ell\) be the good Hecke eigenvalue of \(X\), and set
\[
 k_0=1,\quad k_1=a_\ell-B_\ell,\quad
 k_2=a_\ell k_1-(\ell-\epsilon_\ell),\quad
 k_{j+1}=a_\ell k_j-\ell k_{j-1}\quad(j\ge2).
\]
The \(k_j=k_{\ell,j}\) are integers. The exact formula in \(\overline{\mathbf F}_p\) is
\[
 \boxed{\quad
 \mathcal S_t(d)=s(A_0)\,U_1(d)
 \prod_{\ell^v\Vert F}
       \left(\sum_{j=0}^{v}\chi_{137}(\ell)^j k_{\ell,j}\right).
 \quad} \tag{1}
\]

To check this also for the derivative, sum first with the weight \(\gamma(a^\uparrow)(1+\varepsilon d(a^\uparrow))\) in \(\mathbf F_p[\varepsilon]/(\varepsilon^2)\). Compose the full \(\ell+1\) good Hecke correspondence on both flagged points with \(\mathcal L\); the cusp correction cancels in the difference. At the surface the horizontal weights sum to \(B_\ell\) even in the dual numbers. In the split case the two labels are inverses, have the same quadratic value, and have opposite additive values. In the ramified case the sole label has order dividing two, so its additive value is zero. The inert case has no horizontal term. The \(\ell-\epsilon_\ell\) descending neighbors retain their maximal parent labels. In the next recurrence the unique reverse edge from each child contributes \(\ell-\epsilon_\ell\) copies of its parent; at later depths it contributes \(\ell\) copies. All such edges, including repeated endpoints, are counted with their actual kernels. For the recurrence from depth \(j\) to \(j+1\le v_\ell(F)\) every \(\ell\)-neighbor is \(\mathbf F_q\)-rational: \(\pi\) is scalar on \(A[\ell]\) above the floor. A recurrence beyond that floor is unnecessary. For multiple prime factors the ideal ascents commute. At one active prime the weights on all the other conductor coordinates are inflated from \(G\), giving the displayed tensor product of scalar factors. This is the ordinary isogeny-graph calculation with fixed tame markings; see Sutherland, §2.12, Theorem 7 (Kohel). The coefficient of \(\varepsilon\) gives (1), after inserting the physical \(\chi_{137}(f)\) at each order. [Isogeny volcanoes](https://arxiv.org/pdf/1208.5370)

Writing \(G_p\) as a product of cyclic factors expresses \(d\) as a sum of their projections to \(\mathbf F_p\). Each term of \(U_1(d)\), up to the same \(2b\), is the localization of the original derivative obtained by tracing the other cyclic factors and the full prime-to-\(p\) part with \(\gamma\). Sections 3–4 of the moving Hilbert-class argument use an arbitrary such cyclic factor; its origin from a 2-cycle was needed only for the separate geometric double-trace formula. The local test for an unramified derivative and its two auxiliary ring-prime derivatives therefore applies to each term here. A nonzero \(\mathcal S_t(d)\) forces a nonzero term of \(U_1(d)\), and hence \(\Sha(E_{137}/\mathbf Q)[p^\infty]=0\). This implication uses no division by the product in (1). It removes the need to restrict point counting to maximal endomorphism rings, makes the 137 sign intrinsic, and retains the complete group sum needed for the Selmer implication. The additive character \(d\) remains a character of the actual maximal class group. No nonvanishing of \(\mathcal S_t(d)\) is deduced from the number of Frobenius points. [Original Hilbert-class derivative and usual Selmer comparison](R1082-e137-moving-maximal-cm-horizontal-two-cycle-and-hilbert-derivative.md)


## Many trace values with unit comparison factor

There is also a uniform supply of trace classes in which the product in (1) is exactly 1. For all sufficiently large \(p\) in this progression and \(n=p^k,\ k\ge1\), there are \(\gg p^{n/2}\) different \(0<B<p^{n/2}\) as above with \(F=1\) and with the class of a prime over \(p\) of exact order \(n\). Write \(X_0=p^{n/2}\) in this count. Prescribe \(4\mid B\) and one of the residue classes modulo \(137^2\) making \(v_{137}(B^2-p^n)=1\). First exclude square divisibility by the odd primes \(r\le z,\ r\ne137,p\). The CRT proportion in that progression is bounded below, uniformly in \(z,p,n\), by the positive product of \(1-2/r^2\) over the eligible odd primes. For fixed \(z\) take \(p>z\); the total endpoint error is then bounded in terms of \(z\) alone. Remove \(p\mid B\) at cost \(O(X_0/p+1)\).

For \(z<r\le X_0^{2/3}\), \(r\ne p,137\), the congruence \(B^2=p^n\bmod r^2\) has at most two solutions. Their total contribution is \(O(X_0/z+X_0^{2/3})\). If \(r>X_0^{2/3}\) and \(r^2\mid B^2-p^n\), the field discriminant has absolute value at most \(X_0^{2/3}\). Each field accounts for at most one positive \(B\): \((\pi)\) has norm \(p^n\), and \(p\nmid2B=\pi+\bar\pi\) forces it to be the full \(n\)-th power of one of the two primes over \(p\). In the field's maximal order the generators differ only by sign and conjugation, which fix the positive trace. Hence this whole last range costs \(O(X_0^{2/3})\) inputs, without any uniform squarefree-values assumption. Take the fixed \(z\) large enough and then \(p\) large enough. This proves the asserted count with \(F=1\). If the order of the prime class were smaller than \(n\), its \(n/p\)-th power would be principal. A generator has integer trace bounded by \(2p^{n/(2p)}\), determines its quadratic field by that trace and its norm, and cannot be rational because its ideal is supported on only one prime over \(p\). Removing these \(O(X_0^{1/p}+1)\) inputs leaves the stated lower bound. One may also require \(2B\) not to be a Teichmüller unit modulo \(p^2\), at an extra cost \(O(X_0/p+p)\).

The bare count of degree-\(p\) Frobenius orbits carries no genus first moment. In each full \(\operatorname{Pic}(\mathcal O_f)\) packet, a prime-to-\(p\) class with \(\gamma=-1\) and \(d=0\) exchanges the two signs while preserving \(d\). Such a class exists since \(D=137D'\) has the nontrivial genus character, and \(\operatorname{Pic}(\mathcal O_f)\to G\) is surjective. Thus both the constant and the additive weighted counts without \(U(A)\) vanish on every such packet. The count just proved instead supplies distinct *complete* tests in which no conductor multiplier obstructs a nonzero value of the elliptic logarithm sum.
