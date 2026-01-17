__Streaming:__\
\
Most models can stream their output content while they are generating it. 
This is especially useful for large outputs, as it allows the user to start reading the content before the entire generation is complete. 
In LangChain, streaming can be enabled by setting the `streaming` parameter to `True` when initializing the LLM.

Calling stream() returns an iterator that yields tokens as they are generated.
We can use a loop to process each chunk in real-time.

__Batching:__\
\
Batching is the process of grouping multiple requests together to be processed in a single call to the LLM. 
This can significantly improve performance, especially when dealing with a large number of requests.

Batching is a collection of independent requests that can be sent to the LLM in a single API call.
And can significantly reduce the cost and improve performance of LLM interactions.

In LangChain, batching can be enabled by setting the `batch_size` parameter when initializing the   