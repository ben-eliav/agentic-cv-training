# Vector search, quantization, RAG and retrieval evaluation

<!-- trainee-navigation -->
[← Previous — CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md) · [Next → — Transfer learning, LoRA, quantization, compilation and parallel execution](dl-deployment.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

A user wants examples of trucks similar to the one in a selected crop. A model converts each crop to a vector. A search index then uses a distance rule to return nearby vectors. The model, the search implementation and the user’s idea of similarity can each affect the returned images.

<details>
<summary>Jump to a concept</summary>

- [Retrieval is a system of interfaces](#retrieval-is-a-system-of-interfaces)

- [Exact and approximate search](#exact-and-approximate-search)

- [Vector quantization](#vector-quantization)

- [RAG](#rag)

- [Ranking metrics and operational checks](#ranking-metrics-and-operational-checks)

- [Learning from feedback](#learning-from-feedback)

- [Locating the source of a retrieval error](#locating-the-source-of-a-retrieval-error)

</details>

## Retrieval is a system of interfaces

A query is encoded into the same space as indexed items, neighbors are found, metadata and filters select candidates, and the result is consumed by a user or another model. Encoder identity, normalization, distance and item ID are persistent contracts. Re-encoding queries with a new checkpoint while retaining old indexed vectors silently changes the meaning of distance. Version both sides and make reindexing explicit.

## Exact and approximate search

### Separate a bad neighbor from a missed neighbor

You search for a quarry truck using one example crop. A vector index returns a few paved-road vehicles. There are two places to look. First compute similarities between the query vector and every gallery vector for a small gallery. That exhaustive ranking is exact for your chosen representation and distance.

If exact search also returns paved-road vehicles first, the index has successfully found the neighbors the embedding describes. Inspect what the crop contains. The road surface or an oversized box may dominate its representation. Try the same comparison with tighter crops and look at which results move.

If exact search finds quarry trucks but the approximate index drops them, compare the returned IDs to the exact top k. That measures search recall for the index. Then compare each result set against relevance labels to evaluate usefulness to the researcher. Those two comparisons isolate different failures and can send you toward different fixes.

Exact search computes all relevant distances and ranks them. Approximate nearest-neighbor structures reduce work or memory while allowing some true neighbors to be missed. Graph indices route through connected candidate neighborhoods; inverted-file indices partition coarse regions and search a selected subset. Faiss supplies several implementations; it is not a single approximation method. More search effort commonly improves recall at additional latency.

Measure index recall against exact search on a bounded sample, separately from semantic relevance against task labels. An exact neighbor can be semantically wrong because the embedding is poor; an approximate miss can hide an otherwise useful match. Metadata filters can interact with index search and return too few results. Evaluate filtered queries, index updates and deletion consistency, not just an unfiltered static benchmark.

### Separate search error from representation error

For one query crop, suppose the exact nearest candidates are A, B and C. An approximate index returns A, B and D. At three results, it recovered two of the three exact neighbours. If C and D are both irrelevant to the user, this loss of index recall may have no task impact on this query. If C is the only relevant example, the same index difference matters much more.

Conversely, if A, B and C all match the snowy background instead of vehicle type, an exact index reproduces the wrong notion of similarity perfectly. Start with exact search on a small set, inspect retrieved images and define relevance independently of the embedding. Then change the approximation settings and measure what they cost in task quality, latency and memory.

Metadata constraints can also change the eligible candidates. If a query asks for crops from a specific sensor, compare systems against an exact baseline over that same eligible collection. A filter applied after a very short candidate list can leave too few results even when valid matches exist elsewhere in the index.

<a name="start-with-a-case"></a>

## A correct nearest-neighbour search can return irrelevant images

Suppose the embedding places snowy scenes close together. An exact index returns those neighbours perfectly, but the user wanted other images of the same vehicle type. The search calculation is correct; the representation is emphasizing a different relationship.

![Perfect neighbours. Wrong answers. Exact neighbours; Semantic relevance; Different evaluations](assets/dl-retrieval-toy.svg)

There are consequently two evaluations to keep apart. Index recall measures whether an approximate index recovers the exact neighbours. Task relevance measures whether those neighbours answer the user’s query. Improving one does not automatically improve the other.

A retrieval system also depends on ingestion, filters, model versions and downstream consumers, so those boundaries belong in the diagnosis.

### Self-check

Exact top three are A, B, C. Approximate top three are A, B, D. What fraction of the exact neighbours did the index recover?

- A. 1

- B. 2/3

- C. 1/2

- D. 1/3

<details>
<summary>Show answer and explanation</summary>

**B. 2/3**

A and B appear in both lists, so two of the three exact neighbours were recovered.

</details>

## Vector quantization

Scalar quantization represents each coordinate using fewer numerical levels with declared scales and possibly zero points. Product quantization divides vectors into subspaces and stores a codebook index for each subvector. Approximate distances can be computed efficiently from tables. Compression changes ranking; reranking candidates using higher-precision vectors can recover some accuracy at extra storage and I/O cost. Quantizing stored embeddings is distinct from quantizing a neural model's weights or activations.

## RAG

Retrieval-augmented generation retrieves external context and conditions a language model's answer on it. Typical stages include document ingestion, chunking, embedding/indexing, retrieval, reranking, prompt construction and answer generation. Chunk boundaries, overlap, source metadata and content freshness affect evidence quality. A perfect retriever cannot make a generator follow evidence reliably; a fluent generator cannot recover evidence that ingestion omitted.

Evaluate answer correctness and source support separately from retrieval recall. Preserve citation-to-source alignment and avoid allowing retrieved text to change system instructions. Access control needs to apply to both retrieval and returned content. For internal research, use approved endpoints and data boundaries. A synthetic example can demonstrate mechanics without transmitting internal documents.

## Ranking metrics and operational checks

Use the metrics chapter for precision/recall@K, mAP, MRR, NDCG and hit rate. Define relevance and query population first. Some tasks care about finding one valid support; others care about retrieving all objects of a category. Include hard negatives and no-answer queries. Report latency percentiles, throughput, memory and index build/update cost. A batch of warm cached queries is not the same workload as cold interactive use.

### Self-check

Exact search returns crops with the same snowy background but the wrong vehicle type. Which component should you examine first?

- A. The random seed of index construction

- B. The approximate search recall

- C. The embedding and its notion of similarity

- D. The number of threads used for distance calculations

<details>
<summary>Show answer and explanation</summary>

**C. The embedding and its notion of similarity**

Exact search already reproduces the defined distance ordering. The mismatch lies between that ordering and the user's relevance criterion.

</details>

## Learning from feedback

A user accepting or rejecting results gives sparse, biased feedback: they see only what was retrieved. Train a small classifier or reranker if appropriate, but keep random audits and independent query evaluation so missed groups remain visible. Preserve old and new experiment results to compare recall, alert burden and compute simultaneously. Repeatedly optimizing on the same clicked examples can overfit user behavior rather than improve the underlying retrieval task.

## Locating the source of a retrieval error

Exact search over a small approved vector set provides a reference for an approximate or compressed index. A changed rank can then be attributed to the search approximation, while irrelevant exact neighbours point back toward the representation or task definition. Displaying the underlying images or text makes that distinction visible.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://qdrant.tech/articles/what-is-vector-quantization/](https://qdrant.tech/articles/what-is-vector-quantization/)

- [https://www.pinecone.io/learn/retrieval-augmented-generation/](https://www.pinecone.io/learn/retrieval-augmented-generation/)

- [https://www.pinecone.io/learn/series/faiss/faiss-tutorial/](https://www.pinecone.io/learn/series/faiss/faiss-tutorial/)

- [https://www.pinecone.io/learn/series/faiss/vector-indexes/](https://www.pinecone.io/learn/series/faiss/vector-indexes/)

</details>

<!-- trainee-navigation -->
[← Previous — CLIP, VLMs, open-vocabulary detection and open-model use](dl-vision-language.md) · [Next → — Transfer learning, LoRA, quantization, compilation and parallel execution](dl-deployment.md)
<!-- /trainee-navigation -->
