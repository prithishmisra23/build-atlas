# Grounded answers

A grounded answer must be supported by the retrieved document text. A citation should identify the source document and the chunk used to produce the answer.

When the indexed corpus does not contain evidence for a question, the system should abstain rather than invent an answer or fabricate a citation. Abstention is a valid outcome and should be included in the evaluation dataset.

This reference implementation extracts a sentence from the highest-ranked chunk. It does not generate new facts and does not use a large language model.
