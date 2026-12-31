# Contribute a check, response or correction

Anyone can flag an error in ScienceRecheck, supply an independent calculation, confirm a result or raise a new question. Authors can respond under the same finding ID. See our [charter](CHARTER.md). Please write contributions in English and preserve original source identifiers.

## Describe the test

Open an issue with a factual title. For an [existing finding](FINDINGS.md), include its ID. For a new question, identify the passage to check. Five items are enough to get started.

1. Reference, public link, version, PDF page and figure, table or equation number.
2. Specific question and reason for selecting the passage.
3. Method, inputs, units, assumptions and tools, including any use of AI.
4. Expected and observed results, uncertainty and an alternative explanation tested.
5. Proposed correction, effect on the conclusion and evidence that could change the assessment.

When comparing two texts or images, give both references and the exact pages. Examine captions, credits, cross-references and earlier versions. A missing citation in a caption alone does not establish plagiarism.

Issues are public. Keep personal information and confidential material out of them. Link to authorized, accessible sources. Describe verifiable observations, avoid speculation about people and disclose any relevant conflicts of interest.

## Correct the registry

When an objection changes a finding, make the correction visible in the record, the report and any summary that mentions it. Link the response and correction, explain the decision and preserve the date, ID and supporting reference in the history. If a disagreement remains open, document both interpretations and a test that could distinguish them.

For a pull request, edit the [TSV registry](audit/findings.tsv) and [report](REPORT.md). Keep existing IDs and assign a new ID to a different question. Rebuild both views from the repository root.

```bash
python3 audit/lookup.py --index
python3 audit/catalog.py
python3 verify.py
```

Include the changes to `FINDINGS.md` and `audit/findings.jsonl` in the pull request. Direct edits to these two files disappear the next time they are generated. For a changed calculation, include the inputs, results and command needed to reproduce it.

The repository uses the [MIT License](LICENSE). Contributions are submitted under the same license.

## Cite a result

Give the release, finding ID and file or equation under discussion. For example, “ScienceRecheck, The Dauxois collection, v0.1.0, JPO-01, Table 1, run 44, preliminary review.” Cite the underlying publication separately. A [citation file](CITATION.cff) describes the software and report package.

For a new release, update the version, status and documented counts together. Verify the source hashes where available. Run `python3 -B -m unittest discover -s tests -v` and `python3 -B verify.py --calculations` in the documented environment. Changes to reference data should explain which expectation changed and why.
