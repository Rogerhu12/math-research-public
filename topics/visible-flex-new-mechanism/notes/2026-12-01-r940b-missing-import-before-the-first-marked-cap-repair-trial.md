# R940B1. Missing numerical dependency before the cap-packet continuation

Public workflow [46598820064](https://github.com/Rogerhu12/math-research-public/actions/runs/46598820064), job [142474591884](https://github.com/Rogerhu12/math-research-public/actions/runs/46598820064/job/142474591884), ran at commit `93ecd4b5eec0e20824ac2dbaaaa9b77b1b167f80` from 07:29:55 through 07:30:22 UTC on 2026-12-01. The scientific entry stopped during module import. The marked-point reader imported the existing directed polynomial module, whose ground-state polynomial dependency imports `mpmath`. The workflow had installed NumPy and SciPy. The log reports `ModuleNotFoundError: No module named 'mpmath'` before entry into the scientific driver.

No new candidate was evaluated, no new update was accepted and no scientific artifact was produced. The repair adds `mpmath==1.3.0` to the workflow's installation command. The candidate definitions and the parent state from run 46592585446 are unchanged.
