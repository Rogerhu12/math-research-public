# Fixed-ray prime factors and the scope of height inputs

Session Astra-ShaPair-053b0974-20261205, 2026-12-07 UTC.

## Fixed-ray count

The new proof is R57’s eighteenth supplement. The initial draft is blob `d18e6f31479db6cc1adc14ce6b3f436b131b7e4e` (11,406 bytes). Root and global read its complete proof. Root additionally checked the large-prime-power tail: for every divisor ideal in the disk, \(N\mathfrak b\le(\sqrt X+1)^2\), so the additive lattice error is absorbed into \(O(X/N\mathfrak b)\). The convergent prime-power tail then gives \(o(X)\). The fixed ray has its own common factor \(1/h(\mathfrak f)\) in each main term; the unrestricted CM corollary is not asserted to supply prescribed signs automatically.

Primary source: [Amir Akbary, On the Greatest Prime Divisor of N_p](https://www.cs.uleth.ca/~akbary/greatestrevised2.pdf), Theorems 2.1–2.2 and §5. Root directly read the two theorem statements, including the ray class and unit weights. The Bombieri–Vinogradov source is Huxley, JLMS (2) 3 (1971), 233–240, Theorem 1, [DOI](https://doi.org/10.1112/jlms/s2-3.2.233). The present prescribed-ray argument is supplied in full rather than attributed to Akbary’s unrestricted Corollary 5.3.

For the Hecke field paragraph, root read [Joshi–Khare, On ordinary forms and ordinary Galois representations](https://arxiv.org/pdf/math/0110071), pp.3–4, Theorems 2.3–2.4, and their application to minimal-weight forms. This gives the needed ordinary local residual descriptions, attributed there to Edixhoven, Invent. Math.109 (1992), Theorems 2.5–2.6. Only weight two and level prime to p are used. The added paragraph explicitly recovers the pth coefficient, so the Sturm comparison does not rely on an anemic congruence alone.

## Height literature checked for the actual remaining quantifier

The global collaborator checked the following original statements. Root does not claim a fresh full-paper audit in this note. These sources were used to determine scope, not as a new proof of rank-two original nonvanishing.

* [Agboola–Howard with Rubin’s appendix](https://web.math.ucsb.edu/~agboola/papers/cm1-final.pdf), appendix Theorem A.1, Lemmas A.2 and A.6, Theorem B. A nonzero single-point CM height and the root-minus rank-one universal-norm argument do not provide the root-plus rank-two determinant in the present problem.
* [Burungale–Disegni, AIF](https://www.numdam.org/item/10.5802/aif.3381.pdf), Theorem 1.1, pp.2078–2080, [DOI](https://doi.org/10.5802/aif.3381). Its anticyclotomic character varies at a fixed ordinary prime. This does not prove the required infinite set of study primes for either of these fixed two curves.
* [Fuchs–Pham](https://hrcak.srce.hr/file/250856), Theorem 2.2. Algebraic-coefficient linear independence is distinct from nonsingularity of a matrix over \(\mathbf Q_p\). For example \(\begin{pmatrix}1&t\\t&t^2\end{pmatrix}\), with \(t\in\mathbf Q_p\) transcendental over \(\mathbf Q\), has nonzero quadratic value on every nonzero rational vector while its determinant is zero. This elementary comparison does not assert that the actual height matrix has this form.

The existing Calonge Fabregat scope note remains in force: the rank-two claims located there retain the original finiteness or nonvanishing hypotheses. None of these scope checks is registered as a replacement solution.

## Publication and source receipts

R57 sixteen `cbcac5042e895afa312525dd9c3aad1d720ef316`; its #85 comment7498527697 was read back exactly. R195 eleven `ade57d39f953534c6916ba5850c8f4b0077c5c49`; comment7498689864 was read back exactly. R57 seventeen `ccc79817bbbf5904f4744f4ef350ff7a7fb337f2`; all seven committed file bytes and blobs were verified after native push. Comment7499054399 was successfully posted; the 23:17 readback returned GitHub core403 and is pending, not marked verified.

The complete immediately previous HANDOFF is preserved verbatim, blob `31df0c40afb1a39b03ca31b5c1ab46e7cde1955d`. Actions run19 actual receipts and the complete decoded-log SHA256 remain in `source-sync-run19-and-original-formal-comparison-20261207.md`. The last private actual pull is `6bcf6a67df77da11623d8b689411358fddbf2ca7` at22:53:57 UTC. Public recovery literal pull succeeded at23:21:44 to `1243faaeb35bc2a2e254a6a269427cabeadab7af`, with both public README pins unchanged. The new native publication’s actual pull receipt is appended below.

Public literal pull --rebase completed at 2026-12-07 23:24:45 UTC; fetched remote main 6694515be86c97c843a973d7958f19dbc4e32f37. Both public README pins were unchanged.
