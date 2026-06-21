def retrieve(
    vector_store,
    question,
    k=3,
):
    return vector_store.similarity_search(
        question,
        k=k,
    )