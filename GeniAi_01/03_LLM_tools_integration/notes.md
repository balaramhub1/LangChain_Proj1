__Tools__:\
Models can call tools to perform specific tasks. Tools can be APIs, databases, 
or any external system that the model can interact with.\\

Tools can fetch data from databases, perform calculations, search the web, 
execute code or interact with other services.

__Tools are a pairing of__:
* a schema that describes the tool's inputs and outputs(e.g., JSON Schema, OpenAPI)
* an implementation that executes the tool's functionality

__How Models Use Tools__:\
1. The model identifies when a tool is needed based on the user's request.


