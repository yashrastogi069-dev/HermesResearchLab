# Technical & Quantitative Findings: Memory Overhead & Arithmetic Models

**Project ID:** `RLAB-PILOT-001`  
**Author:** Technical & Quantitative Analyst (`@technical-quantitative-analyst`)  
**Target Workspace:** `C:/Users/win 10/HermesResearchLab/projects/RLAB-PILOT-001`  
**Date:** 23 November 2026  

---

## 1. Quantisation Block Arithmetic Derivation

In llama.cpp GGUF (`SRC-002`, `SRC-003`), quantisation is applied in discrete blocks of 32 weights to preserve dynamic range while bounding scale metadata:

### Q4_0 Block Format
- **Block Payload:** 32 values quantized to 4 bits = 16 bytes (128 bits).
- **Scale Factor:** 1 FP16 scale multiplier = 2 bytes (16 bits).
- **Total Block Size:** $16 + 2 = 18$ bytes for 32 parameters.
- **Effective Storage per Parameter:**
  $$\frac{18 \text{ bytes}}{32 \text{ parameters}} = 0.5625 \text{ bytes/parameter}$$
- **Metadata Overhead:** $+12.5\%$ over nominal 0.5000 bytes/value.

### Q8_0 Block Format
- **Block Payload:** 32 values quantized to 8 bits = 32 bytes (256 bits).
- **Scale Factor:** 1 FP16 scale multiplier = 2 bytes (16 bits).
- **Total Block Size:** $32 + 2 = 34$ bytes for 32 parameters.
- **Effective Storage per Parameter:**
  $$\frac{34 \text{ bytes}}{32 \text{ parameters}} = 1.0625 \text{ bytes/parameter}$$
- **Metadata Overhead:** $+6.25\%$ over nominal 1.0000 bytes/value.

---

## 2. KV Cache Analytical Derivation

For an autoregressive Transformer with hidden dimension $d_{\text{model}}$, layer count $L$, key-value head count $H_{\text{kv}}$, head dimension $d_{\text{head}}$, sequence length $S$, batch size $B$, and element byte size $b_{\text{elem}}$:

$$\text{Memory}_{\text{KV}} = 2 \times L \times H_{\text{kv}} \times d_{\text{head}} \times b_{\text{elem}} \times S \times B$$

### Application: Llama-3-8B (`SRC-019`)
- $L = 32$
- $H_{\text{kv}} = 8$ (Grouped-Query Attention with 4:1 query-to-KV head ratio)
- $d_{\text{head}} = 128$
- $b_{\text{elem}} = 2$ (FP16)
- $S = 8,192$ tokens
- $B = 1$

$$\text{Memory}_{\text{KV}} = 2 \times 32 \times 8 \times 128 \times 2 \times 8,192 \times 1 = 1,073,741,824 \text{ bytes} = 1.0000 \text{ GiB}$$

Under standard Multi-Head Attention ($H_{\text{kv}} = 32$), the KV cache would have consumed exactly $4.0000 \text{ GiB}$. Grouped-Query Attention (`SRC-004`) yields an exact 4x KV memory reduction without loss of generation capacity.

---
## 3. ExtractBench Throughput Disambiguation

Analysis of ExtractBench (`SRC-025`) reveals:
- **Fast Pipeline:** 370 documents, 4,869 pages converted in 2 hours 24 minutes (8,640 seconds):
  $$\text{Throughput} = \frac{4,869}{8,640} \approx 0.5635 \text{ pages/second}$$
- **Complex OCR Pipeline:** 370 documents converted in 15 hours 46 minutes (56,760 seconds):
  $$\text{Throughput} = \frac{4,869}{56,760} \approx 0.0858 \text{ pages/second}$$
- **Epistemic Note:** This throughput reflects I/O execution speed and does not correlate with document extraction F1 or table structure F1 (`SRC-026`).
