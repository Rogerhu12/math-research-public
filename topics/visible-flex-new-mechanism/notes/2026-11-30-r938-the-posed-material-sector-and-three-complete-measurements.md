# The posed material sector and three complete measurements

[Run 46423462719](https://github.com/Rogerhu12/math-research-public/actions/runs/46423462719), job 141864284558 at head 42cf843d8491ee74b369933801fa770bf2d9cf82, completed at 13:00:16 UTC on 2026-11-30. The [official state](https://github.com/Rogerhu12/math-research-public/actions/runs/46423462719/artifacts/15379863810) has 101622 bytes and SHA-256 420e4eac8e34652902c800ea16bd47a266ff7986cbbc3c53af5aef238582f014. Its 702-coordinate exterior correction has SHA-256 0eb9134dbb820bd06b2df8b40939e2df5c1045e5b82cfe535d7466793e1ea07e.

The public run compared six physical seed options. It chose a quarter turn of $(1.611328125,.009765625,.27734375)$, with source normal $(.8216446920658588,0,.5700000000000001)$ and inner material half-widths $.07,.13$. The corresponding true two single-angle end chords measured 1.1502857458701645 and 1.6007521692392668. The exterior-search box diameter was 4.042031249991851. The three complete meshes measured phase-zero diameters 4.082806481339315, 4.078176875895423 and 4.089270046180284, all above the necessary hard-shoulder cap $10(S+c\sqrt2)$. Eight working steps were accepted and zero passed all three finite meshes.

| Complete mesh | Relative metric error | Radius times maximum curvature | Ordered ball ratio | Complementary ratio | Held witness ratio | Combined witness ratio |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 24 angles | 3.87216 | 2.51783 | 2.33699 | 5.27361 | .19085 | .14142 |
| 32 angles | 4.65825 | 2.69897 | 2.30101 | 4.88841 | .19022 | .14507 |
| 40 independent angles | 4.77843 | 3.35443 | 2.69888 | 5.44779 | .19002 | .13898 |

The independent maximum radial Gram derivative was $-257.75965022063974$ at $s=.081$, $\phi=3\pi/2$. This is in the short layer next to the Enneper opening. The independent minimum normalized metric eigenvalue was .1946876281422154 at $s=2.0889655172413795$, $\phi=1.727875959474386$. These are different physical locations. The true small plane sector coexists with large errors in the rest of the shell. The sharp working correction from the previous 702-vector and this new field are distinct states.

The new work comprised 15 complete working-mesh pairs, nine independent mesh evaluations and eight proposals. Exclusive elapsed times in seconds were .196071918 for mesh construction, 1.062579113 for the hard point and normal search, .205520209 for patch assembly, 169.748060620 for whole measurements, 5.774866381 for the sparse spatial derivatives, and 19.593752928 for the linear solves. Total new exclusive time was 196.580851169 seconds.
