#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DEMO MEMORI AI AGENT - Memory Stream asisten akademik.
Simulasi edukatif: bukan LLM, bukan RAG nyata, dan tidak memakai embedding.
Relevance pada data contoh ditentukan manual agar fokus pada perhitungan skor.
"""
from dataclasses import dataclass
from typing import List
import argparse

@dataclass
class Memory:
    memory_id: int
    text: str
    hours_since_access: float
    importance: float
    relevance: float

    def recency(self):
        # Mengikuti rumus pada materi: 0.995 pangkat jam sejak terakhir diakses.
        return 0.995 ** self.hours_since_access

    def score(self, alpha_rec, alpha_imp, alpha_rel):
        return (alpha_rec * self.recency()
                + alpha_imp * self.importance
                + alpha_rel * self.relevance)

def sample_memories() -> List[Memory]:
    # Data ilustrasi asisten akademik; relevance diberikan manual.
    return [
        Memory(1, "Dosen pembimbing meminta revisi Bab 3 skripsi sebelum Jumat", 72, 0.88, 1.00),
        Memory(2, "Diterima magang di startup AI mulai bulan depan", 24, 1.00, 0.00),
        Memory(3, "Membeli kopi susu di kantin", 0, 0.00, 0.00),
        Memory(4, "Mengerjakan tugas praktikum pemrograman web", 48, 0.25, 0.00),
        Memory(5, "Kuliah AI Agent membahas memori agen dan RAG", 120, 0.38, 0.00),
        Memory(6, "Sarapan nasi uduk di kantin kampus", 200, 0.00, 0.00),
    ]

def rank_memories(memories, alpha_rec, alpha_imp, alpha_rel):
    return sorted(memories,
                  key=lambda m: m.score(alpha_rec, alpha_imp, alpha_rel),
                  reverse=True)

def show_memories(memories, alpha_rec, alpha_imp, alpha_rel, top_k=None):
    ranked = rank_memories(memories, alpha_rec, alpha_imp, alpha_rel)
    if top_k is not None:
        ranked = ranked[:top_k]
    print("\n" + "=" * 112)
    print("HASIL RETRIEVAL MEMORY STREAM")
    print("=" * 112)
    print(f"{'ID':<4} {'RECENCY':>9} {'IMPORTANCE':>12} {'RELEVANCE':>11} {'SKOR':>9}  MEMORI")
    print("-" * 112)
    for m in ranked:
        print(f"{m.memory_id:<4} {m.recency():>9.3f} {m.importance:>12.2f} "
              f"{m.relevance:>11.2f} {m.score(alpha_rec, alpha_imp, alpha_rel):>9.3f}  {m.text}")
    print("-" * 112)
    print(f"Bobot: alpha_rec={alpha_rec}, alpha_imp={alpha_imp}, alpha_rel={alpha_rel}")
    if top_k is not None:
        print(f"Memori terpilih: top-{top_k}")
    print()

def ask_number(prompt, minimum=0.0, maximum=None):
    while True:
        try:
            value = float(input(prompt))
            if value < minimum or (maximum is not None and value > maximum):
                print(f"Masukkan angka antara {minimum} dan {maximum}.")
                continue
            return value
        except ValueError:
            print("Input harus berupa angka.")

def interactive_menu(memories, alpha_rec, alpha_imp, alpha_rel):
    while True:
        print("\nMENU DEMO MEMORI AI AGENT")
        print("1. Tampilkan semua memori")
        print("2. Tampilkan top-k memori")
        print("3. Ubah bobot alpha")
        print("4. Tambahkan memori")
        print("5. Forget berdasarkan skor minimum")
        print("6. Forget berdasarkan umur maksimum (jam)")
        print("7. Keluar")
        choice = input("Pilih [1-7]: ").strip()

        if choice == "1":
            show_memories(memories, alpha_rec, alpha_imp, alpha_rel)
        elif choice == "2":
            k = int(ask_number("Nilai k: ", 1))
            show_memories(memories, alpha_rec, alpha_imp, alpha_rel, k)
        elif choice == "3":
            print("Masukkan bobot (angka >= 0).")
            alpha_rec = ask_number("alpha_rec: ")
            alpha_imp = ask_number("alpha_imp: ")
            alpha_rel = ask_number("alpha_rel: ")
            print("Bobot diperbarui.")
        elif choice == "4":
            text = input("Isi memori: ").strip()
            if not text:
                print("Memori kosong tidak ditambahkan.")
                continue
            hours = ask_number("Jam sejak terakhir diakses: ")
            importance = ask_number("Importance (0-1): ", 0, 1)
            relevance = ask_number("Relevance (0-1): ", 0, 1)
            new_id = max((m.memory_id for m in memories), default=0) + 1
            memories.append(Memory(new_id, text, hours, importance, relevance))
            print(f"Memori ID {new_id} ditambahkan.")
        elif choice == "5":
            threshold = ask_number("Skor minimum yang dipertahankan: ")
            before = len(memories)
            memories[:] = [m for m in memories
                           if m.score(alpha_rec, alpha_imp, alpha_rel) >= threshold]
            print(f"{before-len(memories)} memori dihapus; {len(memories)} dipertahankan.")
        elif choice == "6":
            max_age = ask_number("Umur maksimum dalam jam: ")
            before = len(memories)
            memories[:] = [m for m in memories if m.hours_since_access <= max_age]
            print(f"{before-len(memories)} memori dihapus; {len(memories)} dipertahankan.")
        elif choice == "7":
            print("Demo selesai.")
            break
        else:
            print("Pilihan tidak valid.")

def main():
    parser = argparse.ArgumentParser(description="Simulasi Memory Stream AI Agent.")
    parser.add_argument("--alpha-rec", type=float, default=1.0)
    parser.add_argument("--alpha-imp", type=float, default=1.0)
    parser.add_argument("--alpha-rel", type=float, default=1.0)
    parser.add_argument("--top-k", type=int, default=3)
    parser.add_argument("--menu", action="store_true")
    args = parser.parse_args()

    if min(args.alpha_rec, args.alpha_imp, args.alpha_rel) < 0:
        parser.error("Bobot alpha tidak boleh negatif.")
    if args.top_k < 1:
        parser.error("--top-k minimal 1.")

    memories = sample_memories()
    print("\nDEMO MEMORY STREAM - ASISTEN AKADEMIK")
    print("Pertanyaan simulasi: Apa yang harus saya siapkan untuk bimbingan skripsi?")
    print("recency = 0.995 ** jam_sejak_terakhir_diakses")
    print("skor = alpha_rec*recency + alpha_imp*importance + alpha_rel*relevance")
    print("Catatan: relevance pada data contoh ditentukan manual, bukan dari embedding.")
    show_memories(memories, args.alpha_rec, args.alpha_imp, args.alpha_rel)
    show_memories(memories, args.alpha_rec, args.alpha_imp, args.alpha_rel, args.top_k)
    if args.menu:
        interactive_menu(memories, args.alpha_rec, args.alpha_imp, args.alpha_rel)

if __name__ == "__main__":
    main()
