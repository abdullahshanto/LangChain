# Retrieval-Augmented Generation (RAG)

## What is RAG?

**Retrieval-Augmented Generation (RAG)** is a way to give a large language model (LLM) relevant information from external sources when it answers a question.

Instead of relying only on what the model learned during training, a RAG system first **retrieves** relevant passages from a knowledge source—such as documents, web pages, or a database—and then provides those passages to the model as context. The model uses that context to **generate** an answer.

In short:

> **RAG = retrieve relevant information + generate an answer using that information**

## Why is it called RAG?

The name describes the three-part idea:

- **Retrieval:** Find relevant information in an external knowledge source.
- **Augmented:** Add that retrieved information to the model's input as context, giving it useful knowledge for this particular question.
- **Generation:** Have the language model generate an answer using the question and the added context.

So, RAG is called **Retrieval-Augmented Generation** because retrieval enriches—or *augments*—the context used for generation. It is not a special kind of model name; it describes a system approach that combines information retrieval with language generation.

## Why is RAG important?

An LLM's built-in knowledge may be outdated, incomplete, or unrelated to a company's private information. RAG helps by:

- **Using current or private information:** The system can search updated documents and internal knowledge without retraining the model.
- **Improving relevance:** The model receives material related to the user's specific question.
- **Reducing unsupported answers:** Answers can be grounded in retrieved source content, though RAG cannot guarantee correctness.
- **Making updates easier:** Update or re-index the source documents instead of fine-tuning the model every time the information changes.
- **Supporting traceability:** A system can show which retrieved sources informed its response.
- **Keeping information controlled:** Documents can remain in an organization's chosen storage and retrieval systems, subject to the system's security and access controls.

RAG is not a guarantee against hallucinations. Retrieval may miss important information, and a model may still misunderstand or misuse the context. Source quality, permissions, retrieval quality, and evaluation all matter.

## How does a basic RAG system work?

A basic RAG system has two phases: **indexing** (prepare the knowledge) and **question answering** (retrieve and generate).

```mermaid
flowchart TD
    A[Documents] --> B[Load and extract text]
    B --> C[Split text into chunks]
    C --> D[Create an embedding for each chunk]
    D --> E[Store embeddings and chunk text in a vector store]
    Q[User question] --> QE[Create question embedding]
    QE --> R[Find the most similar chunks]
    E --> R
    R --> P[Add retrieved chunks to the prompt]
    Q --> P
    P --> L[LLM generates an answer]
    L --> O[Answer, optionally with sources]
```

### Phase 1: Index the knowledge

1. **Collect documents.** Choose the knowledge the assistant should use, such as PDFs, text files, web pages, or database records.
2. **Load and extract text.** Read each source and convert its content into text the system can process. Preserve useful metadata such as title, URL, page, or access permissions.
3. **Split the text into chunks.** Divide long documents into smaller, often overlapping passages. Chunks should be large enough to preserve meaning but small enough to retrieve precisely.
4. **Create embeddings.** An embedding model converts each chunk into a numeric vector representing its semantic meaning.
5. **Store the chunks and embeddings.** Save the vectors, original text, and metadata in a vector store or another search index. This searchable collection is often called the **index**.

Indexing is usually done ahead of time. When source documents change, the affected content needs to be added, updated, or removed from the index.

### Phase 2: Answer a question

1. **Receive a question.** For example: “How do I reset my account password?”
2. **Prepare the query.** The system may clean up or rewrite the question, then creates an embedding for it using a compatible embedding model.
3. **Retrieve relevant chunks.** Search the index for passages whose meanings are similar to the question. The system may retrieve the top _k_ results and apply metadata filters or other ranking methods.
4. **Build the prompt.** Combine the user's question with the retrieved text and instructions, such as “Answer using the provided context. If the context does not contain the answer, say so.”
5. **Generate the answer.** Send that prompt to the LLM. The model uses the supplied context to formulate a response.
6. **Return the result.** Show the answer and, when available, links or citations to the source documents.

## Simple example

Suppose a support guide contains this passage:

> To reset your password, select **Forgot password** on the sign-in page and follow the email instructions.

A user asks, “I can’t sign in—how can I change my password?” The RAG system searches for semantically related content, retrieves the passage above, and includes it with the question in the LLM prompt. The LLM can then answer with the reset steps based on the guide, even if that guide was not part of the model's original training data.

## Key terms

- **Chunk:** A small piece of source text that can be retrieved independently.
- **Embedding:** A vector representation of text used to compare semantic similarity.
- **Vector store:** A system that stores and searches vectors, often alongside the original text and metadata.
- **Retriever:** The component that finds useful source chunks for a query.
- **Context:** The retrieved information supplied to the LLM when it generates an answer.
- **Top-_k_:** The number of candidate results returned by a retrieval step.

## Basic RAG procedure at a glance

1. Gather and load trustworthy documents.
2. Extract text and useful metadata.
3. Split text into appropriately sized chunks.
4. Embed the chunks and save them in a searchable index.
5. Embed or otherwise process each incoming question.
6. Retrieve and, if needed, rerank the most relevant chunks.
7. Add the question and retrieved context to a carefully designed prompt.
8. Generate an answer, include sources when possible, and evaluate the result.

The quality of a RAG application depends on more than the LLM. Document preparation, chunking, search, prompt design, access control, and testing are all important parts of the system.
