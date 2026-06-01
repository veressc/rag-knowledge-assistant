from src.rag_pipeline import RAGPipeline


def main():
    pipeline = RAGPipeline()
    print("RAG Knowledge Assistant запущен")
    print("Следующий этап: загрузка документов и поиск по базе знаний")


if __name__ == "__main__":
    main()