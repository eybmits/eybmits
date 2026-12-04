# The arXiv research loop

This branch records short mathematical results in quantum computing and mathematics. A scheduled Codex research agent conducts three sessions a day at **08:00, 14:00 and 20:00 Europe/Berlin**. The first session opens a paper pool. Later sessions revisit the evidence, try another argument or take up the next question. The Python scripts handle discovery and slot selection. Reading, proof search, independent review and publication are tasks for the research agent.

## Open a session

From the `proofs-in-passing` branch, with Python 3.10+ and a local cache outside the checkout, run

```sh
python3 loop/open_run.py --cache ../arxiv-cache
```

This selects the most recent Berlin slot, including across daylight-saving changes. It prints the day's pool, shortlist and intended completion record. An existing `HHMM.md` means the session has finished. The manual [first run](runs/2026-12-04/pilot.md) has its own record. Before starting new work, fetch the branch, use a clean checkout, read prior slot records and search `results/` and `loop/runs/` for the paper ID and claim. The claim key is the version-independent paper ID together with the question or theorem and parameter range. A genuinely stronger statement can reopen a paper.

## Find papers and extract claims

1. Query the official arXiv Atom API for recent work on quantum algorithms, codes and fault tolerance, quantum information, combinatorics, algebra and number theory, logic and optimization. Sample historical months in parallel research areas. The daily target is 50–100 distinct papers. Versioned source URLs, dates, selection lanes and query counts go into `runs/YYYY-MM-DD/candidates.json`. Cross-listed papers count once. Metadata signals select reading material. A word such as “conjecture” can also occur in the abstract of a solution. [arXiv API](https://info.arxiv.org/help/api/index.html)
2. Read the actual statement, definitions and discussion in promising papers. Include both a recent and an archive candidate. Capture the precise question, quantifiers, source version and passage, known baseline and a first test. Classify each as an authors' conjecture, an authors' question or a theorem suggested by the reader. Scan later versions, citing work, alternative terminology and earlier equivalent theorems. Record the sources for closed or subsumed leads.
3. Maintain `shortlist.json` with the strongest sourced leads, their component scores and reasons. Score each on a 0–5 scale for importance, tractability within a session, verifiability and room for a contribution beyond known results. Research priority out of 100 equals **7 × importance + 5 × tractability + 5 × verifiability + 3 × novelty headroom**. Record any reason for choosing a lower-ranked lead. Refresh the shortlist when new evidence changes the order.

Daily pools are reused across slots. To add a lead from a reference or a new announcement, retain the original pool and record its versioned URL and discovery route in the shortlist. For explicit replay or a first intake with watchlist items, use `intake.py --date YYYY-MM-DD --cache PATH --output FILE` with optional repeated `--include ID`. The `--offline` flag reads previously cached Atom replies. The script spaces requests, retries transient failures and writes a finished snapshot atomically. During an upstream outage, record the failure and continue proof work from the latest dated pool.

## Prove and challenge

Start with the best one or two leads. Write the intended theorem before running experiments. Look for an extremal example, a counterexample and the simplest proof under the original assumptions. If the full conjecture resists, identify a meaningful subfamily, sharp bound or obstruction, and write its exact relationship to the original. Keep failed avenues and a specific next experiment in the slot record. When a lead stalls, switch to another viable candidate.

Have a second reviewer reconstruct the proof from the source definitions. Check boundary cases, changes in quantifiers and comparisons against the strongest earlier result. Prefer exact arithmetic and an independent computation when the problem permits. Run Lean for the general claim or a clearly identified lemma, pin the compiler and dependencies, and inspect the declarations' axioms. State exactly where the written argument bridges the formalization to the scientific claim.

## Publish and resume

Aim for one or two proved results per session. A result qualifies when its written proof is complete, the independent review finds no outstanding gap, and the comparison with prior work explains what the note adds. An explicitly identified corollary can qualify. Keep a merely rediscovered theorem, a numerical pattern or a proof gap in the research record. A session with no qualifying theorem may close with a tested obstruction and a concrete resumption point.

For each qualifying result, add a short English overview, a small proof PDF and its source under `results/`, alongside runnable checks and Lean files when available. Add one row to the branch's main table. Assign a separate, editorial **importance score out of 10** against the documented baseline. A score of 0 describes a restatement, 2 a narrow useful corollary, 4 a substantial family or improved bound, 6 a recognized problem resolved and 8–10 a result with broad consequences. State why the result deserves its score. Report the verification status independently. This distinction follows the public result format in [LAIF](https://github.com/ssenge/LAIF#score).

Finish `runs/YYYY-MM-DD/HHMM.md` with the examined claims, attempted approaches, review outcome, result links and next target. Stage only the intended changes. Push the record and any accepted result together to `proofs-in-passing` and verify the remote commit. If the remote has advanced, inspect its records for overlap and reconcile the changes before a fast-forward push. A retried session reuses the same slot and claim keys. A failed upload leaves the local commit ready to retry.
