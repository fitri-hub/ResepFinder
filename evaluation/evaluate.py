
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Menambahkan folder retrieval agar modul dapat diimpor
RETRIEVAL_DIR = BASE_DIR / "retrieval"
sys.path.insert(0, str(RETRIEVAL_DIR))

from tfidf_search import TFIDFSearch
from bm25_search import BM25Search

BENCHMARK_FILE = BASE_DIR / "evaluation" / "benchmark.json"
K = 10

with open(BENCHMARK_FILE, "r", encoding="utf-8") as file:
    benchmark = json.load(file)


def calculate_metrics(results, relevant_docs, k=10):
    relevant_set = set(relevant_docs)

    # Mengambil ID dokumen dari hasil pencarian
    ranked_docs = [result["doc_id"] for result in results[:k]]

    # Menghitung jumlah dokumen relevan yang ditemukan
    relevant_found = [
        doc_id for doc_id in ranked_docs
        if doc_id in relevant_set
    ]

    precision = len(relevant_found) / k if k > 0 else 0
    recall = (
        len(relevant_found) / len(relevant_set)
        if relevant_set else 0
    )

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall > 0 else 0
    )

    # Menghitung Average Precision (AP)
    hits = 0
    precision_sum = 0

    for rank, doc_id in enumerate(ranked_docs, start=1):
        if doc_id in relevant_set:
            hits += 1
            precision_at_rank = hits / rank
            precision_sum += precision_at_rank

    average_precision = (
        precision_sum / len(relevant_set)
        if relevant_set else 0
    )

    return {
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "ap": average_precision
    }


def evaluate_engine(engine, benchmark, name):
    print(f"\n{'=' * 65}")
    print(f"EVALUASI {name}")
    print("=" * 65)

    all_metrics = []

    for item in benchmark:
        query = item["query"]
        relevant_docs = item["relevant_docs"]

        results = engine.search(query, top_n=K)

        metrics = calculate_metrics(
            results,
            relevant_docs,
            K
        )

        all_metrics.append(metrics)

        print(f"\nKueri: {query}")
        print(f"Dokumen relevan : {relevant_docs}")
        print(f"Dokumen ditemukan: {[r['doc_id'] for r in results[:K]]}")
        print(f"Precision@{K} : {metrics['precision']:.4f}")
        print(f"Recall@{K}    : {metrics['recall']:.4f}")
        print(f"F1@{K}        : {metrics['f1']:.4f}")
        print(f"AP            : {metrics['ap']:.4f}")

    # Menghitung rata-rata seluruh kueri
    mean_metrics = {
        metric: sum(item[metric] for item in all_metrics) / len(all_metrics)
        for metric in ["precision", "recall", "f1", "ap"]
    }

    print(f"\nRINGKASAN {name}")
    print("-" * 40)
    print(f"Mean Precision@{K}: {mean_metrics['precision']:.4f}")
    print(f"Mean Recall@{K}   : {mean_metrics['recall']:.4f}")
    print(f"Mean F1@{K}       : {mean_metrics['f1']:.4f}")
    print(f"MAP               : {mean_metrics['ap']:.4f}")

    return mean_metrics


if __name__ == "__main__":
    print("=" * 65)
    print("RESEPFINDER - EVALUASI SISTEM PENCARIAN")
    print("=" * 65)
    print(f"Jumlah kueri: {len(benchmark)}")
    print(f"Evaluasi    : Top-{K}")

    # Inisialisasi kedua mesin pencari
    tfidf_engine = TFIDFSearch()
    bm25_engine = BM25Search()

    # Evaluasi TF-IDF dan BM25
    tfidf_results = evaluate_engine(
        tfidf_engine,
        benchmark,
        "TF-IDF"
    )

    bm25_results = evaluate_engine(
        bm25_engine,
        benchmark,
        "BM25"
    )

    # Perbandingan akhir
    print("\n" + "=" * 65)
    print("PERBANDINGAN TF-IDF DAN BM25")
    print("=" * 65)

    print(
        f"{'Metrik':<20}"
        f"{'TF-IDF':>15}"
        f"{'BM25':>15}"
    )
    print("-" * 50)

    metric_names = {
        "precision": f"Precision@{K}",
        "recall": f"Recall@{K}",
        "f1": f"F1@{K}",
        "ap": "MAP"
    }

    for metric, label in metric_names.items():
        print(
            f"{label:<20}"
            f"{tfidf_results[metric]:>15.4f}"
            f"{bm25_results[metric]:>15.4f}"
        )

        # Menyimpan ringkasan evaluasi
    output = {
        "jumlah_kueri": len(benchmark),
        "top_k": K,
        "tfidf": tfidf_results,
        "bm25": bm25_results
    }

    output_file = BASE_DIR / "evaluation" / "evaluation_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print(f"\nHasil evaluasi disimpan: {output_file}")

    print("\nEvaluasi selesai.")
