import os
from dotenv import load_dotenv
load_dotenv()
from strands import Agent
from strands.models.bedrock import BedrockModel
from app.tools.get_pokemon_info_tool import get_pokemon_info_tool
from bedrock_agentcore.memory.integrations.strands.config import AgentCoreMemoryConfig
from bedrock_agentcore.memory.integrations.strands.session_manager import AgentCoreMemorySessionManager


def call_agent(session_id:str) -> Agent:
    memory_id = os.getenv("AGENTCORE_MEMORY_ID")

    memory_config = AgentCoreMemoryConfig(
        memory_id=memory_id,
        actor_id="pokemon_agent_actor",
        session_id=session_id
    )

    session_manager = AgentCoreMemorySessionManager(
        agentcore_memory_config=memory_config,
        region_name=os.getenv("AWS_REGION", "us-east-1")
    )

    agent_model = BedrockModel(
        model_id="anthropic.claude-3-5-sonnet-20240620-v1:0",
        guardrail_id=os.getenv("GUARDRAIL_ID"),
        guardrail_version="1",
        guardrail_trace="enabled",
        guardrail_redact_input=True,
        guardrail_redact_output=True,
    )
    return Agent(
        name="PokemonAgent",
        model=agent_model,
        tools=[get_pokemon_info_tool],
        session_manager=session_manager,
        system_prompt="""Você é um agente especializado em fornecer informações detalhadas sobre Pokémons. 
        Utilize a ferramenta disponível para buscar dados específicos sobre qualquer Pokémon solicitado pelo usuário.
        Forneça respostas claras e concisas com base nas informações obtidas. Para o sprite e o som que o pokemon faz (cry), forneça os links diretos para os arquivos.
        Retorne a resposta de forma mais humanizada, além das informações das ferramentas, forneça fatos interessantes sobre o Pokémon quando possível. Como evoluções(ou pré-evoluções), curiosidades, etc.""".strip()
    )

