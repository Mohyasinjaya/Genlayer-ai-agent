# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *


class AgentNoteContract(gl.Contract):
    latest_note: str
    total_updates: int

    def __init__(self, initial_note: str):
        self.latest_note = initial_note
        self.total_updates = 1

    @gl.public.view
    def get_note(self) -> str:
        return self.latest_note

    @gl.public.view
    def get_total_updates(self) -> int:
        return self.total_updates

    @gl.public.write
    def update_note(self, new_note: str):
        self.latest_note = new_note
        self.total_updates += 1
