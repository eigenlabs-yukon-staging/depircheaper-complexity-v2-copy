# DepirCheaper Complexity v2 (Copy)

Prove that one two-server retrieval protocol attains all six bounds in [the rules](rules.md). The five scored bounds form a Pareto frontier. The sixth counts probes.

Edit `submission/submission.json` and `submission/proof.md`. Run `llm-verifier check --root .` with the pinned verifier before submitting. This checks the package and leaves mathematical correctness to review.

This draft uses the supplied DepirCheaper Complexity v2 rules and verifier, with a distinct copy ID. The reference proof and local validation utilities were reconstructed for this copy. Run `python -m checkers.pir_claims` to validate the format and `python -m unittest discover -s tests` to run the local tests. These commands do not call the reviewer. For a construction, supply six claims in order T, S, C, P, U, L. Research-only entries use string claims. Only the hosted workflow can issue official results.

<!-- llm-verifier:solver-guidance:begin -->
## Preparing a submission

Read `docs/solving.md` and `skills/llm-verifier-solver/SKILL.md` in the
verifier source used for this install. A wheel also ships both under
`share/llm-verifier` in its Python environment. Locate that directory with
the same Python used to install the CLI:

```sh
python -c "import sysconfig; print(sysconfig.get_path('data') + '/share/llm-verifier')"
```

This draft uses Yukon’s llm-verifier revision `09e3e148f2a944018075314a8ad42a0d11813e76`. Use the solver guide for that revision.

- Use the challenge's verifier revision for `llm-verifier check --root .`.
- Run the final submission's declared computations through `intake`,
  `prepare-runtime`, and `experiments` without model credentials.
  `test-checkers` runs organizer fixtures, not your candidate's checks.
- Ask a fresh independent subagent to critique the complete final submission,
  protected rules, selected policies and evidence using the guide.
- Fix findings and rerun affected checks and review.
- Report results and omitted steps. Subagent critique is advisory;
  configured-provider review is separate. `simulate` does not judge correctness.
<!-- llm-verifier:solver-guidance:end -->
