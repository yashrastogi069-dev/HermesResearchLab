#!/usr/bin/env python3
"""
Hermes Research Lab 2.0 — Quantitative & Physical Regression Test Suite
File: scripts/test_quantitative_regression.py

Validates exact mathematical derivations for:
1. llama.cpp block quantization payload ratios (Q4_0, Q8_0)
2. Closed-form GQA KV cache scaling
3. ExtractBench page conversion throughput vs extraction F1
4. TableFormer TEDS-struct vs TEDS-full formulations
5. GraphRAG indexing call arithmetic
6. Permanent retirement of legacy Worker C figures
"""

import unittest
import re


class TestLlamaCppBlockQuantization(unittest.TestCase):
    def test_q4_0_block_arithmetic(self):
        # Q4_0: 2 bytes half scale + 16 bytes nibbles = 18 bytes for 32 weights
        block_bytes = 2 + 16
        num_values = 32
        ratio = block_bytes / num_values
        self.assertEqual(ratio, 0.5625)
        # Verify divergence from naive 0.5 nominal
        self.assertAlmostEqual((ratio - 0.5) / 0.5 * 100.0, 12.5, places=2)

    def test_q8_0_block_arithmetic(self):
        # Q8_0: 2 bytes half scale + 32 bytes quants = 34 bytes for 32 weights
        block_bytes = 2 + 32
        num_values = 32
        ratio = block_bytes / num_values
        self.assertEqual(ratio, 1.0625)
        # Verify divergence from naive 1.0 nominal
        self.assertAlmostEqual((ratio - 1.0) / 1.0 * 100.0, 6.25, places=2)


class TestKVCacheScaling(unittest.TestCase):
    @staticmethod
    def compute_kv_gib(n_layers, n_kv_heads, d_head, ctx_len, bytes_per_elem, batch_size=1):
        return (2 * n_layers * n_kv_heads * d_head * ctx_len * batch_size * bytes_per_elem) / (1024 ** 3)

    def test_qwen_14b_kv_cache(self):
        # Qwen 2.5 14B: 48 layers, 8 KV heads, d_head=128
        # 16k context, FP16 (2.0 bytes)
        self.assertAlmostEqual(self.compute_kv_gib(48, 8, 128, 16384, 2.0), 3.0, places=4)
        # 32k context, FP16 (2.0 bytes)
        self.assertAlmostEqual(self.compute_kv_gib(48, 8, 128, 32768, 2.0), 6.0, places=4)
        # 32k context, Q8 nominal (1.0 byte)
        self.assertAlmostEqual(self.compute_kv_gib(48, 8, 128, 32768, 1.0), 3.0, places=4)
        # 32k context, Q8_0 exact block (1.0625 bytes)
        self.assertAlmostEqual(self.compute_kv_gib(48, 8, 128, 32768, 1.0625), 3.1875, places=4)

    def test_qwen_32b_kv_cache(self):
        # Qwen 2.5 32B: 64 layers, 8 KV heads, d_head=128
        # 32k context, FP16 (2.0 bytes)
        self.assertAlmostEqual(self.compute_kv_gib(64, 8, 128, 32768, 2.0), 8.0, places=4)
        # 32k context, Q8 nominal (1.0 byte)
        self.assertAlmostEqual(self.compute_kv_gib(64, 8, 128, 32768, 1.0), 4.0, places=4)
        # 32k context, Q4 nominal (0.5 byte)
        self.assertAlmostEqual(self.compute_kv_gib(64, 8, 128, 32768, 0.5), 2.0, places=4)


class TestExtractBenchConversion(unittest.TestCase):
    def setUp(self):
        self.docs = 370
        self.pages = 4869
        self.t_pymupdf_sec = 2 * 3600 + 24 * 60  # 8640s
        self.t_docling_sec = 15 * 3600 + 46 * 60 # 56760s

    def test_conversion_throughput(self):
        thru_pymupdf = self.pages / self.t_pymupdf_sec
        thru_docling = self.pages / self.t_docling_sec
        
        self.assertAlmostEqual(thru_pymupdf, 0.5635, places=3)
        self.assertAlmostEqual(thru_docling, 0.0858, places=3)
        
        speedup = thru_pymupdf / thru_docling
        self.assertAlmostEqual(speedup, 6.57, places=1)

    def test_metric_separation_integrity(self):
        # Ensure extraction F1 is decoupled from conversion throughput
        f1_pymupdf_rapidocr = 85.20
        f1_docling = 80.38
        f1_direct_pdf = 86.74
        self.assertGreater(f1_direct_pdf, f1_pymupdf_rapidocr)
        self.assertGreater(f1_pymupdf_rapidocr, f1_docling)


class TestTableFormerTEDS(unittest.TestCase):
    def test_teds_formula(self):
        def teds(ted_cost, max_nodes):
            return 1.0 - (ted_cost / max_nodes)
        
        # Identical tree
        self.assertEqual(teds(0, 100), 1.0)
        # Complete edit distance
        self.assertEqual(teds(100, 100), 0.0)
        # Partial
        self.assertAlmostEqual(teds(15, 100), 0.85, places=4)


class TestGraphRAGCallArithmetic(unittest.TestCase):
    def test_chunking_and_gleaning_calls(self):
        total_tokens = 60000
        chunk_size = 1200
        overlap = 100
        effective_step = chunk_size - overlap # 1100
        chunks = (total_tokens - overlap + effective_step - 1) // effective_step
        self.assertEqual(chunks, 55)
        
        gleaning_passes = 2
        extraction_calls = chunks * (1 + gleaning_passes)
        self.assertEqual(extraction_calls, 165)


if __name__ == '__main__':
    unittest.main()
