# Selected AI Research Papers — Beginner's Reading List

This catalog emphasizes papers that explain useful, implementable ideas. Summaries below are original plain-language explanations, not substitutes for the papers.

## 1. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)

- **Authors:** Patrick Lewis et al.
- **Venue:** NeurIPS 2020
- **Paper:** https://arxiv.org/abs/2005.11401
- **Core idea:** Combine a retriever (which finds relevant documents) with a generator (which writes an answer using them).
- **Easy explanation:** Instead of asking an AI to answer only from what it memorized during training, first let it search a library, then give the useful pages to the AI.
- **How it works:** A query is encoded; a retriever selects passages from an external collection; a language generator conditions its answer on the question and retrieved evidence.
- **Why it matters:** It gives models access to domain-specific or updateable information and creates a path toward source-grounded answers.
- **Limitations:** Retrieval can return irrelevant passages; the generator can still misread or ignore evidence. The original architecture is more sophisticated than this repository's TF-IDF baseline.
- **Project connection:** PaperLens implements the basic retrieve-then-answer workflow.

## 2. Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection (2023)

- **Authors:** Akari Asai et al.
- **Paper:** https://arxiv.org/abs/2310.11511
- **Core idea:** Train a model to decide when retrieval is needed and to critique retrieved evidence and generated responses.
- **Easy explanation:** The AI does not search automatically for every question. It learns to ask: "Do I need sources? Is this source useful? Does my answer match the evidence?"
- **How it works:** The approach uses reflection tokens to represent retrieval decisions, relevance, support, and critique, and trains the model to use them.
- **Why it matters:** It treats retrieval and self-checking as part of the reasoning workflow.
- **Limitations:** It requires specialized training and is not simply a prompt that can be copied into any model.
- **Project connection:** PaperLens shows retrieved evidence for human review; it does not implement Self-RAG training or reflection tokens.

## 3. RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval (2024)

- **Authors:** Parth Sarthi et al.
- **Paper:** https://arxiv.org/abs/2401.18059
- **Core idea:** Organize long documents into a tree of summaries at different levels of detail, then retrieve from the level that best matches the question.
- **Easy explanation:** A book can be searched using individual paragraphs, chapter summaries, or a summary of the whole book. Different questions need different levels.
- **How it works:** Embed text chunks, cluster semantically related chunks, summarize clusters, and repeat to create a hierarchical tree. Retrieval can use both leaf chunks and summary nodes.
- **Why it matters:** It can help with questions that require combining information spread across long documents.
- **Limitations:** Building and maintaining the tree adds complexity and may introduce summary omissions.
- **Project connection:** A future PaperLens extension could add hierarchical summaries. Current PaperLens uses flat chunks.

## 4. Corrective Retrieval Augmented Generation (CRAG, 2024)

- **Authors:** Shi-Qi Yan et al.
- **Paper:** https://arxiv.org/abs/2401.15884
- **Core idea:** Evaluate whether retrieved documents are useful and take corrective steps if retrieval quality is poor.
- **Easy explanation:** A search result should not be trusted just because it appeared first. Check whether it really answers the question; if not, search again or use another source.
- **How it works:** A retrieval evaluator estimates document quality and triggers different knowledge-refinement or retrieval actions depending on the assessment.
- **Why it matters:** It focuses on a common failure point: bad evidence leads to bad answers.
- **Limitations:** Evaluation and corrective retrieval add latency and system complexity; quality depends on the evaluator and available sources.
- **Project connection:** PaperLens exposes ranked passages and similarity scores, making weak retrieval visible. It does not implement CRAG's evaluator.

## 5. Agentic RAG: Data-Centric Perspectives (2026 survey)

- **Authors:** Jingwen Deng, Jihao Huang, Zhen Hao Wong, Hao Liang, Quanqing Xu, Bin Cui, Wentao Zhang.
- **Venue:** Findings of ACL 2026.
- **Paper:** https://aclanthology.org/2026.findings-acl.78/
- **Core idea:** Study how data quality, data organization, and data management shape agentic RAG systems.
- **Easy explanation:** An AI research helper may need to break a big question into smaller questions, search more than once, and improve its evidence. The quality and organization of the knowledge base strongly affect whether this works.
- **How it works:** The survey organizes agentic RAG research around data-centric perspectives and discusses how agents use iterative retrieval rather than a single fixed search.
- **Why it matters:** It highlights that better models alone do not solve retrieval problems; the underlying data pipeline matters.
- **Limitations:** A survey synthesizes existing work rather than introducing one single runnable algorithm. Check the paper for its exact taxonomy and scope.
- **Project connection:** PaperLens is a simple single-pass baseline. An agentic extension could decompose questions and iteratively retrieve evidence.

## Suggested reading order

1. Read Lewis et al. first to understand the RAG pattern.
2. Read CRAG to understand why retrieval quality checks matter.
3. Read Self-RAG to understand adaptive retrieval and critique.
4. Read RAPTOR to understand long-document organization.
5. Read the 2026 survey to explore agentic and data-centric directions.

## How to read a research paper

1. Read the title and abstract.
2. Identify the problem and why it matters.
3. Read the introduction for the authors' contributions.
4. Study the architecture figure before reading every equation.
5. Read the experiment setup and compare against baselines.
6. Check limitations and failure cases.
7. Ask whether the paper's claims are supported by its experiments.
8. Reproduce a small part before attempting the complete method.

