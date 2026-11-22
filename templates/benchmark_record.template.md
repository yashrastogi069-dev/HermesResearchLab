# Benchmark Record: [Benchmark ID] — [System / Model Name]

**Benchmark ID**: BNCH-[XXX]  
**Target System / Model**: [e.g., Qwen-2.5-32B-Instruct / Surya-OCR]  
**Benchmark Type**: [PUBLISHED BENCHMARK | INDEPENDENTLY REPRODUCED | SCENARIO ESTIMATE | UNVERIFIED]  
**Evaluation Date**: YYYY-MM-DD  

---

## 1. Specification & Experimental Conditions

- **Primary Source / Reference**: `[SRC-XXX]` ([Paper / Repository URL])
- **Evaluation Dataset**: [e.g., DocVQA test split, 1,000 pages]
- **Dataset Version / Hash**: [Dataset SHA-256 or commit hash]
- **Software Environment**: [e.g., PyTorch 2.4.0, CUDA 12.4, vLLM 0.6.2]
- **Hardware Platform**: [e.g., NVIDIA RTX 4090 24GB VRAM, PCIe 4.0 x16]
- **Operating System**: [e.g., Ubuntu 22.04 LTS / Windows 11 MSYS2]

---

## 2. Configuration Parameters

- **Precision / Quantization**: [e.g., FP16, AWQ 4-bit, GGUF Q4_K_M]
- **Context Length / Token Window**: [e.g., 32,768 tokens]
- **Batch Size & Concurrency**: [e.g., Batch Size = 1, Concurrency = 1]
- **Generation Parameters**: [e.g., Temperature = 0.0, Top-P = 1.0, Max New Tokens = 512]

---

## 3. Empirical Results & Metrics

| Metric | Metric Category | Measured Value | Unit | Baseline / Comparison | Margin of Error / P95 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Time to First Token (TTFT) | Latency | 42.5 | ms | 55.0 ms | ± 2.1 ms |
| Token Generation Throughput | Throughput | 84.2 | tokens/sec | 70.1 tokens/sec | ± 1.8 tokens/sec |
| Peak VRAM Allocation | Memory | 19.4 | GiB | 22.1 GiB | Fixed allocation |
| Tree Edit Distance (TEDS) | Structural Accuracy | 88.4 | % | 82.1 % | ± 0.5 % |

---

## 4. Verification & Limitations

- **Reproducibility Status**: [Independently verified from raw logs / Extracted from paper]
- **Known Confounding Variables**: [e.g., Thermal throttling, background OS processes]
- **Scope of Validity**: [Specific boundary conditions under which this benchmark holds]
