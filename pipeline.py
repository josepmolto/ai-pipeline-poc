from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class WorkflowState(TypedDict, total=False):
    topic: str
    absurd_idea: str
    critique: str


class AbsurdIdeaPipeline:
    """Workflow didactico con dos agentes conectados en serie."""

    GENERATOR_SYSTEM_PROMPT = (
        "Eres un agente creativo especializado en ideas absurdas. "
        "Recibes un tema y propones una idea exagerada, sorprendente y divertida. "
        "La respuesta debe ser breve y facil de entender."
    )

    CRITIC_SYSTEM_PROMPT = (
        "Eres un critico jocoso y carismatico. "
        "Recibes una idea absurda y la comentas con humor, "
        "sin ser cruel y destacando por que resulta ridicula."
    )

    def __init__(self, api_client) -> None:
        self.api_client = api_client
        self.graph = self._build_graph()

    def _build_graph(self):
        workflow = StateGraph(WorkflowState)
        workflow.add_node("generate_absurd_idea", self._generate_absurd_idea)
        workflow.add_node("criticize_absurd_idea", self._criticize_absurd_idea)
        workflow.add_edge(START, "generate_absurd_idea")
        workflow.add_edge("generate_absurd_idea", "criticize_absurd_idea")
        workflow.add_edge("criticize_absurd_idea", END)
        return workflow.compile()

    def _generate_absurd_idea(self, state: WorkflowState) -> WorkflowState:
        topic = state["topic"].strip()
        user_prompt = (
            f"Tema: {topic}\n"
            "Genera una sola idea absurda relacionada con el tema. "
            "Debe sonar imaginativa y un poco disparatada."
        )
        absurd_idea = self.api_client.chat(self.GENERATOR_SYSTEM_PROMPT, user_prompt)
        return {"absurd_idea": absurd_idea}

    def _criticize_absurd_idea(self, state: WorkflowState) -> WorkflowState:
        absurd_idea = state["absurd_idea"].strip()
        user_prompt = (
            f"Idea absurda: {absurd_idea}\n"
            "Escribe una critica breve con tono jocoso. "
            "Debe sonar simpatica, ingeniosa y facil de leer."
        )
        critique = self.api_client.chat(self.CRITIC_SYSTEM_PROMPT, user_prompt)
        return {"critique": critique}

    def run(self, topic: str) -> WorkflowState:
        cleaned_topic = topic.strip()
        if not cleaned_topic:
            raise ValueError("El tema no puede estar vacio.")

        result = self.graph.invoke({"topic": cleaned_topic})
        return {
            "topic": result["topic"],
            "absurd_idea": result["absurd_idea"],
            "critique": result["critique"],
        }
