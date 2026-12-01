---
abbreviations:
  AI: Artificial Intelligence
  ML: Machine Learning
  LLM: Large Language Model
  GPU: Graphics Processing Unit
  OSI: Open Source Initiative
  API: Application Programming Interface
---
 
# Reproducibility in AI
 
AI and ML research is computational from end to end. In principle, that should make it easy to reproduce: the "laboratory" is a computer, and every input, instruction and output can be stored digitally. In practice, however, AI research has its own reproducibility crisis. Only part of AI research reproduces, the documentation behind results is often incomplete, and many systems described as "open" do not release enough for anyone to check their claims.
 
This chapter is for researchers who build, train, evaluate or create AI systems. It does not repeat the general case for reproducible research, which is covered in [Overview of Reproducible Research](https://book.the-turing-way.org/reproducible-research/overview) in The Turing Way. Instead it focuses on what is specific to AI:
 
- the evidence on how reproducible AI research is
- the sources of irreproducibility that are particular to ML experiments
- how "openness" in AI relates to reproducibility, and how to tell real openness from open-washing
- examples of reproducible practice, and practical steps you can take in your own work
  
## Terminology: what are we reproducing?
 
The words *reproducible* and *replicable* can sometimes be used in contradictory ways across fields. Some communities use the two words interchangeably. Others use them for different things, but disagree on which word means "same data and same code, same result" and which means "new data or new methods, same finding" (Barba, 2018). The Turing Way's own definitions are set out in [Definitions of reproducibility](https://book.the-turing-way.org/reproducible-research/overview/overview-definitions) in The Turing Way, and we follow them here.
 
For AI work, it helps to be more precise about **what was shared** and **what was reproduced**. Gundersen et al. (2023) distinguish four types of reproducibility study, based on the documentation the original authors shared:
 
| Type | What the original authors shared |
| --- | --- |
| R1 Description | Text only (for example, the paper) |
| R2 Code | Text and code |
| R3 Data | Text and data |
| R4 Experiment | Text, code and data |
 
They also describe three *degrees* of reproducibility, from strictest to loosest (Gundersen et al., 2023):
 
- **Outcome reproducibility:** the reproduced experiment produces the same outputs, for example the same predicted label for every test example.
- **Analysis reproducibility:** the outputs may differ, but the same analysis leads to the same conclusion.
- **Interpretation reproducibility:** a different analysis, possibly of different outputs, still supports the original conclusion.
This vocabulary is useful because "we could not reproduce the paper" can mean very different things. Retraining a large neural network almost never gives bit-identical weights, so outcome reproducibility is often out of reach. Analysis and interpretation reproducibility are usually what matters for scientific claims. They are also what you should design your experiments and documentation to support.
 
## How reproducible is AI research?
 
Several studies have tried to measure this directly:
 
- Gundersen and Kjensmo (2018) surveyed 400 papers from the IJCAI and AAAI conferences. None documented all the variables needed for reproducibility, and on average only 20–30% of the relevant variables were documented. The outputs of the original experiments were shared in only about 4% of AI studies (Gundersen et al., 2023), so outcome reproducibility cannot even be checked for most work.
- Attempts to independently reimplement 255 ML papers succeeded for about 63.5% of them (Raff, 2019, as reported in Gundersen et al. (2025)).
- Gundersen et al. (2025) attempted to reproduce 30 highly cited AI studies. Eight could not be attempted because the data or hardware they needed was practically impossible to obtain. Of the rest, about half were reproduced fully or partly. The clearest predictor of success was sharing: 86% of studies that shared both code and data were fully or partly reproduced, compared with 33% of those that shared only data. Poor data documentation was linked to failure, but, surprisingly, the quality of code documentation was not, provided the code was shared at all.
- Small implementation details can change results dramatically. In one experiment, 16 identical training runs of the same deep learning model gave test accuracies ranging from 9% to 99%. A survey in the same study found that 84% of practitioners were unsure or unaware of the variance introduced by implementation (Pham et al., 2020, as reported in Gundersen et al. (2023)).
The message for researchers is encouraging as well as sobering. Sharing code and data is the single most effective thing you can do, and it works even when the code is not perfectly polished (Gundersen et al., 2025).
 
## Why AI experiments are hard to reproduce
 
ML experiments involve many design decisions, some made actively and some passively, which can change the conclusions. Gundersen et al. (2023) identify 41 such decisions and group them into six factors:
 
| Factor | What it covers | Examples |
| --- | --- | --- |
| Study design | The overall plan for testing a hypothesis | Choosing metrics, datasets or baselines that do not match the research question |
| Algorithmic | Randomness built into learning algorithms | Random weight initialisation, dropout, data shuffling, batch ordering, hyperparameter search method |
| Implementation | The software and hardware the experiment runs on | Random seeds, library versions, non-deterministic GPU operations, floating-point precision |
| Observation | The data and how it is prepared | Data leakage between training and test sets, preprocessing choices, dataset versions |
| Evaluation | How outputs are measured and compared | Single runs instead of repeated runs, missing error estimates, inappropriate statistical tests |
| Documentation | What is reported | Missing hyperparameters, undocumented data processing, unreported compute |
 
A few of these deserve special attention because they surprise many researchers.
 
**Sharing code is necessary but not sufficient.** A common misconception is that publishing the code guarantees reproducibility. Non-deterministic training, differences in software and hardware, preprocessing choices and optimisers can all mean that the same code gives different results (Han, 2025).
 
**Fixing the random seed does not make a result robust.** A fixed seed makes a run repeatable, but rerunning it only reproduces the same draw. Instead, repeat the experiment with several *different* seeds and report the mean and spread, such as a standard deviation or confidence interval (Gundersen et al., 2023). Five runs or fewer can give misleading results (Henderson et al., 2018), so use more where you can, choosing the number with a power analysis (Colas et al., 2018) or, where runs are expensive, reporting interval estimates (Agarwal et al., 2021). Also vary the data split and hyperparameters, which can matter more than the seed (Bouthillier et al., 2021).
 
**Hardware and parallelism introduce their own randomness.** GPU acceleration, parallel computation and floating-point precision limits can change results between runs, even when the model design is mathematically deterministic (Han, 2025). Deterministic GPU settings can give repeatable results on one device that still differ on another device (Nagarajan et al., 2019, as reported in Gundersen et al. (2023)). Reproducibility checklists tend to focus on software, but non-determinism has to be controlled at every level of the technical stack (Gundersen et al., 2023).
 
**Scale is a barrier in itself.** Some experiments cannot be repeated by anyone without comparable data or computing resources (Gundersen et al., 2025). Training or even running large models requires infrastructure that most research groups do not have. Releasing model weights does not help much if few people can afford to run them (Solaiman et al., 2025).
 
## Openness and reproducibility in AI
 
For traditional software, "open source" has a well-understood meaning: the source code is released under a licence approved by the Open Source Initiative (OSI). AI systems are made of many more parts: training data, data processing code, training code, model weights, evaluation code, documentation, and the computing infrastructure needed to run them. Definitions of open source software do not translate easily to these systems (François et al., 2026).
 
This matters for reproducibility, because what you can verify depends on which parts are released. A model whose weights are downloadable can be studied and fine-tuned. But if its training data and training code are not released, nobody can check how it was built or reproduce its training.
 
### Open-washing
 
Many models are promoted as "open source" while releasing only a fraction of their components. This practice is known as open-washing (White et al., 2024; Liesenfeld and Dingemanse, 2024). Widder et al. (2024) argue that claims about "open" AI are often imprecise, focus on a single stage of the AI life cycle, and overlook how concentrated large-scale AI development is. They identify three things that genuinely open AI can offer: transparency, reusability and extensibility. They also caution that openness alone does not shift the concentration of power in the AI sector.
 
For reproducibility, the most important point is this: **without open training data, a model's training cannot be reproduced or scrutinised.** When you assess whether a system supports reproducible research, look at the data first.
 
### The European Open Source AI Index
 
The [European Open Source AI Index](https://osai-index.eu/) (OSAI Index) is a community-driven, evidence-based tool for checking openness claims. It is hosted at the Centre for Language and Speech Technology, Radboud University, and builds on earlier academic work tracking the openness of instruction-tuned text generators (Liesenfeld et al., 2023; Liesenfeld and Dingemanse, 2024). Its aims include countering open-washing and giving credit to providers who are genuinely open. The index covers models that generate text, images, code, video, and audio. Its underlying database is openly maintained on [Codeberg](https://codeberg.org/AI-technology-assessment/main-database), and researchers can contribute to it.
 
The index rates each model on 14 dimensions, grouped into three areas (European Open Source AI Index, 2026):
 
| Area | Dimensions |
| --- | --- |
| Availability | Base model data, end user model data, base model weights, end user model weights, training code |
| Documentation | Code documentation, hardware architecture, preprint, peer-reviewed paper, model card, datasheet |
| Access | Package, API and meta prompts, licences |
 
Separating the *base model* from the *end user model* matters. Many models are pretrained on one dataset and then instruction-tuned on another, and a provider may be open about one stage but not the other.
 
The index also shows how far apart two "open source" models can be. Its comparison of BloomZ and Llama 3.1, both described by their makers as open source, found that BloomZ documents its training data in detail. BloomZ also releases its source code under Apache 2.0 and comes with multiple preprints, peer-reviewed papers, a model card and a datasheet. Llama 3.1 gives only a vague description of its pretraining data, discloses nothing about its instruction-tuning data, and releases no training code. Its weights are released under a bespoke community licence after a consent step. The index concludes that Llama 3.1 is at best "open weights" (European Open Source AI Index, 2026).
 
## Examples of reproducible practice
 
**EleutherAI: science in the open.** EleutherAI began in 2020 as a volunteer effort to build a publicly available replication of GPT-3. It then went further than releasing results at the end: it carries out its research in public, so anyone can follow and contribute at every stage (Phang et al., 2022). Its work produced openly released language models, The Pile training dataset and the LM Evaluation Harness, a widely used toolkit for evaluating language models (Phang et al., 2022). Shared datasets and shared evaluation tools are themselves important infrastructure for reproducibility, because they let different groups compare results on the same basis.
 
**Conference reproducibility programmes.** In 2019, NeurIPS introduced a reproducibility programme with three parts: a code submission policy, a community-wide reproducibility challenge, and an ML reproducibility checklist as part of paper submission (Pineau et al., 2021). The share of authors voluntarily submitting code rose from under 50% to nearly 75% (Pineau et al., 2021). Reproducibility checklists have since been adopted at most major ML and AI conferences. Related measures include datasheets for datasets, reproducibility challenges, and registered reports in some journals (Gundersen et al., 2023).
 
**Applied AI in health.** In biomedical research, AI models inform decisions about diagnosis, drug development and patient care, so irreproducible results can cause real harm (Han, 2025). For digital tools that predict outbreaks of climate-sensitive infectious diseases, Phung et al. (2025) recommend openly releasing the study design, outputs and guidance documents. They suggest depositing the modelling software on a version control platform to make the tools more useful and reproducible, particularly in low- and middle-income countries.
 
## A checklist for reproducible AI research
 
- **State your hypothesis and analysis plan** before you run experiments, and make sure your metrics, datasets and baselines actually test it. Consider a registered report where your venue offers one.
- **Version everything:** code, data, configuration files and software environments. See [Version Control](https://book.the-turing-way.org/reproducible-research/vcs) and [Reproducible Environments](https://book.the-turing-way.org/reproducible-research/renv) in The Turing Way.
- **Prevent data leakage** by splitting your data before any feature selection, normalisation or other step that learns from the data (Han, 2025).
- **Record seeds and run several of them.** Report the mean and variation across runs, not a single best run (Gundersen et al., 2023).
- **Log your hardware and determinism settings**, including GPU type, numerical precision and any non-deterministic operations you could not control.
- **Check for benchmark contamination.** Remove training documents that overlap with your test sets, and evaluate on data created after your training data was collected (Hu et al., 2024; Abdin et al., 2024).
- **Track the compute you use.** It helps others judge whether they can reproduce your work, and it supports reporting of environmental impact.
## Summary
 
- AI research is computational, yet much of it does not reproduce, mainly because of incomplete documentation and unshared code and data.
- Be precise about what was shared (R1–R4) and what degree of reproducibility you are aiming for (outcome, analysis or interpretation).
- Randomness in algorithms, software and hardware means you should report variation across runs and document your full technical stack.
- "Open" AI is a spectrum. Use tools such as the European Open Source AI Index to check claims, and remember that open training data is essential for reproducibility.
- Sharing code and data is the most effective step you can take, even if your code is not perfect.
## Further Resources
 
- [European Open Source AI Index](https://osai-index.eu/): database of openness assessments for generative AI models
- [Model Openness Tool](https://isitopen.ai/): a self-assessment tool based on the Model Openness Framework
- [ML Reproducibility Challenge](https://reproml.org/): a community challenge to reproduce papers from major ML conferences
- [Overview of Reproducible Research](https://book.the-turing-way.org/reproducible-research/overview): The Turing Way's overview of reproducible research
  
## References
 
1. Abdin, Aneja, Behl, Bubeck et al. (2024). Phi-4 Technical Report. *arXiv preprint arXiv:2412.08905*. https://doi.org/10.48550/arXiv.2412.08905
 
1. Agarwal, Schwarzer, Castro, Courville and Bellemare (2021). Deep Reinforcement Learning at the Edge of the Statistical Precipice. *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)*. https://doi.org/10.48550/arXiv.2108.13264
 
1. Barba (2018). Terminologies for Reproducible Research. *arXiv preprint arXiv:1802.03311*. https://doi.org/10.48550/arXiv.1802.03311
 
1. Bouthillier, Delaunay, Bronzi, Trofimov, Nichyporuk, Szeto, Sepah, Raff, Madan, Voleti, Kahou, Michalski, Serdyuk, Arbel, Pal, Varoquaux and Vincent (2021). Accounting for Variance in Machine Learning Benchmarks. *Proceedings of Machine Learning and Systems 3 (MLSys 2021)*. https://doi.org/10.48550/arXiv.2103.03098
 
1. Colas, Sigaud and Oudeyer (2018). How Many Random Seeds? Statistical Power Analysis in Deep Reinforcement Learning Experiments. *arXiv preprint arXiv:1806.08295*. https://doi.org/10.48550/arXiv.1806.08295
 
1. European Open Source AI Index (2026). European Open Source AI Index. *https://osai-index.eu/*. Centre for Language and Speech Technology, Radboud University.
 
1. François, Basdevant, Storchan, Bankston, Bdeir, Behlendorf, Debbah, Kapoor, LeCun, Surman, King-Turvey, Lambert, Maffulli, Marda, Shivkumar and Tunney (2026). Unpacking Open Source Artificial Intelligence: Toward a Framework for Openness in Foundation Models. *Communications of the ACM*, 69(8). https://doi.org/10.1145/3778264
 
1. Gundersen and Kjensmo (2018). State of the Art: Reproducibility in Artificial Intelligence. *Proceedings of the Thirty-Second AAAI Conference on Artificial Intelligence (AAAI-18)*. https://doi.org/10.1609/aaai.v32i1.11503
 
1. Gundersen, Coakley, Kirkpatrick and Gil (2023). Sources of Irreproducibility in Machine Learning: A Review. *arXiv preprint arXiv:2204.07610*. https://doi.org/10.48550/arXiv.2204.07610
 
1. Gundersen, Cappelen, Mølnå and Nilsen (2025). The Unreasonable Effectiveness of Open Science in AI: A Replication Study. *Proceedings of the AAAI Conference on Artificial Intelligence*. https://doi.org/10.48550/arXiv.2412.17859
 
1. Han (2025). Challenges of reproducible AI in biomedical data science. *BMC Medical Genomics*, 18, 8. https://doi.org/10.1186/s12920-024-02072-6
 
1. Henderson, Islam, Bachman, Pineau, Precup and Meger (2018). Deep Reinforcement Learning That Matters. *Proceedings of the AAAI Conference on Artificial Intelligence*, 32(1). https://doi.org/10.1609/aaai.v32i1.11694
 
1. Hu, Song, Deng, Wang, Chen, Zhou et al. (2024). YuLan-Mini: An Open Data-efficient Language Model. *arXiv preprint arXiv:2412.17743*. https://doi.org/10.48550/arXiv.2412.17743
 
1. Liesenfeld and Dingemanse (2024). Rethinking open source generative AI: open-washing and the EU AI Act. *Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT '24)*. https://doi.org/10.1145/3630106.3659005
 
1. Liesenfeld, Lopez and Dingemanse (2023). Opening up ChatGPT: Tracking openness, transparency, and accountability in instruction-tuned text generators. *Proceedings of the 5th International Conference on Conversational User Interfaces (CUI '23)*. https://doi.org/10.1145/3571884.3604316
 
1. Phang, Bradley, Gao, Castricato and Biderman (2022). EleutherAI: Going Beyond "Open Science" to "Science in the Open". *arXiv preprint arXiv:2210.06413*. https://doi.org/10.48550/arXiv.2210.06413
 
1. Phung, Colón-González, Weinberger et al. (2025). Advancing adoptability and sustainability of digital prediction tools for climate-sensitive infectious disease prevention and control. *Nature Communications*, 16. https://doi.org/10.1038/s41467-025-56826-6
 
1. Pineau, Vincent-Lamarre, Sinha, Larivière, Beygelzimer, d'Alché-Buc, Fox and Larochelle (2021). Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program). *Journal of Machine Learning Research*, 22(164), 1–20.
 
1. Solaiman, Bommasani, Hendrycks, Herbert-Voss, Jernite, Skowron and Trask (2025). Beyond Release: Access Considerations for Generative AI Systems. *arXiv preprint arXiv:2502.16701*. https://doi.org/10.48550/arXiv.2502.16701
 
1. White, Haddad, Osborne, Liu, Abdelmonsef, Varghese and Le Hors (2024). The Model Openness Framework: Promoting Completeness and Openness for Reproducibility, Transparency, and Usability in Artificial Intelligence. *arXiv preprint arXiv:2403.13784*. https://doi.org/10.48550/arXiv.2403.13784
 
1. Widder, Whittaker and West (2024). Why 'open' AI systems are actually closed, and why this matters. *Nature*, 635, 827–833. https://doi.org/10.1038/s41586-024-08141-1
 