## Citation and reuse note

Links point to publisher or author-hosted paper pages. This repository contains summaries written for learning; it does not redistribute the full papers. Always check the paper's license before reusing figures, tables, or full text.


## 6. Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks (2019)

- **Authors:** Nils Reimers and Iryna Gurevych.
- **Paper:** https://arxiv.org/abs/1908.10084
- **Core idea:** Fine-tune BERT-style models to produce sentence embeddings that can be compared efficiently using cosine similarity.
- **Easy explanation:** Convert each sentence into a numeric fingerprint that captures meaning. Sentences with similar meanings should have fingerprints close to each other.
- **How it works:** Siamese and triplet network structures train sentence representations so semantically related texts are close in vector space.
- **Why it matters:** Sentence embeddings make semantic search practical without comparing every query against every document with a large cross-attention model.
- **Limitations:** Embedding quality depends on the training objective, model, domain, language, and query/document task. Similarity is not the same as factual relevance.
- **Project connection:** PaperLens uses a pretrained Sentence Transformers model for optional dense retrieval.


## 7. Cumulative agentic skill creation through autonomous development and evolution (2026)

- **Authors:** Xu Huang, Junwu Chen, Yuxing Fei, Zhuohan Li, Philippe Schwaller and Gerbrand Ceder.
- **Venue:** *Nature Machine Intelligence*, volume 8 (December 2026), pages 1912–1926; published online 16 December 2026.
- **Paper:** https://doi.org/10.1038/s42256-026-01350-5
- **Preprint:** https://arxiv.org/abs/2512.23880
- **Code:** https://github.com/CederGroupHub/CASCADE
- **Core idea:** Move beyond fixed tool use toward agents that acquire, refine, store and reuse executable skills across tasks.
- **Easy explanation:** Instead of solving every new problem from scratch, an AI should remember a useful procedure, check whether it worked, improve it, and reuse it next time.
- **How it works:** CASCADE uses an Orchestrator, persistent session and consolidated memory, a SimpleSolver for straightforward tasks, and a multi-agent DeepSolver with research, execution, debugging and output-processing roles. Continuous learning and self-reflection support skill acquisition.
- **Results:** The publisher abstract reports a 94.5% success rate on SciSkillBench for GPT-5 without memory, compared with 85.3% for Codex and 82.8% for OpenClaw with the same LLM backbone. It also reports cross-model reuse in which GPT-4.1-mini improves from 72.8% to 96.6% when retrieving skills built by GPT-5. These figures are specific to the authors' benchmark and experimental setup.
- **Why it matters:** It studies how agent capabilities can accumulate over time, not just how an agent calls a fixed tool list.
- **Limitations:** The benchmark focuses on materials science and chemistry; results depend on model backbones, tool access and infrastructure. Stored skills can be stale or unsafe and need validation. A public code repository does not remove the substantial setup required for full reproduction.
- **Project connection:** [SkillForge](../docs/SKILLFORGE_GUIDE.md) is a safe local teaching prototype for persistent skill metadata, retrieval, execution of allowlisted actions and outcome tracking. It does not reproduce CASCADE, use LLM agents, or claim SciSkillBench performance.
- **Data and software:** https://doi.org/10.6084/m9.figshare.30924998 and https://doi.org/10.5281/zenodo.23485029


## 8. Training LLMs to Guide Research by Studying AI Research Papers (PESTO, 2026)

- **Authors:** Yuxiao Qu, David Acuna, Jan Kautz, Ruslan Salakhutdinov and Aviral Kumar.
- **Venue:** arXiv preprint, arXiv:2612.15445; submitted 9 December 2026.
- **Paper:** https://arxiv.org/abs/2612.15445
- **Project:** https://cohenqu.github.io/pesto.github.io/
- **Model collection:** https://huggingface.co/collections/CMU-AIRe/pesto
- **Core idea:** Turn research decisions found in scientific papers into focused surrogate tasks and evaluate model responses with criterion-level rubrics; train with supervised fine-tuning followed by rubric-guided reinforcement learning.
- **Easy explanation:** Teach a model research one small decision at a time—find a gap, suggest a method, plan a test, interpret results—and score each answer against a checklist.
- **How it works:** Extract paper-derived question/reference-answer tasks, create rubrics, perform SFT on one paper split and rubric-guided RL on a separate split. Rewards are based on the fraction of rubric criteria satisfied.
- **Results:** The paper reports mean held-out rubric score increasing from 41.02% for Qwen3.6-27B base to 54.02% for PESTO. It also reports better outcomes in fixed-objective proposal experiments and an open-ended AI Engram extension case study. These are results under the paper's protocols, not general guarantees.
- **Limitations:** The main RL run used 10,000 optimizer updates and approximately two weeks on 16 GPU nodes. Rubric quality and model judges can bias evaluation; compute limits constrained some ablations. Sampled proposals do not establish population-level novelty. The arXiv metadata page does not itself provide a complete official training-code repository link.
- **Project connection:** [PestoLab](../docs/PESTOLAB_GUIDE.md) demonstrates focused research tasks and criterion-level scoring using local JSON and deterministic phrase matching. It does not train a model, use LLM judges, or reproduce the reported results.
- **Full explanation:** [PESTO research brief](../docs/PESTO_RESEARCH_BRIEF.md).

