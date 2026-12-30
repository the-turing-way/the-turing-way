---
abbreviations:
  AI: Artificial Intelligence
  ML: Machine Learning
  LLM: Large Language Model
  GPU: Graphics Processing Unit
  OSI: Open Source Initiative
  API: Application Programming Interface
---

# Model Openness
 
Many AI models described as "open" release only some of the components needed to check their claims (see [Reproducibility in AI](reproducibility-in-ai.md)). The Model Openness Framework (MOF) (White et al., 2024) gives you a way to describe exactly how complete and open a model release is. This subchapter summarises the framework and shows how to check your own work against it, whether you **release** models or **use** other people's.
 
## The framework
 
The MOF was developed with the Generative AI Commons at the LF AI & Data Foundation. It classifies ML models by two properties (White et al., 2024):
 
- **Completeness:** which components of the model development process have been released
- **Openness:** whether each released component uses an appropriate open licence
It evaluates what has been released, not how the model was built (White et al., 2024). A release can therefore reach a high class while the research behind it is weak. For example, a group could release its training data, code, weights and checkpoints under open licences, reaching Class I. Yet its test set might overlap its training data, its headline result might come from a single lucky seed, and its code might only run with library versions it never recorded. The release would be fully open, but its results would still not reproduce. Openness does make such problems easier for others to find, so use the MOF alongside good research practice, such as the checklist in [Reproducibility in AI](reproducibility-in-ai.md), not instead of it.
 
### The three classes
 
Each class builds on the one below it (White et al., 2024):
 
| Class | Adds | Enables |
| --- | --- | --- |
| III: Open Model | Model architecture, final model parameters, technical report, evaluation results, model card, data card | Using and building on the model, but not reproducing it |
| II: Open Tooling | Training, inference and evaluation code, evaluation data, supporting libraries and tools | Rerunning evaluations and testing the producer's claims |
| I: Open Science | Research paper, training datasets, data preprocessing code, intermediate checkpoints | End-to-end transparency and full reproduction |
 
If any Class III component is missing or not openly licensed, the release is not open under the MOF. For research whose conclusions depend on how a model was trained, aim for Class I. It is the only class that provides text, code and data together, which is the strongest predictor of whether AI research can be reproduced (Gundersen et al., 2025).
 
### Licensing the components
 
The MOF names 17 components, and expects each type of content to carry its own kind of open licence (White et al., 2024):
 
| Content type | Examples | Accepted licences |
| --- | --- | --- |
| Code | Architecture, training, inference, evaluation and preprocessing code; supporting libraries | OSI-approved |
| Model parameters | Final and intermediate checkpoints | Open data licences (preferred: CDLA-Permissive-2.0) or OSI-approved |
| Data | Evaluation data, model metadata | Open data licences (preferred: CDLA-Permissive-2.0) |
| Training datasets | Pretraining and fine-tuning data | Any licence, but the data must be released |
| Documentation | Technical report, research paper, model card, data card, evaluation results | Open content licences (preferred: CC-BY-4.0) |
 
Two rules often catch researchers out:
 
- **Weights are data, not software.** The MOF recommends an open data licence for model parameters, kept in separate files from the architecture code.
- **Licences with use restrictions do not count as open**, even when they are described as open.
> **Responsible AI Licences and the MOF.** The Turing Way's subchapter on [licensing machine learning models](https://book.the-turing-way.org/reproducible-research/licensing/licensing-ml) describes Responsible AI Licences, which add ethics-informed restrictions on use. These can be a deliberate and legitimate choice, but under the MOF such a component does not count as open. If you choose one, describe your release accurately, for example as "open weights under a responsible-use licence".
 
## How to check your work
 
