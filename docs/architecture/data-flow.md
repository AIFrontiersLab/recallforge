# Data flow

1. Input text is tokenized.
2. Tokens pass through the frozen 4-bit quantized base model layers.
3. At attention layers, LoRA adapters compute low-rank updates to the weight matrices.
4. Gradients are computed only for LoRA parameters (unquantized, 32-bit/16-bit).
5. Base model weights remain frozen and quantized throughout the process.
6. Optimizer states are maintained only for the small set of LoRA parameters.

```mermaid
flowchart LR
    client([Client]) --> api[HTTP / CLI adapter]
    api --> bus[[Message bus]]
    bus --> orch{{Orchestrator}}
    orch --> s0["LoRA Adapters<br/><i>ingest</i>"]
    s0 --> s1["Corpus Retrieval<br/><i>retrieve</i>"]
    s1 --> s2["Double Quantization<br/><i>enrich</i>"]
    s2 --> s3["Activation Checkpointing<br/><i>enrich</i>"]
    s3 --> s4["Ranking Cache<br/><i>cache</i>"]
    s4 --> s5["Base Model<br/><i>score</i>"]
    s5 --> s6["Quantization Engine<br/><i>score</i>"]
    s6 --> s7["Graceful Fallback<br/><i>fallback</i>"]
    s7 --> s8["Access Policy<br/><i>policy</i>"]
    s8 --> s9["Answer Assembly<br/><i>answer</i>"]
    s9 --> out([Outcome: answer or abstain])
    orch -.-> obs[(Metrics / traces / audit)]
    orch -.-> store[(Run repository)]
```

The `PipelineContext` is the only mutable object in a run. Stages read the request,
mutate candidates, and append decisions. Nothing else carries run state.
