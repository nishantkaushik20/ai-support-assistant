class MemoryService:

    def __init__(self):
        self.memory = {}

    def add_message(
        self,
        session_id: str,
        role: str,
        content: str
    ):

        if session_id not in self.memory:
            self.memory[session_id] = []

        self.memory[session_id].append({
            "role": role,
            "content": content
        })

        self.memory[session_id] = self.memory[session_id][-5:]

    def get_history(
        self,
        session_id: str
    ):

        return self.memory.get(
            session_id,
            []
        )


memory_service = MemoryService()