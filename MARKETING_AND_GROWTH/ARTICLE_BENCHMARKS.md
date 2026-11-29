# Draft article: What a memory benchmark can and cannot establish

*Draft for technical review. Not published.*

Agent-memory benchmarks often compress several systems into one number: what was stored, what retrieval found, what the reader saw, and how a judge graded the answer. Changing any one of those can change the result. A useful report makes each boundary visible.

In `strands-lancedb-memory`, the LongMemEval-S run indexed each complete conversation session as a memory. That held the input representation constant across LanceDB FTS, Strands FileMemoryStore, and Strands TestMemoryStore. We used 100 questions for development decisions and froze the selected FTS top-3 configuration before evaluating the remaining 400 questions. Every held-out answer and judgment is recorded; a script recomputes reported numbers and another checks artifact hashes.

On the 400 held-out questions, FTS answered 201 correctly, FileMemoryStore 186, and the no-memory arm 27. A paired analysis matters more than subtracting percentages: the two stores agreed on 165 correct questions; FTS alone was right on 36 and FileMemoryStore alone on 21. The exact two-sided McNemar p-value is 0.0627. That is **not** significant at 5%, and one setup cannot establish general store superiority.

The retrieval measurements tell another story. The FTS arm reached 95.25% evidence hit@3 against FileMemoryStore's 88.00%, but its AWS p50 search was 491.4 ms versus 59.2 ms for FileMemoryStore. These search paths are not identical implementations, and the timings do not include model generation. For a latency-sensitive application, the slower search matters even when evidence hit rate is higher. A real-user test should measure the user-visible end-to-end time and answer quality, not just one retrieval metric.

The same caution applies to scale. The prior 100k-row experiment bulk-seeded synthetic vectors and compared exact with IVF_FLAT search. Its index had a small p50 benefit at 100k but only 78.0% exact top-10 recall, so the package did not make that index the default. Bulk seeding says nothing about the public per-memory `add` rate. A new offline runner measures that path at 100 and 500 rows, along with persistence and tenant-scoped retrieval, and records raw timings. It is synthetic and single-host, not a production throughput guarantee.

There is one important missing dimension: Strands' model-driven fact extraction is not part of the main LongMemEval result. The project has a separate development ablation for extracted facts, but its extractor is not the production `ModelExtractor`. The benchmark demonstrates a particular whole-session memory pipeline. It does not answer whether automatically extracted facts will be accurate, timely, or helpful for real users.

My rule for publishing memory results is simple: name the data representation, split, reader, judge, retrieval limit, cost, latency scope, and uncertainty. Keep raw outputs and a runnable verifier. Then a developer can decide whether the result applies to their workload, and can challenge it without guessing what happened between the prompt and the headline number.
