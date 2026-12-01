# A canonical arbitrarily deep unramified anticyclotomic label on the moving Frobenius packets

**已证明。** 对每个充分大的 \(p\equiv7\bmod8\)、\((p/137)=1\) 及每个 \(k\ge1\)，有 \(\gg p^{p^k/2}\) 个不同的移动虚二次域，具有完整 \(2\)、\(137\) 标记，且其反圆分 \(\mathbf Z_p\) 塔的前 \(k\) 层处处未分歧。给出真正最大类群标记的公式，并算出 \(p\) 上 Frobenius 在该未分歧商内的精确阶 \(p^k\)。不要求类数的 \(p\)-部分只有一个循环因子。

Put \(n=p^k\). As in the [complete signed Hilbert-class test](R1082-the-complete-signed-hilbert-class-moments-as-a-spherical-hecke-image-test.md), choose \(0<B<p^{n/2}\), \(4\mid B\), \(p\nmid B\) and \(v_{137}(B^2-p^n)=1\), but now impose the additional condition
\[
 L_0(2B)=\frac{\log_p(2B)}{\log_p(1+p)}\in\mathbf Z_p^\times.
\]
Use the \(p\)-adic logarithm killing the Teichmüller unit and \(p\). The excluded Teichmüller residues are exactly \(p-1\) classes modulo \(p^2\) among the \(p(p-1)\) unit classes. They can be removed from the same fixed progression modulo \(4\cdot137^2\), with error \(O(p^2)\), preserving \(\gg p^{n/2}\) fields with an absolute implied constant. A prescribed value of \(L_0(2B)\bmod p^k\) is also possible by fixing a class modulo \(p^{k+1}\); this more restrictive assertion only needs existence. Set
\[
 K=\mathbf Q(\sqrt{B^2-p^n}),\qquad \beta=B+\sqrt{B^2-p^n}.
\]
The class field input stays maximal-order. The discriminant is \(1\bmod 8\), \(137\) ramifies to exact order one in the discriminant, \(p\) splits and the principal ideal of \(\beta\) is \(\mathfrak p^n\) for exactly one prime above \(p\). Distinct positive \(B\)'s give distinct fields by the generator and conjugation argument. Write \(G=\operatorname{Pic}(\mathcal O_K)\).

Choose the embedding \(K\hookrightarrow\mathbf Q_p\) at which \(\beta\) is a unit; denote it by \(i\), and denote the conjugate embedding by \(\bar i\). For \(\alpha\in K^\times\) define
\[
 L(\alpha)=
 \frac{\log_p i(\alpha)-\log_p\bar i(\alpha)}{\log_p(1+p)}
 \in\mathbf Z_p.
\]
This is defined on nonunits as well, by removing the powers of \(p\) in the two factors separately. If \(\mathfrak a^m=(\alpha)\), set
\[
 \chi_{\log}([\mathfrak a])=\frac{L(\alpha)}m\pmod{\mathbf Z_p}.
 \tag{1}
\]
Changing the generator changes it by a unit of \(\mathcal O_K\), here just a sign. Taking a common multiple proves independence of \(m\), and proves additivity. Replacing \(\mathfrak a\) by \((u)\mathfrak a\) adds \(L(u)\in\mathbf Z_p\). This proves that (1) is a character of the full ideal class group with values in \(\mathbf Q_p/\mathbf Z_p\), and conjugation negates it.

The two roots of \(X^2-2BX+p^n\) have valuations \(0,n\); the unit root is \(2B\bmod p^n\). Their unit parts are mutually inverse. Consequently
\[
 \chi_{\log}([\mathfrak p])=
 \frac{2L_0(2B)}{p^k}\pmod{\mathbf Z_p}.
 \tag{2}
\]
The error before dividing by \(p^k\) is in \(p^{n-1}\mathbf Z_p\) and \(n-1\ge k\). Formula (2) gives order exactly \(p^k\) in the character image, so the ideal class itself has order \(p^k\). This also specifies the full numerator modulo \(p^k\) when the strengthened congruence on \(B\) is used. Geometric versus arithmetic Artin reciprocity reverses all these signs together.

Here is the link to the canonical tower. Let \(J\) be the inverse limit of the \(p\)-Sylow groups of the ring class groups of conductor \(p^r\). The ring class exact sequence, \(p\) split and \(\mathcal O_K^\times=\{\pm1\}\) give
\[
 0\longrightarrow I_p\simeq
  ((\mathbf Z_p^\times\times\mathbf Z_p^\times)/\mathbf Z_p^\times)^{(p)}
  \simeq\mathbf Z_p\longrightarrow J\longrightarrow G_p\longrightarrow0 .
\]
The superscript denotes the pro-\(p\) quotient, and \(I_p\) is the inertia subgroup at either split prime. Identify \(I_p\) with \(\mathbf Z_p\) by the logarithm of the local ratio divided by \(\log_p(1+p)\), allowing the common Artin sign. For \(j\in J\), take an integer \(m\) killing its image in \(G_p\). Then \(t(j)=m^{-1}\log_{I_p}(mj)\) defines a continuous homomorphism \(J\to\mathbf Q_p\), extending this identification. It factors with kernel exactly \(J_{\rm tors}\), since \(mj\in I_p\) and the inertia logarithm is injective. Modulo \(\mathbf Z_p\) it gives (1): for an ideal prime to \(p\) the \(m\)-th power of its lift has exactly the local ratio of a generator of its principal \(m\)-th power in the ring class kernel, up to the common convention. Coprime representatives also justify this interpretation for \([\mathfrak p]\). The ring class fields are anticyclotomic, and \(J/J_{\rm tors}\) is their unique \(\mathbf Z_p\)-quotient, hence the usual anticyclotomic extension. Thus if \(|\operatorname{im}\chi_{\log}|=p^e\), the Hilbert class field contains precisely its first \(e\) layers, with \(e\ge k\) here. The analogous ring-class construction in the ramified prime-3 setting is described in Bröker–Hubbard–Washington, §§2–3; the split-prime exact sequence used here was proved above. [Original article](https://arxiv.org/abs/1806.10473)

There is now a specific nonzero first additive character on the complete packet,
\[
 d_K([\mathfrak a])=p^e L(\alpha)/m\bmod p.
 \tag{3}
\]
One obtains (3) by reducing the outermost integer digit of (1); it is automatically nonzero because the image has exponent \(p^e\). When \(e>k\) one has \(d_K([\mathfrak p])=0\), even though (2) retains the entire order-\(p^k\) Frobenius label. The complete étale trace for (3) still uses the whole kernel of the additive character; prescribing the value in (2) alone does not give a nonzero elliptic trace.
