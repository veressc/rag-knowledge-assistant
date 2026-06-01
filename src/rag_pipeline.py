class RAGPipeline:

    def __init__(self):
        self.documents = []

    def load_documents(self, documents):
        self.documents = documents

    def search(self, query):
        return f"Поиск контекста для запроса: {query}"