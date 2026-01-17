__Structured_Output__:
Models can be requested to provide their response in a format machine is given schema.
This is useful in ensuring that the output can be easily parsed and utilized by other systems.

When requesting structured output, it is important to provide a clear schema that defines the expected format.

Langchain provides utilities to help with structured output, including:
* `StructuredOutputParser`: A parser that can validate and parse the model's output according to the provided schema.
* `OutputFixingParser`: A parser that can attempt to fix common formatting issues in the model's output to conform to the expected schema.[]:

Langchain also supports various schema formats, such as JSON Schema and Pydantic models, to define the structure of the output.

Libraries:
* `pydantic`: A library for data validation and settings management using Python type annotations.
* `typedict`: A library for defining and validating typed dictionaries in Python.
* `dataclasses`: A module that provides a decorator and functions for automatically adding special methods to user-defined classes.
* `jsonschema`: A library for validating JSON data against a schema.
* `marshmallow`: A library for converting complex data types, such as objects, to and from native Python data types.
* `cerberus`: A lightweight and extensible data validation library for Python.
* `schematics`: A library for defining and validating data structures in Python.
* `attrs`: A library for creating classes with less boilerplate code, focusing on attributes and validation.
* `voluptuous`: A Python data validation library that allows for defining schemas in a declarative way.
* `colander`: A serialization/deserialization and validation library for Python.
* `trafaret`: A library for validating and converting data structures in Python.

Pydentic:
Pydentic models provide the richest feature set with field validation, descriptions and complex nested structures, 
and custom data types.

TypeDict:
TypeDicts are simple to define and use, making them a good choice for 
straightforward schemas without complex validation needs.

Dataclasses:
Dataclasses are built into Python and provide a simple way to define data structures,
but they lack built-in validation features.
A dataclass is a class typically containing mainly data attributes, although methods can be added as well.
Can create it using the @dataclass decorator from the dataclasses module.



