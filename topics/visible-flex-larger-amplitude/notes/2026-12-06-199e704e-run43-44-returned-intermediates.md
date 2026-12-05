# Returned intermediate reports from Runs 43 and 44

At commit `08b83a158262bf6f43981a3f93e99982fcf3dd27`, each listed report matches both its bytes and its full SHA-256 in the preserved original summary. The two path stems in this directory are

- 43 = `run43-curved-fermi-phase-46158532048-1`
- 44 = `run44-shared-rim-phase-46160123014-1`

Append `-stage-NN-return.json` to the stem. Exact bytes remain in git, for example `git show 08b83a158262bf6f43981a3f93e99982fcf3dd27:topics/visible-flex-larger-amplitude/notes/STEM-stage-NN-return.json`. Use the following producer at its source commit with the original pinned environment, from the topic directory. Here D=scripts/resume_20261128, G=scripts/resume_20261126.

```sh
python -u "$D/bent_curved_fermi_phase.py" --params computations/bent-curved-fermi-phase-design-v1.json --geometry-source "$G/r757_curved_rectifying_closed_two_jets.py" --export-source "$D/closed_body_mesh_terminal.py" --out field
python -u "$D/bent_shared_rim_phase.py" --params computations/bent-shared-rim-phase-design-v1.json --geometry-source "$G/r763_translated_caps_and_shared_rim.py" --export-source "$D/closed_body_mesh_terminal.py" --out field
```

43: source `73efa30c280a446a9d35124215529000c351363e`, run/job 46158532048/141020420775. 44: source `1a80d6c01fcc0af7a602eddb2e4064fd1e2d71ff`, 46160123014/141025384632. Both jobs ended cancelled, after stages 00–10 and 00–02 respectively. Keep stems `.json` and `-summary.json` (environment, complete source/input identities, command, actual scalars and returns). Run63 and Run64 read those summaries. Winner reports 43/01,09 and 44/02 and final returned 43/10 remain. Later missing states have no inferred values.

|Run/stage|Bytes|Git blob|SHA-256|
|---|---:|---|---|
|43/00|11225|`31c9b6ccbc7d013c454ca117d5b1bb802be9192d`|`b69e053e33564cc1266a6d1f9c00acad00a1bf29e9d565ec7554fe00142acb93`|
|43/02|11237|`965808150ed2f74c3894a3009911b483a314c826`|`41df0fd5abf96262c4b8de9187758c814dbb8dd7519792b5083b609c357d70ea`|
|43/03|11280|`ded823eb67ac0e82f0ca0c0639b84453d225c28e`|`b0ec9acebfac26dc2ae2677563e355dc5e5f4baeb4739ea56bbff9bc675c40cd`|
|43/04|11285|`601595e28c2aeca80d73a838928ea60a780bd216`|`15899f5ef548c6ac99db586fb97dd0bcafd75fab3b288f30fff63236850354bd`|
|43/05|11267|`cf80a2995a5313809de760f1b96d9c1cca11e53a`|`3b79b88698552538d109c6bc55b1839b0507935490d220a218bd4633b4b210f5`|
|43/06|11282|`9185af7ac1b74ae15ff0566c4e54a0d6c970d16b`|`5b807ea255e8903f2212bb723e48c05f4ecdd45f5d293ffb7607cc1103dbc123`|
|43/07|11108|`3d8343301ee7ab62138ce12a552f7eb7802ebcd4`|`ea4bc3334ed29673413f6d2c89b0ba7edaad637a50deccbafeb0ee5aca7f2270`|
|43/08|11140|`3bce0547ed332382e9764a1c46175ca87adf688e`|`4699e1fe3cb73998aa63f70801b0c0491d4a6e8e13ae51c9fd166aab722b42a2`|
|44/00|7809|`ca15c40e33a73663dd51f048267c213c663d0a23`|`0eb470a50412f9adc355e4825d83510ddb1a61306807319df9c4977666a230f4`|
|44/01|7796|`8dcfa356fcc8dd2db91afb59d0b1d6be36f53be3`|`4c3bf955cdc0309980bb94581a650e4c39db708fa9622e09e6a456557864a8e0`|
