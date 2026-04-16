from abc import ABC, abstractmethod

class BaseTool(ABC):

    name = "base_tool"

    @abstractmethod
    def run(self, data):
        pass