The [Model Openness Tool (MOT)](https://isitopen.ai/) is the MOF's reference implementation, maintained by the Generative AI Commons, which enables researchers to assess what class their project falls under. You can browse a catalogue of registered models, evaluate your own model by choosing a licence for each component, and submit it to the catalogue. The MOT can also generate a `MOF.JSON` file listing your components and their licences, and a badge for your repository (White et al., 2024).
 
The MOF relies on self-reporting, so you are responsible for the accuracy of your claims (White et al., 2024). To prepare an accurate assessment, work through these steps during your project, not just at release:
 
1. **Make an inventory** of every artefact: data, code, documentation, checkpoints, logs and tools, with their locations, versions and licences.
2. **Map each item to an MOF component.** For example, pretraining and fine-tuning scripts are both training code.
3. **Check each licence** against the accepted licences above, using its [SPDX identifier](https://spdx.org/licenses/).
4. **Determine your class:** the highest class for which *every* required component is openly licensed.
5. **Record your gaps and why**, for example sensitive data or third-party data you cannot redistribute, in your paper or model card.
6. **Publish** a `LICENSE` file and a `MOF.JSON` file with your release, and state your class.
### Worked example
 
A research group fine-tunes an openly available language model on clinical notes. They release the architecture code, the weights under CDLA-Permissive-2.0, and the model card, data card, evaluation results and a preprint under CC-BY-4.0, which meets **Class III**. They also release their training, inference and evaluation code, but their evaluation set contains real clinical notes, so they do not reach **Class II**. A synthetic or de-identified evaluation set would close that gap. The fine-tuning data cannot be shared, so they document how approved researchers can request access, and release their preprocessing code.
 
Their honest description, "MOF Class III, with Class II tooling except for the evaluation data", is far more useful than calling the model "open source".
 
## If you use other people's models
 
Most researchers use models rather than release them. If your work depends on a model that is not open, you inherit its limits:
 
- **Your results may become impossible to repeat.** A hosted model can be updated or withdrawn without notice. Between its March and June 2023 versions, GPT-4's accuracy at identifying prime numbers fell from 84% to 51% (Chen et al., 2023). Neither you nor your readers may be able to rerun your experiments on the version you used.
- **You cannot check what the model was trained on.** Without the training data, you cannot tell whether your test questions were part of it, which would inflate your results, or trace where a bias or error comes from.
- **You may not know the whole system you are testing.** Hosted models often run behind prompts and filters that are not disclosed, which the European Open Source AI Index rates separately as "API and meta prompts" (European Open Source AI Index, 2026).
- **The licence may limit your research.** Restrictive licences and terms of use can limit how you use a model and what you may publish about its outputs, and they can change over time.
Looking up a model in the [MOT catalogue](https://isitopen.ai/) and the [European Open Source AI Index](https://osai-index.eu/database) before you rely on it shows you which of these risks apply.
 
Then match the model's openness to your research question. The claims you can support depend on what you are able to check:
 
| If you use the model to… | You need at least… | Because… |
| --- | --- | --- |
| Carry out a task, such as labelling or summarising text | Downloadable weights for a fixed version | You and others can rerun your work on exactly the same model |
| Study its behaviour, such as bias, memorisation or capabilities | Open training data | You can tell whether a behaviour comes from the data, and check that your test questions were not in it |
| Explain how training produced a behaviour | Training data, training code and intermediate checkpoints (MOF Class I) | You can trace how the behaviour developed during training |
 
If the only suitable model is less open than your question needs, narrow your claims to what you can check, and say so in your paper.
 
Finally, report the model's openness, and record the exact name, version, source and date of the model you used.
 
## Plan for openness from the start
 
Intermediate checkpoints, training logs and preprocessed data are often deleted to save storage, which makes Class I impossible later. Decide early which class you are aiming for and include it in your [data management plan](https://book.the-turing-way.org/reproducible-research/rdm/rdm-dmp). Keep checkpoints and logs, record data provenance and licences as you go, and check that you may redistribute third-party data before you train on it.
 
## Limitations
 
- The MOF says nothing about a model's quality, safety or bias, and does not address copyrighted training data (White et al., 2024).
- Release is not the same as access: a Class I model may still be too expensive for most groups to retrain (Solaiman et al., 2025).
- The MOF treats each component as open or not, while the European Open Source AI Index can show partial openness (European Open Source AI Index, 2026). Using both gives a fuller picture.
- Privacy, data sovereignty and safety can be good reasons not to release a component (Camacho Toro, 2026; Seger et al., 2023). The aim is to be transparent about what is missing and why, not to reach the highest class at any cost.
## Further Resources
 
- [Model Openness Framework paper](https://arxiv.org/abs/2403.13784)
- [Model Openness Tool](https://isitopen.ai/)
- [SPDX licence list](https://spdx.org/licenses/)
- [The Turing Way's guide to licensing](https://book.the-turing-way.org/reproducible-research/licensing): 
  
## References
 
Camacho Toro (2026). Open Science Diplomacy: Building Cross-Border Data Collaboration. *Data Science Without Borders webinar, 21 May 2026*.
 
Chen, Zaharia and Zou (2023). How is ChatGPT's behavior changing over time?. *arXiv preprint arXiv:2307.09009*. https://doi.org/10.48550/arXiv.2307.09009
 
European Open Source AI Index (2026). European Open Source AI Index. Centre for Language and Speech Technology, Radboud University. https://osai-index.eu/
 
Gundersen, Cappelen, Mølnå and Nilsen (2025). The Unreasonable Effectiveness of Open Science in AI: A Replication Study. *Proceedings of the AAAI Conference on Artificial Intelligence*. https://doi.org/10.48550/arXiv.2412.17859
 
Seger, Dreksler, Moulange, Dardaman, Schuett, Wei et al. (2023). Open-Sourcing Highly Capable Foundation Models: An Evaluation of Risks, Benefits, and Alternative Methods for Pursuing Open-Source Objectives. *arXiv preprint arXiv:2311.09227*. https://doi.org/10.48550/arXiv.2311.09227
 
Solaiman, Bommasani, Hendrycks, Herbert-Voss, Jernite, Skowron and Trask (2025). Beyond Release: Access Considerations for Generative AI Systems. *arXiv preprint arXiv:2502.16701*. https://doi.org/10.48550/arXiv.2502.16701
 
White, Haddad, Osborne, Liu, Abdelmonsef, Varghese and Le Hors (2024). The Model Openness Framework: Promoting Completeness and Openness for Reproducibility, Transparency, and Usability in Artificial Intelligence. *arXiv preprint arXiv:2403.13784*. https://doi.org/10.48550/arXiv.2403.13784
 
