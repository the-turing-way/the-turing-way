(rr-rdm-health-interoperability)=
# Health Data Interoperability for Reproducible Research

:::{admonition} Summary
:class: tip

* **What it covers:** Why inconsistent health record formats block reproducible research, and how interoperability standards like FHIR and OMOP solve this problem.
* **Why it matters:** Without shared data structures and vocabularies, research teams write custom, non-reproducible cleaning scripts that alter study outcomes.
* **Who it is for:** Health data scientists, clinical researchers, and data stewards working across multiple hospitals, clinics, or public health programs.
:::

## The Problem: Hidden Data Cleaning Breaks Reproducibility

Imagine a researcher analyzing data on type 2 diabetes patients across two different hospitals:

* **Hospital A** stores a blood glucose result as free text inside clinical notes, such as `"glucose 7.2 mmol/L"`.
* **Hospital B** stores the numeric value (`130`) in one column and the unit (`mg/dL`) in another, under a different variable name.

Both clinical records are accurate, yet the researcher cannot combine them without writing custom parsing, unit-conversion, and cleaning code.

Every research team that repeats this exercise makes slightly different assumptions about unit conversions, missing values, and clinical definitions. Consequently, their analytical results diverge for reasons that have nothing to do with biology or medicine. This creates a quiet but serious barrier to reproducible health research: **the statistical code may be open and sound, but nobody else can reliably rebuild the harmonized dataset it ran on.**

:::{admonition} Case Study: Navigating Fragmented Health Data in Nigeria
:class: note

In Nigeria, health data is generated across a diverse mix of tertiary teaching hospitals, primary healthcare centers, private clinics, and vertical public health programs (such as HIV, malaria, and maternal health initiatives). Facilities often rely on different Electronic Medical Record (EMR) platforms, bespoke spreadsheets, or paper-to-digital registers.

When researchers or public health analysts attempt to pool records across facilities for instance, to track non-communicable diseases like diabetes or hypertension, they routinely encounter mismatched variable names, locally adapted coding schemes, and inconsistent units. Without shared interoperability standards, every multi-site study must rebuild its data pipeline from scratch, slowing down evidence generation and making cross-facility replication nearly impossible.
:::

## What Interoperability Means

**Data interoperability** means that different information systems and research teams can exchange data and interpret it in the exact same way. Achieving this requires two core layers:

1. **Syntactic interoperability (shared structure):** An agreed-upon technical format and schema for organizing records (e.g., tables, fields, and data types).
2. **Semantic interoperability (shared meaning):** Standardized medical vocabularies and unit codes (such as SNOMED CT, LOINC, or ICD-10) so that a concept like *"fasting blood glucose"* carries the exact same definition everywhere.

### Two Common Health Data Standards

Two widely adopted open standards address these layers in clinical care and research:

* **FHIR (Fast Healthcare Interoperability Resources):** A standard developed by HL7 for exchanging health data between operational systems, such as hospital EMRs, laboratories, and mobile health apps. FHIR organizes clinical information into modular building blocks called *resources* (such as `Patient`, `Observation`, and `MedicationRequest`).
* **OMOP CDM (Observational Medical Outcomes Partnership Common Data Model):** A standardized relational database schema maintained by the OHDSI community specifically for observational health research. Each participating hospital or data custodian converts its local records into the shared OMOP schema and standard vocabularies once through an **ETL (Extract, Transform, Load)** pipeline. Once mapped, the exact same analytical code can run across all participating sites without sharing raw patient records.

Returning to our two-hospital example: instead of every researcher writing bespoke cleaning scripts for Hospital A and Hospital B, each site maps its data to a common model once. Researchers then run a single standardized query across both sites, and the ETL mapping code itself can be peer-reviewed, version-controlled, and reused.

## Why Interoperability Strengthens Reproducibility

* **Less hidden cleaning:** Data transformations are explicitly documented in reusable ETL pipelines rather than buried inside private, one-off scripts.
* **Shared analytical tools:** Quality-check scripts and statistical packages built for standards like OMOP or FHIR work out of the box across different studies and regions.
* **Clearer clinical meaning:** Standard vocabularies eliminate ambiguity in how diagnoses, lab tests, and outcomes are defined.
* **Easier multi-site pooling:** Combining datasets across clinics or countries becomes scalable, supporting larger and more representative studies.
* **Closer alignment with FAIR:** Interoperability is the **"I"** in the FAIR principles (Findable, Accessible, Interoperable, and Reusable).

## Limits and Care

Standards are powerful, but they do not solve every data challenge on their own:

* **Data quality still matters:** Converting incomplete or inaccurate source records into FHIR or OMOP will not fix underlying missingness or clinical entry errors; automated data quality checks remain essential.
* **Mapping requires domain expertise:** Designing accurate ETL pipelines requires close collaboration between clinicians who understand local record-keeping and data engineers who understand the target standard.
* **Governance and privacy become even more critical:** Making health data easier to combine increases the responsibility to protect patient privacy, uphold informed consent, and respect national data protection laws (such as the Nigeria Data Protection Act). Technical interoperability must always go hand in hand with strong ethical governance.

## Getting Started

If you are looking to introduce interoperability into your health research workflow:

1. **Explore introductory guides:** Read the beginner documentation for [HL7 FHIR](https://hl7.org/fhir) and [The Book of OHDSI](https://ohdsi.github.io/TheBookOfOhdsi/).
2. **Practice on synthetic data:** Test ETL mappings and queries using open synthetic datasets (such as Synthea) before touching real patient records.
3. **Document and share your mappings:** Version-control your vocabulary mappings and ETL scripts alongside your research code so others can inspect how variables were harmonized.
4. **Connect with local and global communities:** Look for regional OHDSI chapters, HL7 affiliates, or health informatics networks working on local vocabulary mappings.

## References

* HL7 International. *FHIR Documentation*. <https://hl7.org/fhir>
* OHDSI. *The Book of OHDSI*. <https://ohdsi.github.io/TheBookOfOhdsi/>
* Wilkinson, M. D. et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data, 3, 160018. <https://doi.org/10.1038/sdata.2016.18>
