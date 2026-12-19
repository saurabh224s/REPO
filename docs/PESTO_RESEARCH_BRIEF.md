# Research Brief: PESTO — Learning Research Guidance from Scientific Papers

**Paper:** Yuxiao Qu, David Acuna, Jan Kautz, Ruslan Salakhutdinov and Aviral Kumar, “Training LLMs to Guide Research by Studying AI Research Papers” (9 December 2026), arXiv:2612.15445.

- [arXiv abstract and metadata](https://arxiv.org/abs/2612.15445)
- [PDF](https://arxiv.org/pdf/2612.15445)
- [Project website](https://cohenqu.github.io/pesto.github.io/)
- [Hugging Face collection](https://huggingface.co/collections/CMU-AIRe/pesto)

> This is an educational research brief. It is not the original paper, and PestoLab is a small transparent teaching implementation—not a reproduction of the authors' training pipeline or reported results.

## Concise summary

PESTO (Paper-Extracted Surrogate Task Optimization) trains a language model to give better research guidance by converting scientific papers into many focused tasks. Instead of asking a model to solve the entire research process in one opaque step, the approach extracts smaller decisions—such as identifying a gap, proposing a method, designing an experiment and interpreting results—and evaluates responses with criterion-level rubrics. The authors combine supervised fine-tuning (SFT) with rubric-guided reinforcement learning (RL).

The central insight is that scientific papers contain examples of research decisions and their outcomes. Turning those decisions into shorter, more directly assessable tasks provides a scalable source of supervision for research guidance.

## 1. Problem

Research is a sequence of linked decisions. A model might need to identify what is missing in prior work, choose a method, design a fair experiment and interpret results. Feedback on the final outcome is expensive and often does not reveal which intermediate decision was responsible for success or failure.

A single broad reward can also be too vague, while rigid hand-written rewards may overconstrain what a good research idea can look like. PESTO investigates whether paper-derived tasks and criterion-level rubrics can provide more useful supervision.

## 2. Contributions

1. **Paper-derived surrogate tasks:** convert scientific papers into focused research-decision questions and reference answers.
2. **Connected decision types:** organize tasks around transitions such as direction-to-idea, literature-to-gap, gap-to-method, method-to-experiment and result-to-analysis.
3. **Criterion-level rubrics:** assess multiple concrete aspects of a response and use the fraction of satisfied criteria as reward.
4. **Two-stage training:** apply SFT and then rubric-guided RL to a 27B-parameter model.
5. **Execution-grounded evaluation:** test not only answer quality but also whether proposed research directions lead to better implementations and experiments.

## 3. How the method works

At a conceptual level, the pipeline is:

1. Start with a scientific paper and identify its motivation, prior-work gap, method, experiments and findings.
2. Convert relevant transitions into focused prompts. For example: “Given this literature context, what gap is worth investigating?”
3. Produce a reference answer and a rubric that breaks quality into auditable criteria.
4. Train on question/reference-answer pairs using SFT.
5. Use a separate paper split for rubric-guided RL. Sample candidate responses, judge each against the rubric, and reward the fraction of criteria satisfied.
6. Evaluate on held-out paper-derived tasks and on settings where proposals must be implemented and tested.

In the reported RL setup, the authors use groups of eight sampled responses per question and normalize rewards within each group. The online reward judge is gpt-oss-20B; held-out evaluation uses Gemini 3.1 Pro Preview. The paper describes asynchronous CISPO for the RL stage.

### Beginner-friendly explanation

Imagine teaching a student to do research. Rather than grading only the final thesis, a teacher creates smaller exercises: find a missing piece in earlier work, suggest a solution, plan a fair test and explain what the results mean. Each exercise has a checklist of qualities. The student practices many such exercises and receives feedback on which checklist items were satisfied.

PESTO applies this idea to language-model training. The papers supply examples of research decisions; the rubrics make parts of those decisions easier to evaluate.

## 4. Reported results

The paper reports a Qwen3.6-27B model trained with SFT followed by rubric-guided RL. On held-out research-decision QA tasks, the mean rubric score rises from **41.02%** for the base model to **54.02%** for PESTO, a reported increase of 13.00 percentage points. The authors also report a PESTO score of 54.02% versus 48.75% for a compute-matched PaperGym-data RL baseline.

For fixed-objective proposal experiments, the paper reports:
- nanoGPT mean validation loss: 3.4431 to 3.2691;
- GRPO mean held-out accuracy: 38.23% to 45.80%;
- in an open-ended AI Engram extension case study, the best-of-eight PESTO trajectory has overall score 0.8396 versus 0.8137 for the reproduced adaptive baseline.

The paper also reports that two independent PhD-student evaluators preferred PESTO responses over base-model responses on 60.42% and 64.58% of their comparisons, respectively. These are study-specific results, not guarantees of general research quality.

## 5. Limitations and critical reading

- **Compute cost:** the main RL run used 10,000 optimizer updates and took approximately two weeks on 16 GPU nodes. This is far beyond a small local reproduction.
- **Rubric dependence:** a model can learn to satisfy visible criteria without necessarily producing genuinely correct, important or novel science. Rubric quality and coverage matter.
- **Judge dependence:** training rewards and some evaluations use model judges. Using a different held-out judge helps, but does not remove evaluator bias.
- **Limited ablations:** the authors state that compute constraints prevented full-scale ablations of some task-construction and rubric-refinement choices.
- **Proposal diversity evidence:** the paper describes qualitative evidence of broader exploration, while explicitly noting that sampled proposals do not establish population-level diversity or novelty relative to the literature.
- **Execution pipeline:** end-to-end proposal outcomes depend on the fixed implementer/selector and the tested codebase, not only on the advising model.
- **Reproducibility:** the paper gives substantial training and evaluation details, including model sizes, batch sizes, sampling, reward construction and compute. However, the arXiv metadata page does not itself link a complete official training-code repository. The project and model collection are linked above; check them for released artifacts before attempting reproduction.

## 6. Reproducibility and quality assessment

PESTO is a strong candidate because it presents a clear methodological contribution, evaluates multiple stages of research decision-making, compares against several training baselines and includes execution-grounded experiments. Its key reported result is not just a higher answer score: it tests whether the model's suggestions can improve downstream implementations.

Reproduction is nevertheless non-trivial. A faithful attempt would need the paper corpus and splits, extraction and rubric-generation prompts, base checkpoint, judge models, RL trainer and sufficient accelerator capacity. A small CPU project can demonstrate the task/rubric representation, but cannot validate the learned model or reproduce the published gains.

## 7. How this differs from papers already in this repository

The existing catalog covers retrieval-augmented generation, Self-RAG, RAPTOR, CRAG, Sentence-BERT, an agentic RAG survey and CASCADE. CASCADE and SkillForge focus on acquiring and reusing persistent executable skills. PESTO instead focuses on training research-guidance behavior from paper-derived, criterion-scored decision tasks. Both concern improving agents, but their primary mechanisms and educational implementations are different. PESTO therefore adds a genuinely distinct topic rather than duplicating the CASCADE entry.

## 8. Related project: PestoLab

PestoLab is a local, dependency-free Python teaching project. It loads small JSON research tasks, displays each task's stage and prompt, and scores a candidate response against explicit criterion-level required phrases. It makes the rubric mechanics visible and testable.

It deliberately does **not** extract training examples from PDFs, crawl papers, call an LLM or model judge, perform SFT/RL/CISPO, establish semantic correctness or reproduce the paper's dataset, model or benchmark results. Its score is a transparent phrase-coverage teaching signal. A response can receive a high score while being scientifically wrong, and synonyms can be missed. Use it to understand task decomposition and rubric bookkeeping, not as a research-quality evaluator.

## 9. References

1. Qu, Y., Acuna, D., Kautz, J., Salakhutdinov, R. and Kumar, A. (2026). “Training LLMs to Guide Research by Studying AI Research Papers.” arXiv:2612.15445. https://arxiv.org/abs/2612.15445
2. Project website: https://cohenqu.github.io/pesto.github.io/
3. Hugging Face collection: https://huggingface.co/collections/CMU-AIRe/pesto
