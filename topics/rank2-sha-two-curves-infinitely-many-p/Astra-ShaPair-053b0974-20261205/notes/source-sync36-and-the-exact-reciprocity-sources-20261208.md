# Source sync 36 and the precise reciprocity inputs

The existing read-only Actions workflow completed successfully. Request commit: c270a4193c95f808ba2c149a1977b23172439e61. Run: [48052503648](https://github.com/Rogerhu12/math-research-public/actions/runs/48052503648). Job: 147429538689; completed 2026-12-08T11:47:41Z. Root read the entire decoded log (7378 bytes, SHA-256 fcd0e03085c654faad8fd6a119081262bb45822d0686d75d4fbfe51e038ebfe1). The log is reproducible from the run and is not copied into the repository.

Actual sparse partial clones and literal main pulls:

|Repository|Read commit|Observed UTC|
|---|---|---|
|math-research-public|41e7bf32da9c819b960a80da5839af29ce7c267f|2026-12-08 11:44:45|
|math-research|5b98878e9123fbe6875d7f88b4c6fb925da2e9c3|2026-12-08 11:47:38|

Both source trees were clean. The public root README blob remains b9484a599d60e395cafa7258690df32bca330fc2, the topic README remains 4efd0d91f756df1546b584bfcb5a0b57dd2a821b, and the private root README remains f91824ac60d4bc6180e9920d249caacfde83f714. No rule diff was required. Next private literal pull is due before 12:47 UTC.

Root directly read de Shalit, *Iwasawa Theory of Elliptic Curves with Complex Multiplication*, I.4.1 (2)–(3), I.4.2 (4)–(5), I.4.3 (7), pp. 28–30, and IV.2.4–2.5, pp. 127–128, at https://ru.djvu.online/file/gQB4wIcHwcVza . The theorem applies to an absolute Lubin–Tate group, an actual norm-compatible unit and its Coleman series, and the chosen invariant logarithm/derivation. R57.73 and R57.74 verify those hypotheses and keep the Artin direction and actual division sequence. The auxiliary ordinary angle ray and the unramified unit norm lift are explicit additional steps.

For R57.75 root directly checked Milne, *Arithmetic Duality Theorems*, second edition, I.2.3, I.2.8 and III.1.4, via the author's book page https://www.jmilne.org/math/Books/adt.html and its primary-text copy https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf . The finite-flat annihilator statement applies to the usual good-reduction Kummer images. The new translated class is relaxed at one study place, so its nonzero Tate invariant does not establish an original usual Selmer or Sha statement.

Issue #85 comment [7515840628](https://github.com/Rogerhu12/math-research-public/issues/85#issuecomment-7515840628) records the successful commits for R57.70–72. Root also read the complete other-session source b5c29e71 R1 at 274cea031c4641c454e0e2bce3ab8303a756f57c, concerning the same single-generator native pivot's actual two-source Smith costs; its net-height step remains open. Both original research goals remain open.
