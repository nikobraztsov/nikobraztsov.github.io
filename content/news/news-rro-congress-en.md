---
title: "Presentation at the Russian Religious Studies Society Congress"
date: 2026-10-15
tags: ["news", "research", "computational religious studies"]
translationKey: "news-rro-2026"
description: "Congress presentation on measuring religiosity: bibliometric analysis and semantic clustering of OpenAlex records."
---
On 15 October 2026, I presented at the IX Congress of the Russian Religious Studies Society. The talk, titled "The Operationalisation of Religiosity as an Unresolved Problem in Contemporary Religious Studies: A Computational Perspective," reported the first stage of an ongoing research project.

![Presenting at the IX Congress of the Russian Religious Studies Society](/images/nikita-presentation.jpg)

---

## The Problem

"How do you define religiosity?" is a genuinely painful question for any scholar of religion. There is no agreed answer, and no agreement seems imminent. Across empirical social science, religiosity is routinely operationalised by default — included as a variable in a checklist of factors — often inconsistently or without any explicit definition. This is a serious methodological problem.

The theoretical point of departure is M. Yu. Smirnov’s proposal to treat religiosity as a conceptual framework whose content depends on the research context (Smirnov, 2015, p. 147). This raises an empirical question about the diversity of approaches to defining and measuring religiosity.

Smirnov, M. Yu. (2015). *Vozmozhno li otkazatsia ot kontsepta religioznosti pri issledovanii religii?* [Can the concept of religiosity be abandoned in the study of religion?]. Vestnik Russkoi khristianskoi gumanitarnoi akademii, 16(2), 145–153.

**Research hypothesis:** the conceptualisation and operationalisation of religiosity differ so substantially across research contexts that they effectively constitute distinct semantic spaces.

## Data and method

**Corpus:** 36,515 articles indexed in [OpenAlex](https://openalex.org/) from 2010 to the October 2026 data collection, with *religiosity* in the title or abstract. After deduplication and filtering, 29,386 documents with English-language abstracts were available for text analysis (titles and abstracts). Publication counts and disciplinary distributions use the full corpus.

**Preprocessing:** duplicate records were removed by ID and DOI; duplicate texts were consolidated for text analysis. Language filtering used proportions of stop words, and short or missing abstracts were excluded.

**Clustering:** TF-IDF, dimensionality reduction using truncated SVD (100 dimensions), and k-means with k from 4 to 20. The eight-region solution was chosen for interpretability and stability. Silhouette scores across the tested solutions were low (0.046–0.058), indicating weak separation between clusters in the semantic space. Four broader families provide a coarser description.

## Results

The eight regions of the text corpus (29,386 documents) were grouped into four broad families:

| Family | Region | Documents |
|---|---|---:|
| Surveys, psychology and clinical research | Psychological and medical surveys | 5,700 |
| | Clinical research, spirituality and coping | 2,592 |
| | Political and social attitudes, cross-national surveys | 3,815 |
| Economics and consumption | Quantitative studies of influence (partly Indonesian titles) | 2,787 |
| | Halal consumption and Islamic finance | 3,220 |
| Humanities and sociology | Historical and humanities research | 3,444 |
| | Religion, society and identity | 5,266 |
| Education | Islamic education and character formation | 2,562 |

The political and social attitudes region also overlaps with the humanities and sociology family. One region is partly distinguished by the language of titles, which requires particular attention when interpreting the clustering.

The number of indexed articles increased from 843 in 2010 to about 4,000 in 2025, an average compound annual growth rate of approximately 10.9%. OpenAlex coverage also changes over time. The October 2026 count (3,608) covers an incomplete year. Across the text corpus, the relative shares of halal consumption, quantitative influence studies and Islamic education increased from around 1–3% to 12–14% between the 2010–2014 and 2020–2026 periods. The number of articles in the psychological and medical survey region increased by a factor of about 2.4 despite its declining share.

Repeated clustering on random 80% subsamples gave an adjusted Rand index of about 0.95 relative to the main partition. Abstract-only clustering gave 0.84; a more permissive language rule gave 0.57. The results are sensitive to language filtering.

## Preliminary conclusions

The term *religiosity* occurs in several overlapping research contexts. Their relative representation has changed over time. Mapping how researchers actually measure religiosity requires the next stage: manual coding of the articles.

The figures above are reported in the October 2026 [conference slides](/docs/religiosity-slides.pdf), slides 5–15 and methodological appendices.

## Next Steps

- Manual coding of operationalisation strategies in individual articles
- Citation network analysis within clusters
- Possible narrowing of the corpus to Q1–Q2 religious studies and adjacent journals

Three possible outcomes: (1) operationalisation differs fundamentally across clusters; (2) measurement approaches are surprisingly similar regardless of discipline; (3) no significant correlation is found between cluster membership and operationalisation strategy.

## Limitations

- Only the term *religiosity*; synonyms (*religiousness*, *faith*, *piety*) excluded
- Coverage depends on the OpenAlex database and the search criteria
- Clustering is algorithmic; manual verification of each cluster remains to be done
- Single researcher; a full continuation of the project requires a team


[You can find the slides in Russian here →](/docs/religiosity-slides.pdf)

<!-- texts-dec2026:rro-news-link -->

**Update, 2 December 2026:** [read the adapted and illustrated text of the talk](/texts/measuring-religiosity/).

<!-- /texts-dec2026:rro-news-link -->

