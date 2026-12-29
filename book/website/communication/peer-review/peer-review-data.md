(cm-pr-data)=
# Guidance on Data Review

(cm-pr-data-why)=
## Why Review Research Data?

Research datasets are primary scholarly outputs that underpin scientific claims, enable secondary analysis, and support computational reproducibility.
Yet datasets are often shared late in the publication process as unverified supplementary files, and empirical audits show that statements offering data "upon request" frequently fail to deliver usable materials [@Tedersoo2021sharing].
Formal and informal data {term}`peer review` addresses this gap by evaluating whether a dataset is complete, accurately described, scientifically sound, and fit for long-term reuse [@Lawrence2011citation; @Mayernik2015peer].

Data review complements manuscript review ([](#cm-pr-guidance)) and {term}`code review` ([](#cm-pr-code)), but asks different questions:

- **Manuscript peer review** evaluates the research question, methodology, interpretation, and clarity of an article.
- **Code review** evaluates whether computational scripts and software execute reliably, follow good engineering practices, and reproduce reported outputs.
- **Data review** evaluates whether the underlying empirical or simulated records are intact, intelligible without contacting the original authors, consistent with the documented collection protocol, and shared under appropriate legal and ethical conditions.

Data review happens in several settings.
It may be conducted informally within a research group before deposit, by data stewards and curators at a {term}`data repository` prior to publication [@Johnston2018dcn], through institutional release workflows such as the U.S. Geological Survey Fundamental Science Practices [@FSPAC2011usgs], or formally by editors and referees for journals that publish a {term}`data article` alongside a dataset [@Callaghan2012making; @Carlson2018essd].
Because reviewing data thoroughly can require both curation expertise and domain knowledge, many workflows separate technical checks from scientific evaluation [@Belliard2024datapeerreview; @Sharma2024pilot].

(cm-pr-data-dimensions)=
## Two Complementary Dimensions: Technical and Scientific Checks

Following established data peer-review templates [@Belliard2024datapeerreview] and journal editorial policies [@Lawrence2011citation; @Carlson2018essd], it is helpful to structure a data review into two distinct layers.
Technical checks examine whether a dataset is complete, well documented, and aligned with the {term}`FAIR` principles [@Wilkinson2016fair].
Scientific checks examine whether the data collection, processing, quality control, and reported summaries are scientifically valid and fit for reuse.

(cm-pr-data-technical)=
### Technical Review: Completeness, Documentation, and FAIRness

Technical checks can often be carried out by data stewards, repository curators, or peer reviewers who are not narrow specialists in the sub-discipline.
A thorough technical pass examines five areas:

1. **Access, integrity, and file organisation.**
   Confirm that every promised file can be downloaded and opened without corruption or undocumented passwords.
   Check that directory hierarchies and file names are self-explanatory, that raw and processed data are clearly distinguished, and that large multi-file packages include a file manifest or checksums so recipients can verify transfer integrity.
2. **Documentation, READMEs, and codebooks.**
   Verify that a top-level {term}`README` ([](#rr-rdm-readme)) explains the project context, file inventory, collection dates, software required to read specialised files, and contact details.
   For tabular or structured records, check that a data dictionary or codebook ([](#rr-rdm-codebook)) defines every column or variable, including measurement units, coordinate reference systems, categorical encodings, and missing-value codes ([](#rr-rdm-spreadsheets)).
3. **Metadata, community standards, and persistent identifiers.**
   Check whether repository {term}`metadata` ([](#rr-rdm-metadata)) accurately record creators, affiliations, funding, temporal and spatial coverage, version numbers, and links to related publications or code.
   Where domain schemas exist, check alignment with community standards catalogued in [FAIRsharing](https://fairsharing.org/).
   Confirm that the dataset is deposited in a trustworthy {term}`data repository` ([](#rr-rdm-repository), discoverable through [re3data](https://www.re3data.org/) and guided by the TRUST Principles [@Lin2020trust]) that mints a resolvable {term}`persistent identifier` ([](#rr-rdm-pid)) suitable for formal data citation [@DataCitation2014force11].
4. **Open formats and long-term preservation.**
   Prefer open, non-proprietary, machine-readable formats (such as CSV, TSV, JSON, NetCDF, HDF5, Parquet, or GeoTIFF) over software-specific formats that risk obsolescence ([](#rr-rdm-data-curation)).
   When proprietary instrument output must be retained as primary evidence, check that an open-format derivative or clear conversion documentation is included.
5. **Licensing and reuse terms.**
   Verify that an explicit, machine-readable licence is attached ([](#rr-licensing-data)), such as CC0 or CC BY for {term}`open data`, and that reuse conditions do not conflict with third-party source datasets or accompanying analysis code.

| Technical Dimension | Core Reviewer Questions | Related Guidance |
| --- | --- | --- |
| Access and Integrity | Do all files download cleanly, open without error, and separate raw from derived outputs? | [](#rr-rdm-storage) |
| Documentation and Codebooks | Can an independent researcher interpret every file, variable, unit, and missing-value code from the README and codebook alone? | [](#rr-rdm-metadata) |
| Metadata and Repository | Are repository metadata complete, linked to a persistent identifier, and hosted in a trustworthy repository? | [](#rr-rdm-repository), [](#rr-rdm-pid) |
| Formats and Preservation | Are files stored in open, machine-readable formats that will remain usable over time? | [](#rr-rdm-data-curation) |
| Licensing and Access Terms | Is an unambiguous licence or controlled-access condition stated and compatible with all data sources? | [](#rr-licensing-data), [](#rr-rdm-sharing) |

(cm-pr-data-scientific)=
### Scientific Review: Quality, Provenance, and Fitness for Reuse

Scientific checks require subject-matter familiarity and are typically carried out alongside a data descriptor, methods section, or research manuscript [@Mayernik2015peer; @Carlson2018essd].
Focus on four questions:

- **Collection methodology and provenance.**
  Are experimental protocols, sampling frames, sensor models, calibration steps, or simulation configurations described in sufficient detail to understand how the data were produced and where uncertainties arise?
- **Plausibility, consistency, and quality control.**
  Do sample sizes, summary statistics, date ranges, physical bounds, and units in the data files match what is reported in the accompanying article or data paper?
  Are known anomalies, instrument dropouts, quality-control flags, and excluded observations documented transparently rather than removed silently?
- **Linkage to processing and analysis code.**
  When scripts or notebooks accompany the dataset, do file paths, column headers, and variable names align between data and code?
  Loading the data and running basic verification or summary checks bridges data review and computational review (see [](#cm-pr-code) and [Code review for statisticians, data scientists, and modellers](https://jcken95.github.io/projects/code_review.html)).
- **Scope, limitations, and reuse fitness.**
  Does the dataset support the stated research claims or reuse scenarios, and are sampling biases, missing strata, or calibration limits communicated candidly so future users do not misapply the data [@Carlson2018essd]?

(cm-pr-data-workflow)=
## A Practical Workflow for Reviewing Research Data

Structured curation frameworks, such as the [Data Curation Network CURATE(D) workflow](https://datacurationnetwork.org/outputs/workflows/) (Check, Understand, Request, Augment, Transform, Evaluate, Document) [@Johnston2018dcn] and the TU Delft data peer-review guidelines [@Belliard2024datapeerreview], provide a repeatable sequence for reviewing datasets.
You can adapt these steps whether you are reviewing for a journal, a repository, or a colleague:

1. **Clarify scope and access before starting.**
   Confirm with the editor, curator, or author whether you are asked for technical checks, scientific checks, or both, and establish how long the review should take.
   If the dataset is embargoed or under controlled access, verify that you have an authorised review link before accepting the assignment (see [](#cm-pr-guidance-before)).
2. **Inventory the package and read documentation first.**
   List all directories and files, then read the README, codebook, and metadata record before inspecting raw tables.
   Immediately screen for accidental disclosure of personal, confidential, or otherwise restricted information.
3. **Open, inspect, and probe representative files.**
   Load the dataset in a script, statistical environment, or dedicated viewer rather than relying solely on file previews.
   Check character encodings, delimiters, header rows, data types, duplicate identifiers, unexpected missing-value tokens, and basic summary statistics against numbers reported in the manuscript or data descriptor.
4. **Assess FAIRness, provenance, and documentation gaps.**
   Check whether another researcher could locate, cite, understand, and combine the dataset using the supplied metadata, persistent identifier, open formats, and licence [@Wilkinson2016fair].
   Note any ambiguity in variable definitions, processing steps, or software versions that would block independent reuse.
5. **Document what you checked and write actionable feedback.**
   Record the exact files, tools, and checks you performed, then separate essential corrections from optional improvements in your review report.

(cm-pr-data-ethics)=
## Ethical, Privacy, and Governance Checks

Reviewing research data carries specific ethical responsibilities that go beyond technical completeness.
Data sharing should follow the principle of being "as open as possible, as closed as necessary" ([](#rr-rdm-sharing)), and reviewers play an important role in catching risks before a dataset becomes permanently public.

- **Human participants and personal data.**
  Check for direct identifiers (such as names, email addresses, or medical record numbers) and indirect identifiers that could allow re-identification when combined (such as rare demographic combinations, exact birth dates, or fine-grained location histories; see [](#rr-rdm-personal)).
  Confirm that the documentation describes informed consent for data sharing and ethical approval where applicable.
- **Sensitive ecological, cultural, or third-party data.**
  Watch for sensitive coordinates (such as nesting sites of endangered species or protected archaeological locations) and verify that authors hold the right to redistribute any third-party or proprietary data included in the package.
- **Community governance and CARE Principles.**
  When datasets involve Indigenous Peoples or community-governed resources, consider the CARE Principles (Collective Benefit, Authority to Control, Responsibility, and Ethics) alongside FAIR ([](#rr-rdm-care), [@Carroll2020care]).
- **Escalating urgent exposure privately.**
  If you discover unredacted personal data or other harmful disclosures in a publicly accessible review link, notify the editor, repository curator, or data steward immediately and confidentially rather than copying sensitive values into a public review comment.

(cm-pr-data-feedback)=
## Providing Constructive Feedback on Data

As with manuscript review ([](#cm-pr-guidance-writing)) and code review ([](#cm-pr-code)), effective data review is collaborative, specific, and grounded in good faith [@Foster2021openreviewers].

- **Declare the scope of your verification.**
  Begin your review by stating which files you inspected, whether you loaded the data programmatically, and which checks lay outside your expertise or computational resources.
- **Separate blocking issues from optional improvements.**
  Clearly distinguish critical problems that prevent reuse or threaten integrity (such as corrupted files, undocumented variables, mismatched sample counts, missing licences, or privacy risks) from desirable enhancements (such as richer optional metadata or additional convenience formats).
- **Point to exact files, rows, and fields.**
  Refer to specific file names, variable names, or metadata entries so authors can resolve each point quickly without guesswork.
- **Acknowledge curation effort and imperfection.**
  Preparing research data for external reuse takes substantial effort.
  Recognise what the authors documented well, and remember that an imperfect dataset with transparent quality flags and documented limitations is often far more valuable to the community than data that are never shared.

(cm-pr-data-checklist)=
## Quick Checklist for Data Reviewers

You can adapt the following checklist when reviewing a dataset or preparing your own dataset for deposit:

**Access and Integrity**
- [ ] All advertised files are accessible, uncorrupted, and organised logically.
- [ ] Raw data are distinguished from cleaned or derived datasets.
- [ ] File formats are open and machine-readable, or conversion instructions are documented.

**Documentation and Metadata**
- [ ] A top-level README describes the dataset purpose, folder layout, file formats, and version.
- [ ] Every variable, unit, coding scheme, and missing-value convention is defined in a codebook or data dictionary.
- [ ] Repository metadata are complete and accurate, and the dataset has (or will receive) a persistent identifier and suggested citation.

**Scientific Quality and Provenance**
- [ ] Data collection methods, calibration, and processing steps match the accompanying manuscript or data paper.
- [ ] Basic checks on sample sizes, ranges, units, and summary statistics agree with reported values.
- [ ] Known anomalies, exclusions, and limitations are documented transparently.
- [ ] Where accompanying code is provided, variable names and file paths match the dataset.

**Ethics, Privacy, and Licensing**
- [ ] No unintended personal, confidential, or otherwise sensitive information is exposed.
- [ ] Access restrictions, consent statements, and community governance principles (including CARE where relevant) are respected.
- [ ] An explicit, compatible licence or reuse agreement is specified.

**Constructive Reporting**
- [ ] Your review states clearly which files and checks were performed.
- [ ] Blocking issues are separated from optional suggestions, and strengths are acknowledged.

(cm-pr-data-resources)=
## Resources and Further Reading

### Checklists and Community Guidelines
- [Data Peer Review Guidelines](https://doi.org/10.5281/zenodo.11243822) (TU Delft Library pilot template separating technical and scientific checks; see also the [pilot project report](https://doi.org/10.5281/zenodo.11234594) [@Belliard2024datapeerreview; @Sharma2024pilot]).
- [The Data Curation Network CURATE(D) Steps](https://datacurationnetwork.org/outputs/workflows/) and format-specific [Data Curation Primers](https://datacurationnetwork.org/outputs/data-curation-primers/) [@Johnston2018dcn].
- [U.S. Geological Survey Fundamental Science Practices](https://doi.org/10.3133/cir1367), which establish formal data and metadata review requirements for public data releases [@FSPAC2011usgs].
- [PREreview](https://prereview.org/) and the Open Reviewers Toolkit [@Foster2021openreviewers] for constructive, bias-aware peer review practices.
- [4TU.ResearchData](https://data.4tu.nl/), an institutional and disciplinary repository implementing curation and data review workflows.

### Data Journal Review Criteria and Registries
- [Earth System Science Data (ESSD) Review Criteria](https://www.earth-system-science-data.net/peer_review/review_criteria.html) [@Carlson2018essd].
- [Journal of Open Humanities Data Editorial Policies](https://openhumanitiesdata.metajnl.com/about/editorialpolicies).
- [Journal of Open Psychology Data Editorial Policies](https://openpsychologydata.metajnl.com/about/editorialpolicies).
- [FAIRsharing](https://fairsharing.org/) for community data and metadata standards.
- [re3data](https://www.re3data.org/) for discovering trustworthy disciplinary and generalist data repositories.

### Companion Guidance and Literature
- [Code review for statisticians, data scientists, and modellers](https://jcken95.github.io/projects/code_review.html) by Jack Kennedy, for reviewing analytical code alongside data.
- @Lawrence2011citation on technical and scientific criteria for formal data publication.
- @Mayernik2015peer on when, why, and how datasets are peer reviewed across Earth and environmental sciences.
- @Callaghan2012making on data citation and publication workflows in environmental data centres.
- @DataCitation2014force11 for the Joint Declaration of Data Citation Principles.
