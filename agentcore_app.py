from app.agents.pokemon_agent import call_agent
from bedrock_agentcore.runtime import BedrockAgentCoreApp
import uuid

app = BedrockAgentCoreApp()
@app.entrypoint
async def agent_invocation(payload, context):
    """
    AgentCore Runtime entrypoint.
    Recebe: {"prompt": "..."} via POST /invocations
    Retorna: {"result": "...", "format": "markdown", "data": {...}}

    """
    session_id = payload.get("session_id")
    user_message = payload.get("prompt", "")
    if not user_message:
        return {"error": "No prompt found in input. Send JSON with key 'prompt'."}
    # Strands pode retornar string, objeto com .message, ou lista [{text:...}]
    pokemonAgent = call_agent(session_id=session_id)
    result = await pokemonAgent.invoke_async(user_message)
    print("context:\n-------\n", context)
    print("result:\n*******\n", result)
    return {
        "format": "markdown",
        "result": result.message,
    }
app.run()